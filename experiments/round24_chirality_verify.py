#!/usr/bin/env python3
"""Round 24 (chirality track): independent strict AC replayer and automorphism checker.

Written from scratch for Round 24; it shares no code with the parallel lineage's
elementary_verify.py or with this repository's earlier verifiers.

Representation: a word is a tuple of nonzero ints, x = 1, y = 2, z = 3 and a
negative entry is the inverse letter.  The certificate format is the JSON format
'ordinary-ac-elementary-v1' (rank 2) and 'stable1-ac-elementary-rank3-v1'
(rank 3, third generator z):
    {"op": "invert", "i": i}           r_i <- r_i^{-1}
    {"op": "multiply", "i": i, "j": j}  r_i <- r_i r_j   (right multiplication, i != j)
    {"op": "conjugate", "i": i, "g": c} r_i <- c r_i c^{-1}, c one signed generator
Every intermediate relator is freely reduced; the endpoint must equal the stated
target letter for letter (no rotation, no normalization).

Automorphism check: given phi by the images of x and y, compute the freely reduced
images of the start words and compare them with the target exactly; the matrix of
phi has as columns the exponent vectors of phi(x), phi(y).

Usage:
    python3 round24_chirality_verify.py --self-test
    python3 round24_chirality_verify.py CERT.json [--aut IMGX IMGY]
    python3 round24_chirality_verify.py --audit-c4 DIR   (the C4 certificates of the parallel lineage)
"""
import json
import sys
import itertools

CH = {'x': 1, 'X': -1, 'y': 2, 'Y': -2, 'z': 3, 'Z': -3}
RCH = {v: k for k, v in CH.items()}


def parse(s):
    out = []
    for c in s:
        if c not in CH:
            raise ValueError("bad letter %r" % c)
        out.append(CH[c])
    return tuple(out)


def show(w):
    return ''.join(RCH[a] for a in w)


def freely_reduce(w):
    st = []
    for a in w:
        if st and st[-1] == -a:
            st.pop()
        else:
            st.append(a)
    return tuple(st)


def inv(w):
    return tuple(-a for a in reversed(w))


def mul(u, v):
    return freely_reduce(tuple(u) + tuple(v))


def replay(cert, rank_expected=None):
    fmt = cert.get('format')
    if fmt == 'ordinary-ac-elementary-v1':
        rank = 2
        letters = {1, 2}
    elif fmt == 'stable1-ac-elementary-rank3-v1':
        rank = 3
        letters = {1, 2, 3}
    else:
        raise ValueError('unknown format %r' % fmt)
    if rank_expected is not None and rank != rank_expected:
        raise ValueError('rank mismatch')
    start = [parse(s) for s in cert['start']]
    target = [parse(s) for s in cert['target']]
    if len(start) != rank or len(target) != rank:
        raise ValueError('wrong number of relators')
    for w in start + target:
        if any(abs(a) not in letters for a in w):
            raise ValueError('letter outside the free basis')
        if freely_reduce(w) != w:
            raise ValueError('start/target word not freely reduced: %s' % show(w))
    cur = list(start)
    peak = sum(len(w) for w in cur)
    nmoves = 0
    for k, mv in enumerate(cert['moves']):
        keys = set(mv.keys())
        op = mv.get('op')
        i = mv.get('i')
        if not (isinstance(i, int) and not isinstance(i, bool) and 0 <= i < rank):
            raise ValueError('move %d: bad index' % k)
        if op == 'invert':
            if keys != {'op', 'i'}:
                raise ValueError('move %d: extra fields' % k)
            cur[i] = inv(cur[i])
        elif op == 'multiply':
            if keys != {'op', 'i', 'j'}:
                raise ValueError('move %d: extra fields' % k)
            j = mv['j']
            if not (isinstance(j, int) and not isinstance(j, bool) and 0 <= j < rank and j != i):
                raise ValueError('move %d: bad donor' % k)
            cur[i] = mul(cur[i], cur[j])
        elif op == 'conjugate':
            if keys != {'op', 'i', 'g'}:
                raise ValueError('move %d: extra fields' % k)
            g = mv['g']
            if not (isinstance(g, str) and len(g) == 1 and g in CH and abs(CH[g]) in letters):
                raise ValueError('move %d: conjugator must be a single signed generator' % k)
            c = CH[g]
            cur[i] = freely_reduce((c,) + cur[i] + (-c,))
        else:
            raise ValueError('move %d: unknown op %r' % (k, op))
        nmoves += 1
        peak = max(peak, sum(len(w) for w in cur))
    if cur != target:
        raise ValueError('endpoint mismatch: %s vs %s' % ([show(w) for w in cur], [show(w) for w in target]))
    return {'moves': nmoves, 'peak': peak, 'start': [show(w) for w in start],
            'end': [show(w) for w in cur]}


