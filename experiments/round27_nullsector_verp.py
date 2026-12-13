#!/usr/bin/env python3
"""Round 27 `nullsector`: the Verlinde family Ver_p^+ for all small primes p >= 5, built from CLASSICAL
SU(2) Racah-Wigner 6j-symbols reduced mod p (at the prime above p, q = exp(i pi/p) = -1, q^2 = 1 and
[n]_q = (-1)^(n-1) n, so up to signs the SO(3)_(p-2) data reduce to these), restricted to the
integer spins j = 0..(p-3)/2 with admissibility j1 + j2 + j3 <= p - 2.

  labels j = 0..(p-3)/2 (m = (p-1)/2 labels), w_j = 2j+1 mod p, t_j = (-1)^j,
  V(col) = (-1)^(j1+...+j6) {j1 j2 j3; j4 j5 j6} mod p,  (j1..j6) = (c01, c02, c03; c23, c13, c12),
  Delta(a,b,c) = sqrt((a+b-c)!(a-b+c)!(-a+b+c)!/(a+b+c+1)!) in F_{p^2}, ONE root fixed per triad.

Every factorial in a denominator has argument <= p-2 (admissibility), so the reduction is defined.
p = 5 gives Fibonacci mod 5, p = 7 gives Ver_7^+ (checked against round27_nullsector_core by state sums,
which are gauge invariant, and by V^2).  p = 11, 13 give 5- and 6-label null-sector points.

Checks (exact, F_{p^2}):
  (1) Round-25 hand templates U, T1, Lt (m^6 equations each) and T (m^9 equations; streamed);
  (2) bubble weights B on all admissible triads, and sum_j w_j^2;
  (3) p = 5, 7: state sums equal to those of fib5_point / ver7_point on the small test polyhedra;
  (4) state sums on the test set and the Bobtcheva-Quinn law Z = c t1^-2 (b2 = 0, p does not divide t1),
      0 otherwise, at chi >= 1; values on Y7 / Y3 / Y5 / Y9 / Bing / abalone / acyclic polyhedra.

usage: python3 -B experiments/round27_nullsector_verp.py p [--noT] [--second] [--maxdisks N] [--fqw K] [--out FILE]
"""
from __future__ import annotations

import itertools
import json
import os
import sys
import time
from fractions import Fraction
from math import factorial

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, SP, Point, canon, statesum, test_set  # noqa: E402


def fsqrt(F, x):
    """a square root of x in F = GF(p, 2) (s^2 = nr)."""
    p = F.p
    for y in range(F.q):
        if F.mul(y, y) == x:
            return y
    raise ValueError("no square root")


def verp_point(p):
    F = GF(p, 2)
    m = (p - 1) // 2
    labels = list(range(m))

    def adm(a, b, c):
        return a + b >= c and b + c >= a and c + a >= b and a + b + c <= p - 2

    def red(fr):
        fr = Fraction(fr)
        assert fr.denominator % p != 0
        return F.mul(F(fr.numerator % p), F.inv(F(fr.denominator % p)))
    droot = {}
    for a, b, c in itertools.combinations_with_replacement(labels, 3):
        if adm(a, b, c):
            d2 = Fraction(factorial(a + b - c) * factorial(a - b + c) * factorial(-a + b + c),
                          factorial(a + b + c + 1))
            droot[(a, b, c)] = fsqrt(F, red(d2))

    def D(a, b, c):
        return droot[tuple(sorted((a, b, c)))]

    def sixj(j1, j2, j3, j4, j5, j6):
        tri = [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]
        if not all(adm(*t) for t in tri):
            return 0
        A = [sum(t) for t in tri]
        Bs = [j1 + j2 + j4 + j5, j2 + j3 + j5 + j6, j3 + j1 + j6 + j4]
        s = Fraction(0)
        for z in range(max(A), min(Bs) + 1):
            den = 1
            for b in Bs:
                assert b - z <= p - 2
                den *= factorial(b - z)
            for a in A:
                assert z - a <= p - 2
                den *= factorial(z - a)
            s += Fraction((-1) ** z * factorial(z + 1), den)
        v = red(s)
        for t in tri:
            v = F.mul(v, D(*t))
        return v
    Vv = {}
    for col in itertools.product(labels, repeat=6):
        if canon(col) != col:
            continue
        c01, c02, c03, c12, c13, c23 = col
        v = sixj(c01, c02, c03, c23, c13, c12)
        if sum(col) % 2:
            v = F.neg_t[v]
        if v:
            Vv[col] = v
    w = [F((2 * j + 1) % p) for j in labels]
    t = [F(1) if j % 2 == 0 else F(p - 1) for j in labels]
    return Point(F, m, Vv, w, t, name=f"Ver{p}+")


