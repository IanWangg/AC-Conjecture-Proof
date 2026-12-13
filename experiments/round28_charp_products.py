#!/usr/bin/env python3
"""Round 28 `charp`: Deligne-product points  x (x) y  (labels = pairs, V = V_x V_y, w = w_x w_y,
t = t_x t_y) and the twisted Z/2 point Vec_{Z/2}^omega, checked against the Round-25 templates.

Proposition 5.1 of the report (proved): the product of two solutions is a solution, Z_{x(x)y} = Z_x Z_y
and B_{x(x)y}(s,s') = B_x(s) B_y(s').  This script checks the statements on examples:
  * VecZ2       : Round-26 family E (Z/2 cycle counting), w = (1,1), t = (1, eps), V000000 = V011110 = 1,
                  V000111 = 1 (edge gauge sign +1);
  * VecZ2^omega : the same with the 4-cycle value V011110 = -1 (the non-trivial 3-cocycle of Z/2);
  * Fib5 (x) VecZ2, Fib5 (x) VecZ2^omega  (4 labels, over F_25).
For each: the U, T1, L~ templates (m^6 each) and the T template (m^9), and for the products the
state sums on the named test polyhedra against Z_Fib5 * Z_VecZ2.

  python3 -B experiments/round28_charp_products.py [--noT]
"""
import argparse
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, SP, Point, canon, statesum, fib5_point, test_set  # noqa: E402
from round27_nullsector_verp import check_small_templates, check_T_fast  # noqa: E402


def vecz2_point(F, omega=1, eps=1):
    Vv = {(0, 0, 0, 0, 0, 0): F(1), (0, 1, 1, 1, 1, 0): F(omega), (0, 0, 0, 1, 1, 1): F(1)}
    for k in Vv:
        assert canon(k) == k
    return Point(F, 2, Vv, [F(1), F(1)], [F(1), F(eps)], name="VecZ2%s" % ("" if omega == 1 else "^omega"))


def product_point(A, B, name):
    F = A.F
    assert B.F is F
    m = A.m * B.m
    Vv = {}
    for col in itertools.product(range(m), repeat=6):
        if canon(col) != col:
            continue
        ca = tuple(c // B.m for c in col)
        cb = tuple(c % B.m for c in col)
        v = F.mul(A.V(ca), B.V(cb))
        if v:
            Vv[col] = v
    w = [F.mul(A.w[i], B.w[j]) for i in range(A.m) for j in range(B.m)]
    t = [F.mul(A.t[i], B.t[j]) for i in range(A.m) for j in range(B.m)]
    return Point(F, m, Vv, w, t, name=name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--noT", action="store_true")
    a = ap.parse_args()
    fib = fib5_point(w1=1, sgn=1)
    F = fib.F
    pts = []
    for omega in (1, -1):
        for eps in (1, -1):
            pts.append(vecz2_point(F, omega, eps))
    prods = []
    for B in pts:
        prods.append((B, product_point(fib, B, "Fib5 x %s (t1=%s)" % (B.name, F.fmt(B.t[1])))))
    for P in [fib] + pts + [pr for _, pr in prods]:
        res = check_small_templates(P)
        line = "%-34s m=%d  U %s  T1 %s  Lt %s" % (P.name + ("" if P.m != 2 or P is fib else " (t1=%s)" % F.fmt(P.t[1])),
                                                  P.m, res["U"], res["T1"], res["Lt"])
        if not a.noT:
            nT, badT = check_T_fast(P)
            line += "  T (%d, %d)" % (nT, badT)
        print(line, flush=True)
    # state sums: multiplicativity on the named contractible polyhedra and the torsion controls
    tests = [(nm, d) for nm, d, meta in test_set(fqw_max=0, with_enum=False)]
    from round27_nullsector_core import SP as _SP  # noqa: F401
    mism = 0
    rows = []
    for nm, d in tests:
        P = SP(d, nm)
        if P.nv < 1:
            continue
        zf = statesum(P, fib)
        for B, pr in prods:
            zb = statesum(P, B)
            zp = statesum(P, pr)
            if zp != F.mul(zf, zb):
                mism += 1
        rows.append((nm, P.chi, F.fmt(zf), [F.fmt(statesum(P, B)) for B, _ in prods[:1]]))
    print("multiplicativity Z(Fib5 x B) = Z(Fib5) Z(B): %d polyhedra x %d products, %d mismatches" % (
        len(rows), len(prods), mism))
    for nm, chi, zf, zb in rows:
        if nm.startswith(("Y", "Bing", "abalone", "V2_2", "V2_9", "V2_10", "C2_H1_2_", "C2_H1_3_", "C1_H1_5")):
            print("   %-22s chi=%d  Z_Fib5=%s  Z_VecZ2=%s" % (nm, chi, zf, zb[0]))


if __name__ == "__main__":
    main()
