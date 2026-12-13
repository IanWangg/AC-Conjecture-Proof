#!/usr/bin/env python3
"""Round 27 (cokernel track): the Baumslag-Gersten coordinate of AK(3).

AK(3) ~AC (s0, t0) in F2 with s0 = YXyXYxyxx, t0 = YXyyxYYXYxyx (cyclic-AC path of 17 moves found
by experiments/round26_qn_bfs.cpp, re-verified by experiments/round27_cokernel_census_path.py; literal
move list: certificates/round27_cokernel_ak3_bg_pair.json).  Since
    s0 = (y^-1 x y)^-1 x^-1 (y^-1 x y) x^2,
the cokernel F2/<<s0>> is the Baumslag-Gersten group
    BG = <a, b | (a^b)^-1 a (a^b) = a^2>,   a = x, b = y, a^b = b^-1 a b,
an HNN extension of BS(1,2) = <a, c | c^-1 a c = a^2> with stable letter b, b^-1 a b = c.
BS(1,2) is faithfully represented by affine maps z -> alpha z + beta (right action):
a = (1, 1), c = (2, 0), (al1, be1)(al2, be2) = (al1 al2, al2 be1 + be2);
<a> = {(1, k): k in Z}, <c> = {(2^k, 0)}.

A word w is BG-elliptic if its image in BG is conjugate into BS(1,2) and nontrivial; by Collins'
lemma this holds iff the cyclic Britton reduction of the image has no b-letters and a nontrivial
base element.  Theorem BG' (research/round-27-cokernel.md): if phi(w) has finite order and some
automorphic image alpha(w) is BG-elliptic, then phi does not obstruct AK(3).

Usage:
  python3 -B experiments/round27_cokernel_bg.py --selftest
  python3 -B experiments/round27_cokernel_bg.py --depth 6 --maxlen 60 [WORD ...]
"""
import argparse
import importlib.util
import os
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
ONE = (Fr(1), Fr(0))
A = (Fr(1), Fr(1))
AI = (Fr(1), Fr(-1))


def inv(w): return ''.join(INV[c] for c in reversed(w))


