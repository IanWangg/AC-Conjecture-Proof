#!/usr/bin/env python3
"""Round 56, track en: Alexander module of G = <x, y | r_1, ..., r_m> with H_1(G) = Z.

Usage: python3 round56_en_alex.py r1[,r2,...]      (words in x, y, X = x^-1, Y = y^-1)

phi: G -> Z = <t> with phi(x) = t^a, phi(y) = t^b, (a, b) = (e_y(r1), -e_x(r1)).
With u = x^p y^q (phi(u) = t) and a generator in G' the Alexander module A = G'/G'' is the
cyclic Lambda-module Lambda/(f_1, ..., f_m), Lambda = Z[t, 1/t], where
f_i = phi(d r_i/dx) * (t - 1)/(t^b - 1) up to a unit (Round 56 report, section 1.4 item 9).
For m = 2 the script prints Res(f_1, f_2).  If both f_i are monic with constant term +-1
(after removing the power of t), |Z[t]/(f_1, f_2)| = |Res|, so Res = +-1 means A = 0, i.e. G' is perfect.
Second check: experiments/round56_en_alexcyc.g (abelian invariants of the cyclic covers).
"""
import sys
from sympy import symbols, expand, factor, cancel, Poly, resultant, gcd, factorint

t = symbols('t')


def fox_phi(w, var, a, b):
    pre, res = 0, 0
    for ch in w:
        if ch == 'x':
            if var == 'x':
                res += t**pre
            pre += a
        elif ch == 'X':
            pre -= a
            if var == 'x':
                res -= t**pre
        elif ch == 'y':
            if var == 'y':
                res += t**pre
            pre += b
        elif ch == 'Y':
            pre -= b
            if var == 'y':
                res -= t**pre
        else:
            raise ValueError(ch)
    return expand(res)


def expsum(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def main():
    rels = sys.argv[1].split(',')
    ex, ey = expsum(rels[0])
    a, b = ey, -ex
    print("exponent sums of r1:", (ex, ey), " phi(x) = t^%d, phi(y) = t^%d" % (a, b))
    polys = []
    for r in rels:
        jx, jy = fox_phi(r, 'x', a, b), fox_phi(r, 'y', a, b)
        ok = expand(jx * (t**a - 1) + jy * (t**b - 1)) == 0
        f = factor(cancel(jx * (t - 1) / (t**b - 1)))
        num, den = f.as_numer_denom()
        p = Poly(num, t)
        # strip powers of t (units of Lambda)
        while p.degree() > 0 and p.eval(0) == 0:
            p = Poly(cancel(p.as_expr() / t), t)
        print(r, "exponent sums", expsum(r), "fundamental formula", ok)
        print("   f =", factor(p.as_expr()), "  degree", p.degree(), " lc", p.LC(), " const", p.eval(0))
        polys.append(p)
    if len(polys) == 2:
        R = resultant(polys[0], polys[1])
        print("gcd over Q[t]:", gcd(polys[0], polys[1]).as_expr())
        print("Res(f1, f2) =", R, factorint(abs(R)) if R not in (0, 1, -1) else "")
        if abs(R) == 1 and abs(polys[0].LC()) == 1 and abs(polys[0].eval(0)) == 1:
            print("=> Lambda/(f1, f2) = 0: the Alexander module vanishes, G' = G''")


if __name__ == '__main__':
    main()