# ---------------------------------------------------------------- automorphisms

def apply_aut(imgx, imgy, w):
    """Freely reduced image of word w under x -> imgx, y -> imgy."""
    out = []
    for a in w:
        if a == 1:
            out.extend(imgx)
        elif a == -1:
            out.extend(inv(imgx))
        elif a == 2:
            out.extend(imgy)
        elif a == -2:
            out.extend(inv(imgy))
        else:
            out.append(a)  # z untouched
    return freely_reduce(out)


def expvec(w):
    return (sum(1 if a == 1 else -1 for a in w if abs(a) == 1),
            sum(1 if a == 2 else -1 for a in w if abs(a) == 2))


def aut_matrix(imgx, imgy):
    ex, ey = expvec(imgx), expvec(imgy)
    return ((ex[0], ey[0]), (ex[1], ey[1]))  # columns = images


def is_automorphism(imgx, imgy):
    """Nielsen reduction of the pair (imgx, imgy); True iff it reduces to a basis."""
    u, v = freely_reduce(imgx), freely_reduce(imgy)
    for _ in range(10000):
        if len(u) <= 1 and len(v) <= 1:
            return len(u) == 1 and len(v) == 1 and abs(u[0]) != abs(v[0])
        best = None
        for (a, b) in ((u, v), (v, u)):
            for cand in (mul(a, b), mul(a, inv(b)), mul(b, a), mul(inv(b), a)):
                if len(cand) < len(a):
                    best = (a, b, cand)
                    break
            if best:
                break
        if not best:
            return False
        a, b, cand = best
        if a is u:
            u = cand
        else:
            v = cand
    return False


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def closure(gens, limit=1000):
    I = ((1, 0), (0, 1))
    seen = {I}
    frontier = [I]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                p = matmul(g, h)
                if p not in seen:
                    seen.add(p)
                    nxt.append(p)
                    if len(seen) > limit:
                        return None
        frontier = nxt
    return seen


NEG_I = ((-1, 0), (0, -1))
M1 = ((-1, 0), (-1, 1))   # phi_1: x -> (xy)^-1, y -> y
M2 = ((-1, 3), (0, 1))    # phi_2: x -> x^-1, y -> y x^3
D6 = closure([NEG_I, M1, M2])


def d6_report():
    rep = {'order': len(D6)}
    rots = [g for g in D6 if det(g) == 1]
    refl = [g for g in D6 if det(g) == -1]
    rep['rotations'] = sorted(rots)
    rep['reflections'] = sorted(refl)
    # orders of elements
    def order(g):
        I = ((1, 0), (0, 1))
        p = g
        for k in range(1, 13):
            if p == I:
                return k
            p = matmul(p, g)
        return None
    rep['element_orders'] = sorted(order(g) for g in D6)
    # centre and the order-6 element
    rep['has_order_6'] = any(order(g) == 6 for g in D6)
    return rep


# ---------------------------------------------------------------- the C4 data

C4 = (parse('xxxxyXy'), parse('xyyyxYY'))

# (certificate file, images of x and y of the automorphism claimed for the target,
#  or None for a plain AC equivalence to a stated pair)
C4_AUDIT = [
    ('n_c4_aut_m1.json', ('YX', 'y')),            # phi_1 = x -> (xy)^-1, y -> y
    ('n_c4_aut_m2.json', ('X', 'yxxx')),          # phi_2 = x -> x^-1, y -> y x^3
    ('th02_c4_reflect_A.json', ('x', 'xYXXXX')),  # beta_A = x -> x, y -> x Y X^4
    ('th02_c4_reflect_w.json', ('yyXYYY', 'y')),  # beta_w = x -> y^2 X y^-3, y -> y
    ('i_c4_to_T4_8_5.json', None),
]


def audit_c4(directory):
    import os
    results = []
    for fname, aut in C4_AUDIT:
        path = os.path.join(directory, fname)
        cert = json.load(open(path))
        r = replay(cert, rank_expected=2)
        entry = {'file': fname, 'moves': r['moves'], 'peak': r['peak'], 'start': r['start'], 'end': r['end']}
        if tuple(parse(s) for s in cert['start']) != C4:
            raise ValueError('%s does not start at C4' % fname)
        if aut is not None:
            ix, iy = parse(aut[0]), parse(aut[1])
            if not is_automorphism(ix, iy):
                raise ValueError('%s: claimed map is not an automorphism' % fname)
            img = [show(apply_aut(ix, iy, w)) for w in C4]
            if img != r['end']:
                raise ValueError('%s: endpoint is not the exact automorphic image: %s vs %s' % (fname, img, r['end']))
            M = aut_matrix(ix, iy)
            entry['aut'] = aut
            entry['matrix'] = M
            entry['in_D6'] = M in D6
        results.append(entry)
    # the group generated by the four certified matrices and -I
    mats = [e['matrix'] for e in results if 'matrix' in e]
    G = closure(mats + [NEG_I])
    return results, (len(G) if G else None), (G == D6)


