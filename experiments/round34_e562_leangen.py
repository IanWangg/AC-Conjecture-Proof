#!/usr/bin/env python3
"""Round 34, track e562: data for lean/ACResearch/Round34/E562Family.lean.

For the fixed T(2,5) relator W = xyXYYYXYYYXyxyyy of the family E(n) = (x^n y x^(1-n) y, W) this computes, with
the Round 24 generator (experiments/round24_chirality_leangen.py): a frame theta with theta(x^5 y^2) = k W^e k^-1,
its inverse (Nielsen reduction), the hidden reflection h = theta beta_5 theta^-1 with h(W) = g W^e2 g^-1 and its
matrix, and g2 with iota(W) = g2 W^-1 g2^-1.  Everything is re-checked by free reduction here and by `decide` in Lean.
Usage: python3 round34_e562_leangen.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import torus_type, red, inv, apply, compose, matrix  # noqa: E402
from round24_chirality_leangen import nielsen_inverse, is_inverse, find_conj, L  # noqa: E402

W = 'xyXYYYXYYYXyxyyy'
P, Q, thinv = torus_type(W)
assert (P, Q) == (5, 2)
thinv = (red(thinv[0]), red(thinv[1]))
th = nielsen_inverse(thinv)
assert is_inverse(th, thinv)
e, k = find_conj(red(apply(th, 'x' * P + 'yy')), W)
h = compose(th, compose(('x', 'Y' + 'X' * P), thinv))
h = (red(h[0]), red(h[1]))
e2, g = find_conj(red(apply(h, W)), W)
ei, g2 = find_conj(red(apply(('X', 'Y'), W)), W)
assert ei == -1
print('W =', W, 'T(2,%d)' % P)
print('theta     =', th, '  theta^-1 =', thinv)
print('theta(x^5y^2) = k W^%+d k^-1, k = %s' % (e, k or '1'))
print('h = theta beta_5 theta^-1 =', h, ' h(W) = g W^%+d g^-1, g = %s' % (e2, g or '1'), ' mu(h) =', matrix(h))
print('iota(W) = g2 W^-1 g2^-1, g2 =', g2 or '1')
print()
print('-- Lean:')
print('def relW : F2 := %s' % L(W))
print('def thetaW : MulAut F2 :=')
print('  autOf %s %s %s %s' % (L(th[0]), L(th[1]), L(thinv[0]), L(thinv[1])))
print('    (by decide) (by decide) (by decide) (by decide)')
print('-- hidden_mem_stab₂ thetaW 5 relW %s %s r : %s, %s' % (L(k), L(g), 'Or.inl' if e == 1 else 'Or.inr',
                                                          'Or.inl' if e2 == 1 else 'Or.inr'))
print('-- iota: g2 = %s' % L(g2))
