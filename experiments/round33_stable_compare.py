#!/usr/bin/env python3
"""Round 33 `stable`: the new (Fib x Fib)^{Z/2} King solution at p = 5 against Fib5 on Round 27's test set.

Heuristic being tested: (Fib x Fib)^{Z/2} is Morita equivalent to the Z/2-graded category (Fib x Fib) x| Z/2,
whose state sum on a complex X is a sum over H^1(X; Z/2); on complexes with H^1(X; Z/2) = 0 only the trivial
sector survives.  If King's solution behaves the same way, Z_new(X) = c^chi(X) * Z_Fib5(X)^2 whenever
H^1(X; Z/2) = 0 (Z_{A x B} = Z_A * Z_B for products, so Z_Fib5^2 is the Fib5 x Fib5 state sum), with c fixed
by B^3: Z_new(B^3) = 1, Z_Fib5(B^3) = 2, so c = 1/4 = 4 in F_5.

For every polyhedron of round27_nullsector_core.test_set (Round 25 small and torsion polyhedra, King's lens
space spines, FQW surfaces of complexity <= 4, optionally the enumerated ones) this prints chi, H_1,
dim H^1(X; Z/2), Z_Fib5 and Z_new, each by Round 31's variable elimination on two readings (Round 27 SP arcs,
Round 30 FacePairing vertex cells), and the ratio Z_new / (c^chi Z_Fib5^2).

  python3 -B round33_stable_compare.py results/round33_stable_chart_r5p5_t10.txt [--point 0] [--enum]
         [--json OUT] [--timelimit S]
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, Point, SP, canon, fib5_point, test_set  # noqa: E402
from round31_spines_ve import ve_statesum  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402
from round32_stable_chartpoints import parse_poly, solve  # noqa: E402
from round33_stable_newpoint import read_gb  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gb")
    ap.add_argument("--point", type=int, default=0)
    ap.add_argument("--enum", action="store_true")
    ap.add_argument("--json", default=None)
    ap.add_argument("--timelimit", type=float, default=1200)
    a = ap.parse_args()
    t0 = time.time()
    p, m, dims, tsg = 5, 5, [1, 1, 4, 4, 1], [-1, 1, -1, 1]
    polys_s, vdim = read_gb(a.gb)
    polys_s += ["t%d%s" % (i + 1, "-1" if s == 1 else "+1") for i, s in enumerate(tsg)]
    F = GF(p, 2)
    sols = solve(F, [parse_poly(s, p) for s in polys_s])
    s = sols[a.point]
    Vvals = {canon(tuple(int(ch) for ch in v[1:])): x for v, x in s.items() if v.startswith("V")}
    t = [F.join(1)] + [s["t%d" % i] for i in range(1, m)]
    new = Point(F, m, Vvals, [F.join(d) for d in dims], t, name="new%d" % a.point)
    fib = fib5_point()
    assert fib.F.nr == F.nr and fib.F.q == F.q          # same encoding of F_25
    c = F.inv(F(4))                                       # c = 1/Z_Fib5(B^3)^2 * Z_new(B^3) = 1/4
    print("vdim %d, %d points; point %d; c = %s" % (vdim, len(sols), a.point, F.fmt(c)), flush=True)
    rows = []
    stats = {}
    for nm, d, meta in test_set(fqw_max=4, with_enum=a.enum):
        if time.time() - t0 > a.timelimit:
            print("time limit reached", flush=True)
            break
        try:
            S = SP(d, nm)
            fp = L.facepairing_from_disks(d)
        except Exception as exc:                          # noqa: BLE001
            print("%-22s skipped (%s)" % (nm, exc), flush=True)
            continue
        b1, tors, b2 = S.homology()
        h1z2 = b1 + sum(1 for x in tors if x % 2 == 0)
        chi = S.chi
        zf = [ve_statesum(S.arcs, S.tw, len(S.disks), fib)[0], ve_statesum(fp.vcells, fp.tw, fp.nc, fib)[0]]
        zn = [ve_statesum(S.arcs, S.tw, len(S.disks), new)[0], ve_statesum(fp.vcells, fp.tw, fp.nc, new)[0]]
        agree = zf[0] == zf[1] and zn[0] == zn[1]
        pred = F.mul(F.pow(c, chi % 24), F.mul(zf[0], zf[0]))
        rel = "pred" if zn[0] == pred else ("--" if pred == 0 and zn[0] == 0 else "DIFF")
        if pred == 0 and zn[0] == 0:
            rel = "0=0"
        key = ("H1(Z/2)=0" if h1z2 == 0 else "H1(Z/2)!=0", rel)
        stats[key] = stats.get(key, 0) + 1
        row = dict(name=nm, V=S.nv, tw=sum(S.tw), chi=chi, b1=b1, tors=tors, b2=b2, h1z2=h1z2,
                   Zfib=[F.fmt(x) for x in zf], Znew=[F.fmt(x) for x in zn], pred=F.fmt(pred), rel=rel,
                   readings_agree=agree)
        rows.append(row)
        print("%-22s V=%2d tw=%2d chi=%2d H1=%s%s h1(Z/2)=%d  Fib5 %s  new %s  c^chi*Fib5^2 %s  %s%s"
              % (nm, S.nv, sum(S.tw), chi, "Z^%d" % b1, "".join("+Z/%d" % x for x in tors), h1z2,
                 "/".join(F.fmt(x) for x in zf), "/".join(F.fmt(x) for x in zn), F.fmt(pred), rel,
                 "" if agree else "  READINGS DISAGREE"), flush=True)
    print("summary (H^1(X;Z/2) class, relation): %s" % {"%s %s" % k: v for k, v in sorted(stats.items())})
    print("total %.0fs" % (time.time() - t0))
    if a.json:
        json.dump(dict(point=a.point, c=F.fmt(c), rows=rows,
                       stats={"%s %s" % k: v for k, v in stats.items()}), open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
