#!/usr/bin/env python3
"""Round 24 (quotients track): AK(3) class coordinates in 2-bridge knot groups (meridian pairs).

For the 2-bridge knot K(p/q) the knot group is <a,b | a w = w b> with
w = b^e1 a^e2 b^e3 ... (p-1 letters), e_i = (-1)^floor(i q / p) (Schubert normal form);
a, b are meridians.  Surjection phi: x -> a, y -> b.  For several class coordinates c of AK(3)
(images of y^-1 x^3 y x^-4, x^3 y^-4, x^2 y^-3, the braid relator x y x y^-1 x^-1 y^-1 and
x^2 y^-7 under a few bases (u,v)), print the order of the cokernel G/<<phi(c)>> found by coset
enumeration (None = coset limit reached, no conclusion).  A cokernel of order 1 means the
coordinate normally generates G, so (G, phi) does not obstruct AK(3) (research-h Thm 1 /
research-th05 Thm 1).  Only the meridian Nielsen class is treated; hyperbolic 2-bridge knot
groups have infinitely many Nielsen classes of generating pairs (Heusener-Weidmann,
arXiv:0902.0799).
Usage: python3 round24_quotients_knots.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_quotients_cosets import index

IXY = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}

def inv_xy(w):
    return ''.join(IXY[c] for c in reversed(w))

def apply_basis(word, u, v):
    m = {'x': u, 'X': inv_xy(u), 'y': v, 'Y': inv_xy(v)}
    return ''.join(m[c] for c in word)

def to_ab(w):
    return w.translate(str.maketrans('xXyY', 'aAbB'))

def two_bridge(p, q):
    w = ''
    for i in range(1, p):
        e = (-1) ** ((i * q) // p)
        L = 'b' if i % 2 == 1 else 'a'
        w += L if e > 0 else L.upper()
    wb = w + 'b'
    return 'a' + w + ''.join(INV[c] for c in reversed(wb)), w

COORDS = [('BS  y^-1x^3yx^-4', 'YxxxyXXXX'), ('torus x^3y^-4', 'xxxYYYY'), ('torus x^2y^-3', 'xxYYY'),
          ('braid xyxYXY', 'xyxYXY'), ('torus x^2y^-7', 'xxYYYYYYY')]
BASES = [('x', 'y'), ('y', 'x'), ('xy', 'y'), ('x', 'yx'), ('xY', 'y'), ('x', 'yX')]

def main():
    print('bases (u,v):', BASES)
    for (p, q, name) in [(5, 3, '4_1'), (7, 3, '5_2')]:
        r, w = two_bridge(p, q)
        print('%s = K(%d/%d): relator %s (w = %s)' % (name, p, q, r, w), flush=True)
        for cn, c in COORDS:
            res = [index('ab', [r, to_ab(apply_basis(c, u, v))], [], limit=100000) for (u, v) in BASES]
            print('   %-18s cokernel orders: %s' % (cn, res), flush=True)

if __name__ == '__main__':
    main()
