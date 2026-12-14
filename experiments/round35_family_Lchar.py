#!/usr/bin/env python3
# Round 35, track family (report section 4).  Usage: python3 -B experiments/round35_family_Lchar.py
# SL(2,C) character variety of L = <b,a | a^2, u0^5, v0^2>, u0 = b^-1 a b a b a, v0 = (a b^-1)^3 b^2 (a b^-1)^3 b^2 (a b^-1)
# trace coordinates beta = tr B, gamma = tr AB, tr A = 0.
import sympy as sp
be, ga, q = sp.symbols('beta gamma q')
B = sp.Matrix([[be, -1],[1, 0]]); Bi = sp.Matrix([[0, 1],[-1, be]])
A = sp.Matrix([[0, q],[q-ga, 0]])   # det = -q(q-ga) = 1  <=>  q^2 - ga q + 1 = 0
Ai = -A  # A^2 = -I
def red(e):
    e = sp.expand(e)
    return sp.expand(sp.rem(sp.Poly(e, q), sp.Poly(q**2 - ga*q + 1, q)).as_expr())
def W(word):
    M = sp.eye(2)
    for ch in word:
        M = (M * {'b':B,'B':Bi,'a':A,'A':Ai}[ch]).applyfunc(red)
    return M
# check A^2 = -I
print('A^2 =', (A*A).applyfunc(red))
u0 = 'Bababa'
v0 = 'aBaBaBbb' + 'aBaBaBbb' + 'aB'
tu = sp.expand(red(W(u0).trace())); tv = sp.expand(red(W(v0).trace()))
print('tr u0 =', sp.factor(tu)); print('tr v0 =', sp.factor(tv))
# solve: tv = 0, tu = c with c^4 + ... : U^5 = +-I  <=>  U_4(tu) = 0 (tr of order dividing 10, not +-I)  i.e. c in {2cos(pi j/5)}
c = sp.symbols('c')
res = sp.resultant(sp.Poly(tv, ga), sp.Poly(tu - c, ga))
res = sp.factor(res)
print('resultant in beta, c:', res)
