#!/usr/bin/env python3
"""Round 35, track family: exact integer check of the PSL(2)-obstruction for the two-syllable classes
(x^a y x^-b y, x y^c x y^-d) (report research/round-35-family.md section 4).

R(a,b,c,d) = Res_x( U_{p-1}(x), Res_y( U_{q-1}(y), E(x,y) ) ),  E = U_b(x) U_{d-1}(y) y - U_d(y) U_{b-1}(x) x,
p = a+b, q = c+d.  Since U_{p-1}, U_{q-1} are monic with roots 2cos(pi j/p), 2cos(pi l/q), |R| is the product of
|E(x_j, y_l)| over all root pairs, i.e. the product of the Galois-orbit norms printed by round35_family_psl2.py norms.
A prime ell admits a non-trivial G -> PSL(2, F), char F = ell (or ell = 0), only if ell | R; |R| = 1 means no
non-trivial homomorphism to PSL(2, F) for any field F (G perfect, see report).  Exact sympy arithmetic.
Usage: python3 -B experiments/round35_family_resultant.py a,b,c,d [a,b,c,d ...]
"""
import sys
from sympy import symbols, resultant, expand, factorint, Poly
x, y = symbols('x y')
def U(n, t):
    if n == -1: return 0
    u0, u1 = 0, 1
    for _ in range(n): u0, u1 = u1, expand(t*u1 - u0)
    return u1
for arg in sys.argv[1:]:
    a, b, c, d = map(int, arg.split(','))
    p, q = a+b, c+d
    E = expand(U(b, x)*U(d-1, y)*y - U(d, y)*U(b-1, x)*x)
    r1 = resultant(Poly(U(q-1, y), y), Poly(E, y))
    R = resultant(Poly(U(p-1, x), x), Poly(expand(r1.as_expr() if hasattr(r1,'as_expr') else r1), x))
    R = int(R)
    print('(a,b,c,d)=(%d,%d,%d,%d) p=%d q=%d  R=%d  factors %s' % (a, b, c, d, p, q, R, factorint(abs(R)) if R else 'R=0'))
