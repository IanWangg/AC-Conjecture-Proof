#!/usr/bin/env python3
"""Round 42, track en: T1 has no non-trivial PSL(2, F) image over any field F (an independent re-derivation of Round 35's
result, used in R38 claim 2); consequence for type (4,4,8) (research/round-42-en.md, 2.5).

T1 = <a, c | a^7, c^11, (ac)^2, (c^-4 a^2)^2>.  An irreducible pair of SL(2) lifts A, C is determined up to conjugacy by
(x, y, z) = (tr A, tr C, tr AC); (ac)^2 = 1 in PSL(2) <=> z = 0, and then A = [[x, -1], [1, 0]], C = [[0, i], [i, y]] realise
(x, y, 0) over any field containing i = sqrt(-1).  The fourth relation holds <=> t := tr(C^-4 A^2) = 0.  a of order 7 and c of
order 11 in PSL(2) give x = +-2cos(2 pi k/7), y = +-2cos(2 pi m/11) (in characteristic 7 resp. 11: x = +-2 resp. y = +-2, the
reductions), and t is even in x and in y.  The script computes t in Z[x, y] and its norm N = Res_x(Res_y(t, f11), f7) over
Q(cos 2pi/7, cos 2pi/11): N = +-1 means t is a unit in every reduction, so no irreducible PSL(2, F) image in any
characteristic; reducible images are solvable, hence trivial, T1 being perfect.  Consequence: the Sym^3 images (which would
be of type (1111, 1111, 22): eigenvalues eta^3, eta, eta^-1, eta^-3 resp. -i, i, -i, i) do not exist in any characteristic,
a sub-locus of the (4,4,8) family excluded independently of the Groebner computations.
usage: python3 -B experiments/round42_en_c1psl2.py      (exact sympy, a few seconds)
"""
import sympy as sp

x, y = sp.symbols('x y')
i = sp.I
A = sp.Matrix([[x, -1], [1, 0]])
C = sp.Matrix([[0, i], [i, y]])
Ci = sp.Matrix([[y, -i], [-i, 0]])
ok = (sp.expand(A.det()) == 1 and sp.expand(C.det()) == 1 and sp.expand((A * C).trace()) == 0
      and sp.expand(Ci * C - sp.eye(2)) == sp.zeros(2, 2))
t = sp.expand((Ci ** 4 * A ** 2).trace())
even = sp.expand(t.subs(x, -x) - t) == 0 and sp.expand(t.subs(y, -y) - t) == 0
f7 = sp.minimal_polynomial(2 * sp.cos(2 * sp.pi / 7), x)
f11 = sp.minimal_polynomial(2 * sp.cos(2 * sp.pi / 11), y)
N = sp.resultant(sp.expand(sp.resultant(t, f11, y)), f7, x)
print('setup checks (det A = det C = 1, tr AC = 0, C^-1):', ok)
print('t = tr(C^-4 A^2) =', t, '; even in x and y:', even)
print('f7 =', f7, '; f11 =', f11)
print('norm of t over Q(cos 2pi/7, cos 2pi/11) =', N)
# Sym^3 eigenvalue pattern of an involution of PSL(2): eigenvalues i, -i of the SL(2) lift
lam, mu = i, -i
print('Sym^3 eigenvalues of the involution lift:', [sp.simplify(lam ** (3 - k) * mu ** k) for k in range(4)])
print('ALL CHECKS PASSED' if ok and even and abs(N) == 1 else 'CHECK FAILED')
