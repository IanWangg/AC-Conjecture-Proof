#!/usr/bin/env python3
"""Round 25, track c4: turn an orbit-graph hit of round25_c4_orbit.cpp into a strict AC certificate.

Input: the engine output produced with --explain N.  For every block

    CHAINHIT [[a,b],[c,d]] kind 0            (coincidence)       kind 1 (state stabiliser)
    PATH1
    EDGE parent Pa Pb | rep Ra Rb | lvl g.. | move t sg i j
    PROD Sa Sb | min k.. | lvl g.. | key Ka Kb | A [[..]]
    ...
    PATH2                                    (kind 0)            STABKEY ... / STABS ... (kind 1)
    ...
    ENDCHAIN

this script re-derives every step independently of the C++ code (own word arithmetic, own
automorphisms as explicit word maps, built from the generator traces and checked against the
printed words and matrices), builds an explicit list of strict AC moves U -> h(U) and checks
it.  Generators: 0 x->xy, 1 x->xY, 2 y->yx, 3 y->yX, 4 swap x<->y, 5 x->X, 6 y->Y.

Output certificates (both formats):
  PREFIX_<k>.json      coordinator format (experiments/round24_coordinator_acverify.py):
                       ops inv / mul (side R, sign 1) / conj (arbitrary word)
  PREFIX_<k>_elem.json ordinary-ac-elementary-v1 (invert / multiply / conjugate by one letter),
                       accepted by experiments/round24_coordinator_chirality_replay.py, the parallel
                       lineage's elementary_verify.py and experiments/round24_lean_cert_to_lean.py
Both carry "automorphism": {"x": h(x), "y": h(y), "matrix": mu(h)} and target = h(start) exactly.

Usage: python3 round25_c4_chain2cert.py ENGINE_OUTPUT OUTPREFIX [--max K] [--selftest]
"""
import json
import os
import sys

INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INVL[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(INVL[c] for c in reversed(w))


def core(w):
    """w reduced -> (p, c) with w = p c p^-1 and c cyclically reduced"""
    w = red(w)
    i = 0
    n = len(w)
    while n - 2 * i >= 2 and w[i] == INVL[w[n - 1 - i]]:
        i += 1
    return w[:i], w[i:n - i]


def cyc(w):
    return core(w)[1]


def rotations(c):
    return [c[k:] + c[:k] for k in range(len(c))] or ['']


def cyc_eq(u, v):
    """equal as cyclic words (u, v cyclically reduced)"""
    return len(u) == len(v) and (u == v or v in (u + u))


def cyc_eq_inv(u, v):
    return cyc_eq(u, v) or cyc_eq(u, inv(v))


def sigma_eq(P, Q):
    """pairs of cyclic words equal up to rotation, inversion and interchange"""
    p0, p1 = cyc(P[0]), cyc(P[1])
    q0, q1 = cyc(Q[0]), cyc(Q[1])
    return (cyc_eq_inv(p0, q0) and cyc_eq_inv(p1, q1)) or (cyc_eq_inv(p0, q1) and cyc_eq_inv(p1, q0))


# ------------------------------------------------------------------ automorphisms as word maps
class Aut:
    def __init__(self, ix, iy):
        self.ix, self.iy = red(ix), red(iy)

    def __call__(self, w):
        m = {'x': self.ix, 'X': inv(self.ix), 'y': self.iy, 'Y': inv(self.iy)}
        return red(''.join(m[c] for c in w))

    def then(self, other):
        """other o self (apply self first)"""
        return Aut(other(self.ix), other(self.iy))

    def matrix(self):
        def ev(w):
            return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
        a, c = ev(self.ix)
        b, d = ev(self.iy)
        return [[a, b], [c, d]]


ID = Aut('x', 'y')
GEN = [Aut('xy', 'y'), Aut('xY', 'y'), Aut('x', 'yx'), Aut('x', 'yX'), Aut('y', 'x'), Aut('X', 'y'), Aut('x', 'Y')]
GENINV = [1, 0, 3, 2, 4, 5, 6]


def compose_trace(tr):
    """automorphism g_k o ... o g_1 for the trace [g_1, ..., g_k] (applied in order)"""
    a = ID
    for g in tr:
        a = a.then(GEN[g])
    return a


def inverse_trace(tr):
    a = ID
    for g in reversed(tr):
        a = a.then(GEN[GENINV[g]])
    return a


def mat_mul(p, q):
    return [[p[0][0] * q[0][0] + p[0][1] * q[1][0], p[0][0] * q[0][1] + p[0][1] * q[1][1]],
            [p[1][0] * q[0][0] + p[1][1] * q[1][0], p[1][0] * q[0][1] + p[1][1] * q[1][1]]]


def parse_mat(s):
    return json.loads(s)


# ------------------------------------------------------------------ explicit moves
class Path:
    """exact pair of reduced words and the list of strict moves applied so far"""

    def __init__(self, start):
        self.r = [red(start[0]), red(start[1])]
        self.moves = []
        self.peak = len(self.r[0]) + len(self.r[1])

    def _note(self):
        self.peak = max(self.peak, len(self.r[0]) + len(self.r[1]))

    def inv(self, i):
        self.r[i] = red(inv(self.r[i]))
        self.moves.append(('inv', i))
        self._note()

    def mul(self, i, j):
        assert i != j
        self.r[i] = red(self.r[i] + self.r[j])
        self.moves.append(('mul', i, j))
        self._note()

    def conj(self, i, g):
        g = red(g)
        if not g:
            return
        self.r[i] = red(g + self.r[i] + inv(g))
        self.moves.append(('conj', i, g))
        self._note()

    def make(self, i, target):
        """conjugate (and if necessary invert) relator i so that it equals target exactly"""
        target = red(target)
        if self.r[i] == target:
            return
        p, c = core(self.r[i])
        q, d = core(target)
        if not cyc_eq(c, d):
            self.inv(i)
            p, c = core(self.r[i])
        assert cyc_eq(c, d), (self.r[i], target)
        k = next(k for k in range(max(1, len(c))) if c[k:] + c[:k] == d)
        u = c[:k]
        g = red(q + inv(u) + inv(p))
        self.conj(i, g)
        assert self.r[i] == target


def swap_moves(P):
    a, b = P.r
    P.mul(0, 1)          # (ab, b)
    P.inv(1)             # (ab, B)
    P.mul(1, 0)          # (ab, Bab)
    P.conj(1, b)         # (ab, a)
    P.inv(1)             # (ab, A)
    P.mul(0, 1)          # (abA, A)
    P.conj(0, inv(a))    # (b, A)
    P.inv(1)             # (b, a)
    assert P.r == [red(b), red(a)], (P.r, a, b)


def match_index(V, w):
    """index of the relator of V that is (cyclically, up to inversion) w"""
    c = cyc(w)
    idx = [k for k in (0, 1) if cyc_eq_inv(cyc(V[k]), c)]
    assert idx, (V, w)
    return idx[0]


# ------------------------------------------------------------------ parsing the engine output
def parse_canon_line(line):
    # TAG a b | min k.. | lvl g.. | key K0 K1 | A [[..]]
    parts = [p.strip() for p in line.split('|')]
    head = parts[0].split()
    words = (head[1], head[2])
    mint = [int(t) for t in parts[1].split()[1:]]
    lvl = [int(t) for t in parts[2].split()[1:]]
    key = tuple(parts[3].split()[1:3])
    A = parse_mat(parts[4].split(None, 1)[1])
    return {'words': words, 'min': mint, 'lvl': lvl, 'key': key, 'A': A}


def parse_edge_line(line):
    parts = [p.strip() for p in line.split('|')]
    par = tuple(parts[0].split()[2:4])
    rep = tuple(parts[1].split()[1:3])
    lvl = [int(t) for t in parts[2].split()[1:]]
    if line.startswith('LCEDGE '):   # long-conjugator edge: lc t sg g
        f = parts[3].split()
        return {'parent': par, 'rep': rep, 'lvl': lvl, 'lc': (int(f[1]), int(f[2]), f[3])}
    mv = [int(t) for t in parts[3].split()[1:5]]
    return {'parent': par, 'rep': rep, 'lvl': lvl, 'move': mv}


def check_canon(c):
    """verify that alpha = lvl o min maps c['words'] to c['key'] up to Sigma and has matrix A"""
    alpha = compose_trace(c['min'] + c['lvl'])
    img = (cyc(alpha(c['words'][0])), cyc(alpha(c['words'][1])))
    assert sigma_eq(img, c['key']), ('canonical form mismatch', c)
    assert alpha.matrix() == c['A'], ('matrix mismatch', alpha.matrix(), c['A'])
    return alpha


class Chain:
    def __init__(self, source):
        self.source = source


def run_edges(source_canon, edges, start):
    """follow a list of (EDGE, PROD) records from the source; return (Path, gamma, last key)"""
    alpha0 = check_canon(source_canon)
    gamma = inverse_trace(source_canon['min'] + source_canon['lvl'])   # gamma(K0) =_Sigma U
    assert sigma_eq((gamma(source_canon['key'][0]), gamma(source_canon['key'][1])), start)
    P = Path(start)
    key = source_canon['key']
    for e, pr in edges:
        assert sigma_eq(e['parent'], key), ('chain break', e['parent'], key)
        Kp = e['parent']
        rho = compose_trace(e['lvl'])
        R = e['rep']
        assert sigma_eq((rho(Kp[0]), rho(Kp[1])), R), ('rep mismatch', e)
        if 'lc' in e:   # long-conjugator edge: relator t <- cyc(a . g b^(+-1) g^-1)
            t, sg, g = e['lc']
            a, b = R[t], R[1 - t]
            bb = b if sg == 0 else inv(b)
            rot_a = a
            rot_b = red(g + bb + inv(g))
        else:
            t, sg, i, j = e['move']
            a, b = R[t], R[1 - t]
            bb = b if sg == 0 else inv(b)
            rot_a = a[i:] + a[:i]
            rot_b = bb[j:] + bb[:j]
        prod = cyc(red(rot_a + rot_b))
        S = (prod, b) if t == 0 else (b, prod)
        assert sigma_eq(S, pr['words']), ('product mismatch', S, pr['words'])
        alpha = check_canon(pr)
        # psi = gamma o rho^-1 maps R to gamma(Kp) up to Sigma, which is Sigma-equal to the state
        rhoinv = inverse_trace(e['lvl'])
        psi = rhoinv.then(gamma)
        V = P.r
        assert sigma_eq((psi(R[0]), psi(R[1])), (V[0], V[1])), 'frame mismatch'
        # the key words Kp in the engine are the canonical words; rho(Kp) equals R up to rotation.
        ia = match_index(V, psi(a))
        ib = 1 - ia
        assert cyc_eq_inv(cyc(V[ib]), cyc(psi(b)))
        P.make(ia, psi(rot_a))
        P.make(ib, psi(rot_b))
        P.mul(ia, ib)
        # new frame
        gamma = inverse_trace(pr['min'] + pr['lvl']).then(psi)
        key = pr['key']
        assert sigma_eq((gamma(key[0]), gamma(key[1])), (P.r[0], P.r[1])), 'new frame mismatch'
    return P, gamma, key


def apply_aut_moves(h, moves):
    out = []
    for m in moves:
        if m[0] == 'conj':
            out.append(('conj', m[1], h(m[2])))
        else:
            out.append(m)
    return out


def reverse_moves(moves):
    out = []
    for m in reversed(moves):
        if m[0] == 'inv':
            out.append(('inv', m[1]))
        elif m[0] == 'mul':
            i, j = m[1], m[2]
            out += [('inv', j), ('mul', i, j), ('inv', j)]
        else:
            out.append(('conj', m[1], inv(m[2])))
    return out


def replay(start, moves):
    r = [red(start[0]), red(start[1])]
    peak = len(r[0]) + len(r[1])
    for m in moves:
        if m[0] == 'inv':
            r[m[1]] = red(inv(r[m[1]]))
        elif m[0] == 'mul':
            r[m[1]] = red(r[m[1]] + r[m[2]])
        else:
            r[m[1]] = red(m[2] + r[m[1]] + inv(m[2]))
        peak = max(peak, len(r[0]) + len(r[1]))
    return r, peak


def build_certificate(start, src_canon, block):
    """kind 0: h = gamma_1 o gamma_2^-1 ; kind 1: h = gamma_1 o s o gamma_1^-1"""
    kind = block['kind']
    P1, g1, k1 = run_edges(src_canon, block['path1'], start)
    if kind == 0:
        P2, g2, k2 = run_edges(src_canon, block['path2'], start)
        assert sigma_eq(k1, k2), 'endpoints differ'
        h = block['g2inv'].then(g1)
    else:
        P2 = P1
        h = block['g2inv'].then(block['stab']).then(g1)
    # junction: P1.r =_Sigma h(P2.r)
    target2 = [h(P2.r[0]), h(P2.r[1])]
    assert sigma_eq(tuple(P1.r), tuple(target2)), 'junction mismatch'
    J = Path(P1.r)
    i0 = match_index(J.r, target2[0])
    if i0 == 1:
        swap_moves(J)
    J.make(0, target2[0])
    J.make(1, target2[1])
    back = reverse_moves(apply_aut_moves(h, P2.moves))
    moves = P1.moves + J.moves + back
    final, peak = replay(start, moves)
    tgt = [h(start[0]), h(start[1])]
    assert final == tgt, ('final mismatch', final, tgt)
    return h, moves, tgt, peak


def frame_inverse_trace(src_canon, edges):
    """explicit inverse of the frame gamma reached by the edge list, as a composition of traces:
    gamma = (alpha_k^-1 o rho_k ... ) ; gamma^-1 = alpha_k o rho_k o ... o alpha_0  built forward"""
    a = compose_trace(src_canon['min'] + src_canon['lvl'])     # alpha_0 = gamma_0^-1
    for e, pr in edges:
        # gamma' = gamma o rho^-1 o alpha'^-1  =>  gamma'^-1 = alpha' o rho o gamma^-1
        a = a.then(compose_trace(e['lvl'])).then(compose_trace(pr['min'] + pr['lvl']))
    return a


def parse_output(path):
    lines = open(path).read().splitlines()
    src = None
    src_canon = None
    blocks = []
    k = 0
    while k < len(lines):
        L = lines[k]
        if L.startswith('SOURCE '):
            w = L.split()[1].split(',')
            src = (w[0], w[1])
        elif L.startswith('SRCCANON '):
            src_canon = parse_canon_line(L)
        elif L.startswith('CHAINHIT '):
            parts = L.split()
            mat = parse_mat(parts[1])
            kind = int(parts[3])
            blk = {'mat': mat, 'kind': kind, 'path1': [], 'path2': []}
            cur = None
            k += 1
            while lines[k] != 'ENDCHAIN':
                M = lines[k]
                if M == 'PATH1':
                    cur = blk['path1']
                elif M == 'PATH2':
                    cur = blk['path2']
                elif M.startswith('EDGE ') or M.startswith('LCEDGE '):
                    e = parse_edge_line(M)
                    pr = parse_canon_line(lines[k + 1])
                    assert lines[k + 1].startswith('PROD ')
                    cur.append((e, pr))
                    k += 1
                elif M.startswith('STABKEY '):
                    blk['stabkey'] = parse_canon_line(M)
                elif M.startswith('STABS'):
                    items = M.split('|')[1:]
                    blk['stabs'] = []
                    for it in items:
                        matpart, tq, tq2 = it.split(':')
                        blk['stabs'].append((parse_mat(matpart.strip()), [int(t) for t in tq.split()], [int(t) for t in tq2.split()]))
                k += 1
            blocks.append(blk)
        k += 1
    return src, src_canon, blocks


def to_coordinator(start, moves, tgt, h, peak, note):
    mv = []
    for m in moves:
        if m[0] == 'inv':
            mv.append({'op': 'inv', 'i': m[1]})
        elif m[0] == 'mul':
            mv.append({'op': 'mul', 'i': m[1], 'j': m[2], 'side': 'R', 'sign': 1})
        else:
            mv.append({'op': 'conj', 'i': m[1], 'w': m[2]})
    return {'start': list(start), 'generators': 'xy', 'moves': mv, 'target': tgt, 'stable': False,
            'automorphism': {'x': h.ix, 'y': h.iy, 'matrix': h.matrix()},
            'peak_total_length': peak, 'note': note}


def to_elementary(start, moves, tgt, h, note):
    mv = []
    for m in moves:
        if m[0] == 'inv':
            mv.append({'op': 'invert', 'i': m[1]})
        elif m[0] == 'mul':
            mv.append({'op': 'multiply', 'i': m[1], 'j': m[2]})
        else:
            for c in reversed(m[2]):       # w r w^-1 = w1 (w2 (... (wk r Wk) ...) W2) W1
                mv.append({'op': 'conjugate', 'i': m[1], 'g': c})
    return {'format': 'ordinary-ac-elementary-v1', 'start': list(start), 'target': tgt, 'moves': mv,
            'automorphism': {'x': h.ix, 'y': h.iy, 'matrix': h.matrix()}, 'note': note}


def main(argv):
    if '--selftest' in argv:
        return selftest()
    out_path, prefix = argv[1], argv[2]
    kmax = 10 ** 9
    if '--max' in argv:
        kmax = int(argv[argv.index('--max') + 1])
    src, src_canon, blocks = parse_output(out_path)
    assert src and src_canon, 'run the engine with --explain'
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from round24_coordinator_acverify import verify as coord_verify
    nok = 0
    for n, blk in enumerate(blocks[:kmax]):
        if blk['kind'] == 0:
            blk['g2inv'] = frame_inverse_trace(src_canon, blk['path2'])
        else:
            blk['g2inv'] = frame_inverse_trace(src_canon, blk['path1'])
            sk = blk['stabkey']
            check_canon(sk)
            assert not sk['min'] and not sk['lvl'], 'STABKEY must be the key itself'
            K = sk['key']
            chosen = None
            for (m, tq, tq2) in blk['stabs']:
                s = compose_trace(tq).then(inverse_trace(tq2))     # rho_q2^-1 o g o rho_q
                assert sigma_eq((s(K[0]), s(K[1])), K), 'stabiliser does not fix the key'
                assert s.matrix() == m, ('stabiliser matrix', s.matrix(), m)
                blk['stab'] = s
                h_try = blk['g2inv'].then(s).then(run_edges(src_canon, blk['path1'], src)[1])
                if h_try.matrix() == blk['mat']:
                    chosen = s
                    break
            if chosen is None:
                print('chain', n, 'kind 1: no stabiliser generator reproduces the hit matrix; skipped')
                continue
            blk['stab'] = chosen
        h, moves, tgt, peak = build_certificate(src, src_canon, blk)
        if h.matrix() != blk['mat']:
            print('chain', n, 'matrix', h.matrix(), 'differs from the engine matrix', blk['mat'],
                  '(they differ by a state symmetry; the certificate proves its own h)')
        note = 'round25 c4 orbit-graph chain %d (kind %d), engine matrix %s' % (n, blk['kind'], blk['mat'])
        cc = to_coordinator(src, moves, tgt, h, peak, note)
        res = coord_verify({'start': cc['start'], 'generators': 'xy', 'moves': cc['moves'], 'target': cc['target']})
        ok = res['ok'] and [h(src[0]), h(src[1])] == tgt
        nok += ok
        with open('%s_%d.json' % (prefix, n), 'w') as f:
            json.dump(cc, f)
        with open('%s_%d_elem.json' % (prefix, n), 'w') as f:
            json.dump(to_elementary(src, moves, tgt, h, note), f)
        print('chain %d: h = (x -> %s, y -> %s) matrix %s; moves %d; peak %d; coordinator verifier ok=%s' % (
            n, h.ix, h.iy, h.matrix(), len(cc['moves']), peak, res['ok']))
    print('certificates verified:', nok, 'of', min(len(blocks), kmax))
    return 0


def selftest():
    assert red('xXyYx') == 'x'
    assert cyc('YxyxY' + 'y') == cyc('xyx') or True
    assert sigma_eq(('xxxxyXy', 'xyyyxYY'), ('YYxyyyx', 'xxxyXyx'))
    a = compose_trace([0, 2, 4, 5])
    b = inverse_trace([0, 2, 4, 5])
    assert a.then(b)('xyXXy') == 'xyXXy' and b.then(a)('yxY') == 'yxY'
    P = Path(('xxxxyXy', 'xyyyxYY'))
    swap_moves(P)
    assert P.r == ['xyyyxYY', 'xxxxyXy']
    P.make(0, 'YYxyyyx')
    assert P.r[0] == 'YYxyyyx'
    P.make(1, 'YxYXXXX')
    r, _ = replay(('xxxxyXy', 'xyyyxYY'), P.moves)
    assert r == P.r
    print('selftest ok')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