def check_small_templates(pt):
    from round25_statesum_core import Labels
    from round25_statesum_equations import lhs_vertex, rhs_U, rhs_T1, rhs_Lt
    from round27_nullsector_verify import vals_for_names
    lab = Labels(pt.m)
    vals = vals_for_names(pt, lab.names)
    F = pt.F

    def ev(terms):
        tot = 0
        for c, mono in terms:
            x = F(c)
            for i in mono:
                x = F.mul(x, vals[i])
            tot = F.add(tot, x)
        return tot
    res = {}
    for kind, fn in (("U", rhs_U), ("T1", rhs_T1), ("Lt", rhs_Lt)):
        n = bad = 0
        for six in itertools.product(range(pt.m), repeat=6):
            n += 1
            if ev(lhs_vertex(lab, *six)) != ev(fn(lab, *six)):
                bad += 1
        res[kind] = (n, bad)
    return res


def check_T_fast(pt):
    """the T template (round25_statesum_equations.lhs_T / rhs_T), written out:
    V(j0,j1,j2,u01,u02,u12) V(j0,j1,j2,w01,w02,w12)
        = sum_J w_J prod_i V(j_i, u(i,i+1), u(i,i+2), w(i,i+1), w(i,i+2), J)."""
    from round25_statesum_equations import lhs_T, rhs_T
    from round25_statesum_core import Labels
    from round27_nullsector_verify import vals_for_names
    F = pt.F
    m = pt.m
    Vc = pt.Vc
    mul, add = F.mul_t, F.add_t
    w = pt.w
    rng = range(m)
    # spot-check the written-out form against the template functions on random colourings
    import random
    lab = Labels(m)
    vals = vals_for_names(pt, lab.names)
    rnd = random.Random(27)

    def ev(terms):
        tot = 0
        for c, mono in terms:
            x = F(c)
            for i in mono:
                x = F.mul(x, vals[i])
            tot = F.add(tot, x)
        return tot

    def c_(d, i, k):
        return d[(min(i, k), max(i, k))]
    for _ in range(300):
        j = tuple(rnd.randrange(m) for _ in range(3))
        cuv = tuple(rnd.randrange(m) for _ in range(3))
        cwv = tuple(rnd.randrange(m) for _ in range(3))
        cu = {(0, 1): cuv[0], (0, 2): cuv[1], (1, 2): cuv[2]}
        cw = {(0, 1): cwv[0], (0, 2): cwv[1], (1, 2): cwv[2]}
        l1 = ev(lhs_T(lab, j, cu, cw))
        l2 = mul[Vc[j + cuv]][Vc[j + cwv]]
        r1 = ev(rhs_T(lab, j, cu, cw))
        r2 = 0
        for J in rng:
            x = w[J]
            for i in range(3):
                jj, kk = (i + 1) % 3, (i + 2) % 3
                x = mul[x][Vc[(j[i], c_(cu, i, jj), c_(cu, i, kk), c_(cw, i, jj), c_(cw, i, kk), J)]]
            r2 = add[r2][x]
        assert l1 == l2 and r1 == r2, "written-out T template disagrees with round25 template"
    n = bad = 0
    for j0 in rng:
        for j1 in rng:
            for j2 in rng:
                for u01 in rng:
                    for u02 in rng:
                        for u12 in rng:
                            Vu = Vc[(j0, j1, j2, u01, u02, u12)]
                            for w01 in rng:
                                for w02 in rng:
                                    for w12 in rng:
                                        n += 1
                                        lhs = mul[Vu][Vc[(j0, j1, j2, w01, w02, w12)]]
                                        rhs = 0
                                        # i = 0: (j0, u01, u02, w01, w02, J); i = 1: (j1, u12, u01, w12, w01, J);
                                        # i = 2: (j2, u02, u12, w02, w12, J)
                                        for J in rng:
                                            a = Vc[(j0, u01, u02, w01, w02, J)]
                                            if not a:
                                                continue
                                            b = Vc[(j1, u12, u01, w12, w01, J)]
                                            if not b:
                                                continue
                                            c = Vc[(j2, u02, u12, w02, w12, J)]
                                            if not c:
                                                continue
                                            rhs = add[rhs][mul[mul[w[J]][a]][mul[b][c]]]
                                        if lhs != rhs:
                                            bad += 1
    return n, bad


def tors_info(P):
    b1, tor, b2 = P.homology()
    t1 = 1
    for x in tor:
        t1 *= x
    return b1, tor, b2, t1