def self_test():
    # free reduction and replay basics
    assert freely_reduce(parse('xXyY')) == ()
    assert show(freely_reduce(inv(parse('xyY')))) == 'X'
    cert = {'format': 'ordinary-ac-elementary-v1', 'start': ['xy', 'y'], 'target': ['x', 'y'],
            'moves': [{'op': 'invert', 'i': 1}, {'op': 'multiply', 'i': 0, 'j': 1}, {'op': 'invert', 'i': 1}]}
    assert replay(cert)['end'] == ['x', 'y']
    bad = [
        {'format': 'ordinary-ac-elementary-v1', 'start': ['xy', 'y'], 'target': ['x', 'y'],
         'moves': [{'op': 'conjugate', 'i': 0, 'g': 'xy'}]},
        {'format': 'ordinary-ac-elementary-v1', 'start': ['xy', 'y'], 'target': ['x', 'y'],
         'moves': [{'op': 'multiply', 'i': 0, 'j': 0}]},
        {'format': 'ordinary-ac-elementary-v1', 'start': ['xy', 'y'], 'target': ['yx', 'y'],
         'moves': []},
        {'format': 'ordinary-ac-elementary-v1', 'start': ['xy', 'y'], 'target': ['xy', 'y'],
         'moves': [{'op': 'invert', 'i': True}]},
        {'format': 'ordinary-ac-elementary-v1', 'start': ['xy', 'y'], 'target': ['xy', 'y'],
         'moves': [{'op': 'invert', 'i': 0, 'extra': 1}]},
    ]
    for b in bad:
        try:
            replay(b)
        except ValueError:
            pass
        else:
            raise AssertionError('accepted a bad certificate: %r' % b)
    # automorphisms
    assert is_automorphism(parse('YX'), parse('y'))
    assert is_automorphism(parse('xyx'), parse('yx'))
    assert not is_automorphism(parse('xx'), parse('y'))
    assert not is_automorphism(parse('xyXY'), parse('y'))
    assert aut_matrix(parse('YX'), parse('y')) == M1
    assert aut_matrix(parse('X'), parse('yxxx')) == M2
    # D6
    rep = d6_report()
    assert rep['order'] == 12 and rep['has_order_6']
    assert len(rep['reflections']) == 6 and len(rep['rotations']) == 6
    # Nielsen generator matrices are outside D6
    for g in [((0, 1), (1, 0)), ((-1, 0), (0, 1)), ((1, 0), (0, -1)), ((1, 0), (1, 1)),
              ((1, 0), (-1, 1)), ((1, 1), (0, 1)), ((1, -1), (0, 1))]:
        assert g not in D6
    print('round24_chirality_verify self-test OK; |D6| =', rep['order'])


def _cyc_reduce(w):
    w = freely_reduce(list(w))
    while len(w) >= 2 and w[0] == -w[-1]:
        w = w[1:-1]
    return w


def _same_cyclic_word(u, v):
    u, v = _cyc_reduce(u), _cyc_reduce(v)
    if len(u) != len(v):
        return False
    if not u:
        return True
    return any(u[i:] + u[:i] == v for i in range(len(u)))


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if argv[0] == '--self-test':
        self_test()
        return 0
    if argv[0] == '--audit-c4':
        res, order, eq = audit_c4(argv[1])
        for e in res:
            print(json.dumps(e))
        print(json.dumps({'group_generated_by_certified_matrices_and_minus_I': order, 'equals_D6': eq}))
        return 0
    cert = json.load(open(argv[0]))
    r = replay(cert)
    if len(argv) >= 4 and argv[1] == '--aut':
        ix, iy = parse(argv[2]), parse(argv[3])
        assert is_automorphism(ix, iy), 'not an automorphism'
        start = [parse(s) for s in cert['start']]
        img = [show(apply_aut(ix, iy, w)) for w in start]
        r['automorphic_image_matches'] = (img == r['end'])
        # Conjugating a relator is an AC move, so equality of each end relator with the
        # image relator as cyclic words (up to rotation) suffices for sigma in S(U).
        r['automorphic_image_matches_up_to_conjugacy'] = all(
            _same_cyclic_word(parse(a), parse(b)) for a, b in zip(img, r['end']))
        r['matrix'] = aut_matrix(ix, iy)
        r['in_D6'] = r['matrix'] in D6
    print(json.dumps(r))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
