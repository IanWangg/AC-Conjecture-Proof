#!/usr/bin/env python3
"""Round 24 (quotients track): exotic generating pairs of triangle groups versus AK(3).

Matelski's list of generating pairs of the von Dyck group
    D(p1,p2,p3) = <s1,s2 | s1^p1, s2^p2, (s1 s2)^p3>        (s3 = (s1 s2)^-1)
(as reproduced in E. Dutra, arXiv:2101.05344, Section 3, items (1)-(10)) consists of pairs with an
elliptic (finite-order) entry, items (1)-(7a), and the four "exotic" items (7b), (8), (9), (10).
For the exotic items we show by coset enumeration that a class coordinate of AK(3) has finite
(hence, by research-th10 Thm B, metacyclic) cokernel, so by research-th05 Thm 1+ the surjection
x -> g, y -> h does not obstruct AK(3).

Class coordinate used: c(u,v) = v^-1 u^3 v u^-4 for a basis (u,v) of F(x,y); for every basis this
is a coordinate of a pair in AK(3)'s AC class (research-c BS(3,4) form x^-1 y^3 x y^-4 and
research-d Lemma D6: Aut(F2) is AC-realized on AK(3)'s class).

Letters: a = s1, b = s2, capitals are inverses.  Coset enumeration: round24_quotients_cosets.py
(HLT Todd-Coxeter; 'None' means the coset limit was reached, i.e. no conclusion).
Usage: python3 round24_quotients_triangles.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_quotients_cosets import index

INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
IXY = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}

def inv(w):
    return ''.join(INV[c] for c in reversed(w))

def inv_xy(w):
    return ''.join(IXY[c] for c in reversed(w))

def sub(word, g, h):
    m = {'x': g, 'X': inv(g), 'y': h, 'Y': inv(h)}
    return ''.join(m[c] for c in word)

def apply_basis(word, u, v):
    m = {'x': u, 'X': inv_xy(u), 'y': v, 'Y': inv_xy(v)}
    return ''.join(m[c] for c in word)

BS = 'YxxxyXXXX'   # y^-1 x^3 y x^-4

def main():
    # (A) p-independent bounds: cokernel of the BS coordinate in <a,b | a^p1, b^p2> (no (ab)^p3).
    print('(A) p-independent cokernel orders, basis (u,v) = (x,y):')
    for name, rels, g, h in [('(8)  D(3,3,p): (s1 s2^2, s2^2 s1)', ['aaa', 'bbb'], 'abb', 'bba'),
                             ('(9)  D(2,4,p): (s1 s2^2, s2^3 s1 s2^3)', ['aa', 'bbbb'], 'abb', 'bbbabbb'),
                             ('(10) D(2,3,p): (s1s2s1s2^2, s2^2s1s2s1)', ['aa', 'bbb'], 'ababb', 'bbaba')]:
        r = sub(BS, g, h)
        print('   ', name, ': |<a,b | %s, c(g,h)>| =' % ', '.join(rels), index('ab', rels + [r], [], limit=500000), flush=True)
    # (B) sanity: the pairs generate, for sample p.
    print('(B) index of <g,h> in D(p1,p2,p3) for sample p3:')
    for name, (p1, p2), ps, g, h in [('(8)', (3, 3), [4, 5, 7], 'abb', 'bba'),
                                       ('(9)', (2, 4), [7, 9], 'abb', 'bbbabbb'),
                                       ('(10)', (2, 3), [7, 11], 'ababb', 'bbaba')]:
        for p in ps:
            rels = ['a' * p1, 'b' * p2, 'ab' * p]
            print('    %s D(%d,%d,%d): index' % (name, p1, p2, p), index('ab', rels, [g, h], limit=200000), flush=True)
    # (C) item (7b) in D(2,3,7): g = (s1 s2^2 s1 s2)^2 s2 s1 s2, h = (s2 (s2 s1)^2)^2 s2 s1.
    g = 'abbab' * 2 + 'bab'
    h = 'bbaba' * 2 + 'ba'
    rels = ['aa', 'bbb', 'ab' * 7]
    print('(C) item (7b) in D(2,3,7): g =', g, ' h =', h)
    print('    index of <g,h>:', index('ab', rels, [g, h], limit=400000), flush=True)
    for (u, v) in [('y', 'x'), ('xy', 'y'), ('yx', 'x'), ('y', 'xy')]:
        c = apply_basis(BS, u, v)
        print('    basis (u,v) = (%s,%s): c = %s, |D(2,3,7)/<<c(g,h)>>| =' % (u, v, c),
              index('ab', rels + [sub(c, g, h)], [], limit=400000), flush=True)

if __name__ == '__main__':
    main()
