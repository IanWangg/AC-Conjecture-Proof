#!/usr/bin/env python3
"""Round 39, track collapse: Theorem U (research/round-39-collapse.md §4.3).  For every k >= 3 and every m in Z,
P(m,+) = x^k y x^-1 y^m x^-k y is conjugate neither to P(m+30,+) nor to its inverse in G_k = <x, y | W2_k>,
W2_k = x^k y x^-1 y^-3 x y x^-k y^2.

The representation: for L > 1 put t = L + 1/L, d = sqrt(1 - 1/(t(t-1)(t+2))) in (sqrt(7/8), 1),
  A = (d 1; d^2-1 d),  B = diag(L, 1/L),  r = d (L^2-1)/L^2 + 1/(L^2 d (L^3+1)),  X = B A^-1 B^-3 A B.
Part 1 (sympy, exact): (A - r) X = B^-2 (A - r) identically on d^2 = R(L); tr AB = tr AB^-1; det(A - r) > 0;
  Q = (A - r)^-1 B (A - r) B A^-1 has q22 = d (L+1)/(L (L^2+1)) and q11 = q22 L^3; limits at L -> 1+.
Part 2 (mpmath, 50 digits, independent of part 1): for k = 3..KMAX find L_k in (1, oo) with
  F_k(L) = k*theta(L) - psi(L) = 0 (theta = arccos d, psi = arg(mu - r), mu = e^{i theta}) by bisection, build A, B
  numerically and evaluate W2_k(A, B) and the traces of P(m,+), P(m+30,+) letter by letter.
Usage: python3 experiments/round39_collapse_w2uniform.py [KMAX]
"""
import sys
import sympy as sp
from mpmath import mp, mpf, mpc, sqrt, acos, arg, pi, matrix, eye, mnorm


def part1():
    d, L = sp.symbols('d L', positive=True)
    tau = L + 1 / L
    R = sp.together(1 - 1 / (tau * (tau - 1) * (tau + 2)))
    A = sp.Matrix([[d, 1], [d ** 2 - 1, d]])
    Ai = sp.Matrix([[d, -1], [-(d ** 2 - 1), d]])
    assert sp.simplify(A * Ai - sp.eye(2)) == sp.zeros(2, 2)
    B = sp.diag(L, 1 / L)
    X = B * Ai * sp.diag(L ** -3, L ** 3) * A * B
    r = d * (L ** 2 - 1) / L ** 2 + 1 / (L ** 2 * d * (L ** 3 + 1))
    C = A - r * sp.eye(2)

    def red(e):
        e = sp.together(sp.expand(e))
        n, dn = sp.fraction(e)

        def rd(p):
            out = 0
            for (k,), c in sp.Poly(sp.expand(p), d).terms():
                out += c * R ** (k // 2) * d ** (k % 2)
            return sp.together(out)
        return sp.simplify(rd(n) / rd(dn))
    M = C * X - sp.diag(L ** -2, L ** 2) * C
    ok1 = all(red(M[i, j]) == 0 for i in range(2) for j in range(2))
    print('R(L) = d^2 =', sp.factor(R), '  (= 1 - 1/(t(t-1)(t+2)), t = L + 1/L)')
    print('(A - r) X = B^-2 (A - r) on the curve:', ok1)
    ok2 = sp.simplify((A * B).trace() - (A * B.inv()).trace()) == 0
    print('tr AB = tr AB^-1:', ok2)
    detC = sp.factor(red(C.det()))
    print('det(A - r) =', detC)
    Q = C.inv() * B * C * B * Ai
    q22 = sp.factor(red(Q[1, 1]))
    ok3 = sp.simplify(red(Q[0, 0] - Q[1, 1] * L ** 3)) == 0
    print('q22 =', q22, '   q11 = q22 L^3:', ok3)
    d1 = sp.sqrt(sp.Rational(7, 8))
    r1 = sp.limit(r.subs(d, sp.sqrt(R)), L, 1, '+')
    print('L -> 1+: d^2 ->', sp.limit(R, L, 1, '+'), '  r ->', sp.nsimplify(r1), '  cos(psi) = (d - r)/|mu - r| ->',
          sp.nsimplify(sp.simplify((d1 - r1) / sp.sqrt((d1 - r1) ** 2 + 1 - d1 ** 2))), '= cos(2 theta_1) =',
          sp.nsimplify(2 * d1 ** 2 - 1))
    return ok1 and ok2 and ok3


def part2(kmax):
    mp.dps = 50

    def data(L):
        t = L + 1 / L
        d = sqrt(1 - 1 / (t * (t - 1) * (t + 2)))
        th = acos(d)
        mu = mpc(d, sqrt(1 - d * d))
        r = d * (L ** 2 - 1) / L ** 2 + 1 / (L ** 2 * d * (L ** 3 + 1))
        return d, th, arg(mu - r)

    def F(k, L):
        d, th, ps = data(L)
        return k * th - ps
    worst_W, min_gap = mpf(0), None
    Ls = {}
    for k in range(3, kmax + 1):
        lo, hi = mpf(1) + mpf(10) ** -30, mpf(2)
        while F(k, hi) > 0:
            hi *= 2
        assert F(k, lo) > 0
        for _ in range(200):
            mid = (lo + hi) / 2
            if F(k, mid) > 0:
                lo = mid
            else:
                hi = mid
        Lk = (lo + hi) / 2
        Ls[k] = Lk
        d, th, ps = data(Lk)
        A = matrix([[d, 1], [d * d - 1, d]])
        B = matrix([[Lk, 0], [0, 1 / Lk]])
        Ai, Bi = A ** -1, B ** -1
        W = A ** k * B * Ai * Bi ** 3 * A * B * Ai ** k * B ** 2
        worst_W = max(worst_W, mnorm(W - eye(2), 1))
        for m in range(-40, 41):
            P1 = A ** k * B * Ai * (B ** m if m >= 0 else Bi ** (-m)) * Ai ** k * B
            P2 = A ** k * B * Ai * (B ** (m + 30) if m + 30 >= 0 else Bi ** (-m - 30)) * Ai ** k * B
            g = abs((P1[0, 0] + P1[1, 1]) - (P2[0, 0] + P2[1, 1]))
            min_gap = g if min_gap is None else min(min_gap, g)
    print(f'k = 3..{kmax}: L_k found in (1, oo) for every k (e.g. L_3 = {mp.nstr(Ls[3], 12)}, L_5 = {mp.nstr(Ls[5], 12)}, '
          f'L_6 = {mp.nstr(Ls[6], 12)}, L_{kmax} = {mp.nstr(Ls[kmax], 12)}); max |W2_k(A,B) - I| = {mp.nstr(worst_W, 3)}; '
          f'min over k and m in [-40,40] of |tr P(m,+) - tr P(m+30,+)| = {mp.nstr(min_gap, 6)}')
    return worst_W < mpf(10) ** -30


if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    a = part1()
    b = part2(kmax)
    print('ALL OK' if a and b else 'FAILED')