def fr(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cyc(w):
    w = fr(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def canon(w):
    w = cyc(w)
    if not w:
        return ''
    best = None
    for u in (w, inv(w)):
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or (len(r), r) < (len(best), best):
                best = r
    return best


def comm(a, b): return fr(inv(a) + inv(b) + a + b)   # [a,b] = a^-1 b^-1 a b


def mul(g, h):
    return (g[0] * h[0], h[0] * g[1] + h[1])


def in_A(g):
    return g[0] == 1 and g[1].denominator == 1


def in_C(g):
    return g[1] == 0


def phi(g):   # b^-1 a^k b = c^k
    k = int(g[1])
    return (Fr(2) ** k, Fr(0))


def phinv(g):  # b c^k b^-1 = a^k
    al = g[0]
    k = 0
    while al > 1:
        al /= 2
        k += 1
    while al < 1:
        al *= 2
        k -= 1
    assert al == 1
    return (Fr(1), Fr(k))


def syllables(w):
    """cyclic word -> (list of (g_i, e_i)): g_1 b^e_1 g_2 b^e_2 ... (cyclic); or base element."""
    w = cyc(w)
    if not any(c in 'yY' for c in w):
        g = ONE
        for c in w:
            g = mul(g, A if c == 'x' else AI)
        return None, g
    # rotate so that w starts right after a stable letter
    k = max(i for i, c in enumerate(w) if c in 'yY')
    w = w[k + 1:] + w[:k + 1]
    seq = []
    g = ONE
    for c in w:
        if c in 'xX':
            g = mul(g, A if c == 'x' else AI)
        else:
            seq.append((g, 1 if c == 'y' else -1))
            g = ONE
    assert g == ONE
    return seq, None


def cyclic_reduce(seq):
    """seq: cyclic list of (g_i, e_i) meaning ... g_i b^{e_i} g_{i+1} b^{e_{i+1}} ...
    Pinch b^{-1} g b (g in <a>) -> phi(g), b g b^{-1} (g in <c>) -> phinv(g)."""
    changed = True
    while changed and seq:
        changed = False
        n = len(seq)
        for i in range(n):
            j = (i + 1) % n
            e1, e2 = seq[i][1], seq[j][1]
            g = seq[j][0]          # base element between b^{e1} and b^{e2}
            if n >= 2 and e1 == -1 and e2 == 1 and in_A(g):
                h = phi(g)
            elif n >= 2 and e1 == 1 and e2 == -1 and in_C(g):
                h = phinv(g)
            else:
                continue
            # merge: ... g_i b^{e1} g b^{e2} g_{j+1} ...  ->  ... (g_i h g_{j+1}) ...
            if n == 2:
                return [], mul(h, seq[i][0])
            k = (j + 1) % n
            new_g = mul(mul(seq[i][0], h), seq[k][0])
            new_seq = []
            for t in range(n):
                if t in (i, j):
                    continue
                if t == k:
                    new_seq.append((new_g, seq[k][1]))
                else:
                    new_seq.append(seq[t])
            # restore cyclic order starting after removed block
            order = [t for t in range(n) if t not in (i, j)]
            new_seq = [(new_g, seq[k][1]) if t == k else seq[t] for t in order]
            seq = new_seq
            changed = True
            break
    return seq, None


def bg_image(w):
    """('elliptic', g) | ('trivial', ONE) | ('hyperbolic', number of b-letters)."""
    seq, g = syllables(w)
    if seq is None:
        return ('trivial', g) if g == ONE else ('elliptic', g)
    seq, g = cyclic_reduce(seq)
    if not seq:
        return ('trivial', g) if g == ONE else ('elliptic', g)
    return ('hyperbolic', len(seq))


AUTS = {  # images of (x, y)
    'swap': ('y', 'x'), 'invx': ('X', 'y'), 'invy': ('x', 'Y'),
    'x>xy': ('xy', 'y'), 'x>xY': ('xY', 'y'), 'x>yx': ('yx', 'y'), 'x>Yx': ('Yx', 'y'),
    'y>yx': ('x', 'yx'), 'y>yX': ('x', 'yX'), 'y>xy': ('x', 'xy'), 'y>Xy': ('x', 'Xy'),
}


def apply_aut(img, w):
    m = {'x': img[0], 'X': inv(img[0]), 'y': img[1], 'Y': inv(img[1])}
    return fr(''.join(m[c] for c in w))


def search(R, depth, maxlen):
    start = canon(R)
    seen = {start: []}
    frontier = [start]
    for d in range(depth + 1):
        for w in frontier:
            kind, g = bg_image(w)
            if kind == 'elliptic':
                return (w, g, seen[w]), len(seen)
        if d == depth:
            break
        nf = []
        for w in frontier:
            for name, img in AUTS.items():
                u = canon(apply_aut(img, w))
                if len(u) > maxlen or u in seen:
                    continue
                seen[u] = seen[w] + [name]
                nf.append(u)
        frontier = nf
    return None, len(seen)


def fmt(g):
    return '(alpha=%s, beta=%s)' % (g[0], g[1])


def conj_to_a(g):
    """g = (1, beta) is conjugate in BS(1,2) to a (= (1, 1)) iff beta is a power of 2."""
    if g[0] != 1 or g[1] <= 0:
        return False
    b = g[1]
    while b.denominator > 1:
        b *= 2
    while b.numerator % 2 == 0:
        b /= 2
    return b == 1


def selftest():
    s0 = 'YXyXYxyxx'
    assert bg_image(s0) == ('trivial', ONE)
    xy = fr('Y' + 'x' + 'y')                       # x^y = y^-1 x y = c
    assert bg_image(fr(inv(xy) + 'x' + xy))[0] == 'elliptic'   # c^-1 a c (= a^2 in BG; conjugate to a)
    assert bg_image(fr(inv(xy) + 'x' + xy + 'XX')) == ('trivial', ONE)   # c^-1 a c a^-2 = 1 in BG
    k, g = bg_image(comm('x', xy))
    assert k == 'elliptic' and conj_to_a(g), g                            # [x, x^y] = x in BG
    w1 = comm('x', xy)
    w1y = fr('Y' + w1 + 'y')
    w2 = comm(w1, w1y)                                                       # in F2'', = x in BG
    k, g = bg_image(w2)
    assert k == 'elliptic' and conj_to_a(g), (k, g)
    assert bg_image('y')[0] == 'hyperbolic'
    assert bg_image('yxY') == ('elliptic', A)
    assert bg_image(fr(comm('x', xy) + 'X')) == ('trivial', ONE)          # [x, x^y] x^-1 = s0 (cyclically)
    assert bg_image('YxyxYXy')[0] == 'elliptic'   # c a c^-1 (conjugate to a in F2)
    assert bg_image('YYxyyx')[0] == 'hyperbolic'  # b^-1 c b a: c not in <a>
    assert bg_image(fr('YxyYxyxYXyYXy' + 'XXXX'))[0] == 'elliptic'   # c^2 a c^-2 a^-4 ... in BS(1,2)
    assert bg_image(fr('YXyYXyxYxyYxy' + 'XXXX')) == ('trivial', ONE)  # c^-2 a c^2 = a^4
    # a relator of BG conjugated stays trivial
    assert bg_image(fr('xy' + s0 + 'YX')) == ('trivial', ONE)
    return w2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--depth', type=int, default=6)
    ap.add_argument('--maxlen', type=int, default=60)
    ap.add_argument('--f2pp', default='14,16,18,20,22')
    ap.add_argument('words', nargs='*')
    a = ap.parse_args()
    w2 = selftest()
    print('selftest OK; w2 = [[x,x^y],[x^y,x^yy]] =', w2, 'length', len(w2), '-> BG image', bg_image(w2))
    if a.selftest:
        return
    words = list(a.words)
    if not words:
        c = 'XYxy'
        words = [('[x,y]', c), ('[x^2,y^2]', comm('xx', 'yy')), ('[x,[x,y]]', comm('x', c)),
                 ('[y,[x,y]]', comm('y', c)), ('[x^2,y]', comm('xx', 'y')), ('[x,y^2]', comm('x', 'yy')),
                 ('[x^3,y]', comm('xxx', 'y')), ('[x,y^3]', comm('x', 'yyy')),
                 ('w2', w2)]
        spec = importlib.util.spec_from_file_location('f2pp', os.path.join(HERE, 'round27_cokernel_f2pp_enum.py'))
        E = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(E)
        for L in map(int, a.f2pp.split(',')):
            reps = sorted({E.canon(w) for w in E.enum(L)})
            for k, r in enumerate(x for x in reps if not E.is_power(x)):
                words.append(('F2pp_L%d_%d' % (L, k), r))
    else:
        words = [(w, w) for w in words]
    nhit = 0
    for name, w in words:
        hit, nseen = search(w, a.depth, a.maxlen)
        if hit:
            nhit += 1
            u, g, path = hit
            print('%-14s %-26s ELLIPTIC  image %-34s alpha=%s  (%d images)' % (name, w, u, '.'.join(path) or 'id', nseen))
            print('%14s base element %s' % ('', fmt(g)))
        else:
            print('%-14s %-26s none found (%d images, depth %d, maxlen %d)' % (name, w, nseen, a.depth, a.maxlen))
    print('elliptic hits: %d of %d' % (nhit, len(words)))


if __name__ == '__main__':
    main()