def main():
    p = int(sys.argv[1])
    noT = "--noT" in sys.argv
    maxdisks = int(sys.argv[sys.argv.index("--maxdisks") + 1]) if "--maxdisks" in sys.argv else 10
    fqw = int(sys.argv[sys.argv.index("--fqw") + 1]) if "--fqw" in sys.argv else 3
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
    t0 = time.time()
    pt = verp_point(p)
    F = pt.F
    print(f"== Ver_{p}^+ from classical 6j mod {p}: {pt.m} labels, w = {pt.w}, t = {[F.fmt(x) for x in pt.t]}, "
          f"{sum(1 for c in pt.Vc if pt.Vc[c] and canon(c) == c)} non-zero vertex classes")
    ok = True
    sw2 = 0
    for x in pt.w:
        sw2 = F.add(sw2, F.mul(x, x))
    sup = pt.supported_triads()
    Bv = {tau: pt.bubble(tau) for tau in sup}
    print(f"   sum w^2 = {sw2}; supported triads {len(sup)}; B on support: {sorted(set(Bv.values()))}")
    ok &= sw2 == 0 and all(v == 0 for v in Bv.values())
    res = check_small_templates(pt)
    print(f"   templates U/T1/Lt (equations, violated): {res}   [{time.time() - t0:.0f} s]")
    ok &= all(b == 0 for _, b in res.values())
    if not noT:
        n, bad = check_T_fast(pt)
        print(f"   template T: {n} equations, {bad} violated   [{time.time() - t0:.0f} s]")
        ok &= bad == 0
    if "--second" in sys.argv:
        # independent second checks: King's relations (round25_kingtv_core, a separate derivation of
        # BE, N, L~) and invariance of the state sum along random T/U/T1/Lt move sequences
        # (round25_statesum_core moves) starting from Y7, Bing and the abalone, plus Z(bubbled P)
        from round27_nullsector_verify import check_king, check_moves
        if pt.m <= 3:
            cnt, badk = check_king(pt)
            print(f"   King's relations: {cnt}; violated: {badk or 'none'}   [{time.time() - t0:.0f} s]")
        else:
            badk = None                  # King's symbolic ideal for >= 4 labels exceeds the 3 GB limit
            print("   King's relations: not built for >= 4 labels (memory)")
        tested, badm, bubs = check_moves(pt, nsteps=20, maxdisks=10)
        print(f"   random move sequences: {tested} moved polyhedra, invariance violations {badm}; "
              f"Z(bubbled) = {bubs}   [{time.time() - t0:.0f} s]")
        ok &= not badk and badm == 0
    # comparison with the Round-26 points
    ref = None
    if p in (5, 7):
        from round27_nullsector_core import fib5_point, ver7_point
        ref = fib5_point(w1=3, sgn=1) if p == 5 else ver7_point(w2=5, sgn=1)
        # normalise w0 = 1 (rescaling (V, w) -> (lam V, w / lam) multiplies Z by lam^-chi)
        sq_same = all(F.mul(pt.V(c), pt.V(c)) == F.mul(ref.V(c), ref.V(c)) for c in pt.Vc)
        print(f"   V^2 and w equal to the Round-26 point: {sq_same and list(ref.w) == list(pt.w)} "
              f"(w_ref = {ref.w})")
    rows = []
    for name, d, meta in test_set(fqw_max=fqw, with_enum=True):
        try:
            P = SP(d, name)
        except Exception:
            continue
        if P.nv > maxdisks and not (name.startswith("Y") or name in ("abalone", "Bing")):
            continue
        z = statesum(P, pt)
        b1, tor, b2, t1 = tors_info(P)
        r = {"name": name, "chi": P.chi, "nv": P.nv, "b1": b1, "tor": tor, "b2": b2, "Z": F.fmt(z)}
        if ref is not None:
            zr = statesum(P, ref)
            r["same_as_ref"] = (z == zr)
            ok &= z == zr
        r["zval"] = z
        rows.append(r)
    zab = next(r["zval"] for r in rows if r["name"] == "abalone")
    mism = 0
    nchi = 0
    for r in rows:
        if r["chi"] >= 1:
            nchi += 1
            if r["b2"] == 0:
                t1 = 1
                for x in r["tor"]:
                    t1 *= x
                pred = 0 if t1 % p == 0 else F.mul(zab, F.inv(F(pow(t1, 2, p))))
            else:
                pred = 0
            if r["zval"] != pred:
                mism += 1
            r["bq_ok"] = r["zval"] == pred
    print(f"   state sums on {len(rows)} polyhedra (<= {maxdisks} vertices, plus named), c = Z(abalone) = {zab}; "
          f"BQ law at chi >= 1: {mism} mismatches out of {nchi}   [{time.time() - t0:.0f} s]")
    ok &= mism == 0
    if ref is not None:
        print(f"   state sums equal to the Round-26 point on all: {all(r['same_as_ref'] for r in rows)}")
    acyc = [r for r in rows if r["chi"] == 1 and r["b1"] == 0 and not r["tor"] and r["b2"] == 0]
    vals = sorted({r["Z"] for r in acyc})
    print(f"   acyclic chi = 1 polyhedra: {len(acyc)}, values {vals}")
    for r in rows:
        if r["name"].startswith("Y") or r["name"] in ("abalone", "Bing") or "P120" in r["name"] or \
                r["name"] in ("FQW_5.28.136", "FQW_5.1.1"):
            print(f"   {r['name']}: chi {r['chi']}, nv {r['nv']}, Z = {r['Z']}")
    if out:
        with open(out, "w") as fh:
            json.dump([{k: v for k, v in r.items() if k != "zval"} for r in rows], fh)
    print(f"ALL VER{p} CHECKS PASSED" if ok else f"SOME VER{p} CHECK FAILED")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
