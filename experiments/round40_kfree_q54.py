#!/usr/bin/env python3
"""Round 40, track kfree: question Q54 (shape 261, framed C0/C1, W = zTZTTTXttzTZxtt) for every K >= 2 (exact).

Why the arc method fails here: the numerical real locus contains the family th arbitrary, phi = 3 pi/4,
b = (1 + i)/2, on which W(A, C, T) = I for EVERY A = diag(a, 1/a).  The Krawczyk test needs an isolated zero
in (phi, b) for each th, which this family is not.
Exact statement (sympy, this script): with c = exp(3 pi i/4), C = diag(c, 1/c), T = ((1+i)/2, 1; -1/2, (1-i)/2)
(det 1), W(A, C, T) = I identically in a, and tr u - tr v = -2i (a - 1)(a + 1)/a.  For K >= 2 take a with
a^K = c: then C = A^K, so x -> A, y -> T is a representation of G_K, and a != +-1 (else a^K = +-1 != c),
so tr u != tr v and u is not conjugate to v^{+-1} in G_K.
Second check (floating point): K-expanded words (z -> x^K) evaluated at A, T for K = 2..40.
Usage: python3 experiments/round40_kfree_q54.py QUESTIONS.json
"""
import sys, json
import numpy as np
import sympy as sp

qs = json.load(open(sys.argv[1]))
q = qs[54]
print('Q54', q['shape'], q['kind'], q['a'], q['b'], 'W', q['W'], 'u', q['u'], 'v', q['v'], 'case K', q['Ks'])
a = sp.symbols('a')
c = sp.nsimplify(sp.expand_complex(sp.exp(3 * sp.pi * sp.I / 4)))
b = (1 + sp.I) / 2; bb = (1 - sp.I) / 2
A = sp.Matrix([[a, 0], [0, 1 / a]]); Ai = sp.Matrix([[1 / a, 0], [0, a]])
C = sp.Matrix([[c, 0], [0, 1 / c]]); Ci = sp.Matrix([[1 / c, 0], [0, c]])
T = sp.Matrix([[b, 1], [b * bb - 1, bb]]); Ti = T.inv()
assert sp.simplify(T.det() - 1) == 0
M = dict(x=A, X=Ai, z=C, Z=Ci, t=T, T=Ti)


def word(w):
    R = sp.eye(2)
    for ch in w:
        R = (R * M[ch]).applyfunc(lambda e: sp.simplify(sp.expand(e)))
    return R


Wm = word(q['W'])
assert all(sp.simplify(e) == 0 for e in (Wm - sp.eye(2))), 'W != I'
print('exact: W(A, C, T) = I for all a')
D = sp.factor(sp.simplify(sp.expand(word(q['u']).trace() - word(q['v']).trace())))
print('exact: tr u - tr v =', D)
assert sp.simplify(D - (-2 * sp.I * (a - 1) * (a + 1) / a)) == 0
# second check, numeric, with K-expanded words
cn = complex(sp.N(c)); bn = complex(sp.N(b))
Tn = np.array([[bn, 1], [abs(bn) ** 2 - 1, bn.conjugate()]]); Tin = np.linalg.inv(Tn)
worst = np.inf; wmax = 0.0
for K in range(2, 41):
    for j in range(K):
        an = np.exp(1j * (3 * np.pi / 4 + 2 * np.pi * j) / K)
        An = np.diag([an, 1 / an]); Ain = np.diag([1 / an, an])
        Mn = dict(x=An, X=Ain, t=Tn, T=Tin)
        def ev(w):
            R = np.eye(2, dtype=complex)
            for ch in w.replace('z', 'x' * K).replace('Z', 'X' * K):
                R = R @ Mn[ch]
            return R
        wmax = max(wmax, np.abs(ev(q['W']) - np.eye(2)).max())
        worst = min(worst, abs(np.trace(ev(q['u'])) - np.trace(ev(q['v']))))
print(f'numeric check K = 2..40, all K-th roots a of c: max |W - I| = {wmax:.2e}, min |tr u - tr v| = {worst:.3f}')
