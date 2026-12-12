#!/usr/bin/env python3
"""Round 24 (quotients track): second, independent check (sympy's coset enumeration) of the finite
group computations of round24_quotients_triangles.py and round24_quotients_knots.py.

Requires sympy (e.g. pip install --target <scratch>/pylib sympy; then PYTHONPATH=<scratch>/pylib).
Usage: python3 round24_quotients_sympycheck.py [case ...]
  cases: '(8)' '(9)' '(10)'  orders of <a,b | a^p1, b^p2, c(g,h)>, c = y^-1 x^3 y x^-4 (expected 3, 4, 6)
         '(7b)'              index of <a> and <b> in D(2,3,7)/<<c'(g,h)>>, c' = x^-1 y^3 x y^-4
                             (index 1 means the cokernel is cyclic, hence trivial: D(2,3,7) is perfect)
         'knots'             cokernels of y^-1 x^3 y x^-4 for 4_1 and 5_2 with the meridian pair (expected 1)
  default: '(8)' '(9)' '(10)' 'knots'
"""
import sys
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.coset_table import coset_enumeration_r

F, a, b = free_group('a b')
INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
IXY = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def W(s):
    m = {'a': a, 'A': a**-1, 'b': b, 'B': b**-1}
    r = F.identity
    for c in s:
        r = r * m[c]
    return r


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


BS = 'YxxxyXXXX'  # y^-1 x^3 y x^-4


def order(rels, subgroup=(), max_cosets=500000):
    G = FpGroup(F, [W(r) for r in rels])
    C = coset_enumeration_r(G, [W(s) for s in subgroup], max_cosets=max_cosets)
    C.compress()
    return len(C.table)


def main():
    cases = sys.argv[1:] or ['(8)', '(9)', '(10)', 'knots']
    tri = {'(8)': (['aaa', 'bbb'], 'abb', 'bba'),
           '(9)': (['aa', 'bbbb'], 'abb', 'bbbabbb'),
           '(10)': (['aa', 'bbb'], 'ababb', 'bbaba')}
    for case in cases:
        if case in tri:
            rels, g, h = tri[case]
            print(case, 'order of <a,b | %s, c(g,h)>:' % ', '.join(rels), order(rels + [sub(BS, g, h)]), flush=True)
        elif case == '(7b)':
            g = 'abbab' * 2 + 'bab'
            h = 'bbaba' * 2 + 'ba'
            c = sub(apply_basis(BS, 'y', 'x'), g, h)
            rels = ['aa', 'bbb', 'ab' * 7, c]
            for s in ('a', 'b'):
                print('(7b) index of <%s> in D(2,3,7)/<<c\'(g,h)>>:' % s, order(rels, [s]), flush=True)
        elif case == 'knots':
            for name, rel in [('4_1', 'abABaBAbaB'), ('5_2', 'abaBAbaBABabAB')]:
                print(name, 'cokernel order of y^-1x^3yx^-4 (meridian pair):', order([rel, sub(BS, 'a', 'b')]), flush=True)


if __name__ == '__main__':
    main()
