#!/usr/bin/env python3
"""Round 53 en §1.6 item 5 (research/round-53-en.md): normal forms in a type F one-relator group G_W = K x|_psi <u>
(Magnus-Moldavanskii, via round53_en_psi.Psi): g -> (k, n) with g = k u^n, k a reduced word in the free basis of K.
Solves the word problem of G_W when the Moldavanskii condition holds (g = 1 iff k = () and n = 0).
usage: python3 round53_en_nf.py W [g1 g2 ...]     (prints |k| and n for [x^j, y] (j <= 12), [y^j, x] (j <= 8) and each gi)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_en_psi import Psi, s2w, w2s, subst, rewrite_heights, red, inv

def nf(P, g):
    gu = subst(g, {1: P.X, 2: P.Y})
    hw, hf = rewrite_heights(gu)
    return P.expand(hw), hf

if __name__ == '__main__':
    W = s2w(sys.argv[1]); P = Psi(W)
    print(sys.argv[1], 'Moldavanskii', P.ok, 'rank', P.r, 'u =', w2s(P.us), 'v =', w2s(P.vs))
    if not P.ok: sys.exit(0)
    assert nf(P, W) == ((), 0)
    out = []
    for j in range(1, 13):
        k, n = nf(P, red(s2w('x' * j + 'y' + 'X' * j + 'Y'))); out.append(('[x^%d,y]' % j, len(k), n))
    for j in range(1, 9):
        k, n = nf(P, red(s2w('y' * j + 'x' + 'Y' * j + 'X'))); out.append(('[y^%d,x]' % j, len(k), n))
    print('  |k| of commutators:', out)
    for g in sys.argv[2:]:
        k, n = nf(P, red(s2w(g))); print(' ', g, '-> |k| =', len(k), 'n =', n, ' k =', w2s(k, 'ab')[:200] if P.r <= 2 else k[:60])
