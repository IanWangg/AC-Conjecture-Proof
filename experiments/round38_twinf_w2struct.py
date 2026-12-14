#!/usr/bin/env python3
"""Round 38 twinf: structure of W2 = xxxxyXXXYYYXYYYXYxyyyxyyyxyyy (exact free-group / free-product identities)."""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, ccanon, apply, mat
W2 = 'xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'; r0 = 'xxxxyXXXy'; s0 = 'xyXYYYXYYYXyxyyy'; t2 = 'xxxyXXy'
tau = ('XYYY', 'y')
tr0 = cred(apply(tau, r0))
# (1) W2 is the junction word t2 . tau(r0)^-1  (exact cyclic identity, up to inversion)
J = red(t2 + inv(tr0))
print('(1) t2 . tau(r0)^-1 =', J, ' cyclic class equals W2:', ccanon(J) == ccanon(W2))
# (1') applying tau: W2 ~ tau(t2) . tau^2(r0)^-1 with tau(t2) ~ s0, tau^2 = conjugation by y^3
J2 = red(apply(tau, t2) + inv(apply(tau, tr0)))
print("(1') tau(t2) ~ s0:", ccanon(cred(apply(tau, t2))) == ccanon(s0), ' tau^2(r0) = y^3 r0 y^-3:',
      red(apply(tau, tr0)) == red('yyy' + r0 + 'YYY'), ' W2 ~ (tau t2 . tau^2(r0)^-1)^{+-1}:', ccanon(cred(J2)) == ccanon(W2))
# (2) t2 = x^3 y x^-2 y is a T(2,5) relator, r0 a T(2,7) relator
print('(2) (x, x^2 y)(t2) ~ x^5y^2:', ccanon(cred(apply(('x', 'xxy'), t2))) == ccanon('xxxxxyy'),
      '  (x, yxxx)(r0) ~ x^7y^2:', ccanon(cred(apply(('x', 'yxxx'), r0))) == ccanon('xxxxxxxyy'))
# (3) in Lambda = <g> * <j | j^2> with x = g^-3 j, y = g^2: tau = conj by g^3 and R = [P0, j], P0 = j . x^3 y x^-2
from round38_twinf_lam import lam, nf, mul, inv as linv, conj, cyc, cycwords, show
g3 = [('g', 3)]; jj = [('j', 1)]
print('(3) tau = conj(g^3) on x, y:', conj(g3, lam('x')) == lam('XYYY'), conj(g3, lam('y')) == lam('y'))
P0 = mul(jj, lam('xxxyXX'))
comm = mul(mul(P0, jj), mul(linv(P0), jj))
print('    [P0, j] ~ lam(W2)^{+-1} cyclically:', tuple(cyc(comm)) in cycwords(lam(W2)) or tuple(cyc(comm)) in cycwords(linv(lam(W2))))
print('    P0 =', show(P0), '  parity (g-exp + #j) =', sum(e for t, e in P0 if t == 'g') + sum(1 for t, e in P0 if t == 'j'))
print('    lam(r0) ~ P0 . j g^2 cyclically (r0 = conjugate of P0 j g^2 in Lambda):', tuple(cyc(mul(P0, [('j', 1), ('g', 2)]))) in cycwords(lam(r0)))
print('    note: P0 = j u with u = lam(xxxyXX) = x^3 y x^-2, so Lambda_W2 = <g, j | j^2, [j, u]> (u commutes with j)')
