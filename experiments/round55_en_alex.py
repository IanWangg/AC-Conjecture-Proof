#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §3): Alexander polynomials of G_W and of G-bar_W = <x, y | W, nu(W)>.
For a relator W with H_1(G_W) = Z (phi(x) = e_y(W), phi(y) = -e_x(W), gcd 1), the Fox derivatives dW/dx, dW/dy pushed to
Z[t, t^-1] by x -> t^phi(x), y -> t^phi(y) satisfy (dW/dx)(t^phi(x) - 1) + (dW/dy)(t^phi(y) - 1) = 0, and
Delta_W = gcd of the two (up to units); H_1(ker phi) = Z[t^+-]/(Delta_W) for a two-generator one-relator group.  For
G-bar_W, H_1(ker phi) is the quotient of Z[t^+-]^2 / (Fox rows of W and nu W) ... = Z[t^+-]/(Delta_W(t), Delta_nuW(t)) and the
script prints Delta_W, Delta_{nu W} and the resultant Res(Delta_W, Delta_{nu W}); if it is +-1 the ideal is the unit ideal
(Res lies in it), so H_1(ker phi) = 0: the kernel K-bar of G-bar_W -> Z is PERFECT.
usage: round55_en_alex.py W [W2 ...]"""
import sys
from sympy import symbols, Poly, gcd, resultant, factor, expand, cancel, div
t = symbols('t')
def fox(W, phx, phy):
    # returns (dW/dx, dW/dy) as Laurent polynomials multiplied by a power of t to clear negatives: dict exponent -> coeff
    dx, dy = {}, {}; h = 0
    for ch in W:
        if ch == 'x': dx[h] = dx.get(h, 0) + 1; h += phx
        elif ch == 'X': h -= phx; dx[h] = dx.get(h, 0) - 1
        elif ch == 'y': dy[h] = dy.get(h, 0) + 1; h += phy
        else: h -= phy; dy[h] = dy.get(h, 0) - 1
    assert h == 0
    return dx, dy
def topoly(d):
    m = min(d) if d else 0
    return expand(sum(c * t**(e - m) for e, c in d.items()))
def delta(W, ph=None):
    ex = W.count('x') - W.count('X'); ey = W.count('y') - W.count('Y')
    phx, phy = ph if ph else (ey, -ex)
    dx, dy = fox(W, phx, phy)
    g = gcd(Poly(topoly(dx), t), Poly(topoly(dy), t))
    p = Poly(g, t)
    # strip powers of t
    while p.eval(0) == 0 and p.degree() > 0: p = Poly(cancel(p.as_expr() / t), t)
    return p, (phx, phy)
for W in sys.argv[1:]:
    nu = W.swapcase()
    d1, ph = delta(W); d2, _ = delta(nu, ph)   # nu W with the SAME phi as W (G-bar_W = <x, y | W, nu W>)
    print('W', W, 'phi(x), phi(y) =', ph)
    print('  Delta_W     =', factor(d1.as_expr()), ' degree', d1.degree())
    print('  Delta_nuW   =', factor(d2.as_expr()), ' degree', d2.degree())
    print('  Res(Delta_W, Delta_nuW) =', resultant(d1.as_expr(), d2.as_expr(), t))
    print('  Delta_W(1) =', d1.eval(1))
