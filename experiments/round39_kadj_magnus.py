#!/usr/bin/env python3
"""Round 39 kadj: Magnus rewriting of W = XXXXYYxYXyyyXyyyXYxxxxy (the open (K_adj) word of Round 38).
New basis a = x y^-1 (psi(a) = 1, psi = 3e_x + 2e_y), b = y a^-2 (psi(b) = 0), i.e. x = a b a^2, y = b a^2 (a written x, b written y).
Rewrites the cyclic relator in b_i = a^i b a^-i and prints the index range: if the extreme indices occur once, G_W = F_n x| Z
(free-by-cyclic, n = max - min).  Usage: python3 round39_kadj_magnus.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, ccanon, apply, ab
W = 'XXXXYYxYXyyyXyyyXYxxxxy'
u = 'XXXyxxy'; t7 = 'XXXXyxxxy'; t5 = 'XYxYYYxYXyyyXyyy'
print('ab', ab(W), ab(u), ab(t7), ab(t5))
# new basis: a (psi=1), b (psi=0): x = a b a a, y = b a a   (letters: a,A,b,B -> use x->a? use separate alphabet)
# represent words in a,b with letters 'x'->a,'y'->b to reuse tools
phi = ('xyxx', 'yxx')   # x -> a b a^2 , y -> b a^2  (a written as x, b as y)
for name, w in [('W', W), ('u', u), ('t7', t7), ('t5', t5)]:
    v = cred(apply(phi, w)); print(name, v, len(v), ab(v))
# rewrite cyclic word V (letters x=a, y=b) with e_a = 0 into b_i = a^i b a^-i
def rewrite(V):
    # rotate so that we start right; compute prefix a-exponent
    out = []; h = 0
    for c in V:
        if c == 'x': h += 1
        elif c == 'X': h -= 1
        elif c == 'y': out.append((h, 1))
        else: out.append((h, -1))
    return out, h
V = cred(apply(phi, W))
rw, h = rewrite(V)
print('total a exponent', h)
print('rewritten', rw)
idx = [i for i, e in rw]
print('index range', min(idx), max(idx))
from collections import Counter
print(Counter(idx))
