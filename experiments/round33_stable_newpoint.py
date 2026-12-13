#!/usr/bin/env python3
"""Round 33 `stable`: points of a zero-dimensional fixed-t King chart (round33_stable_chart.py output) and their
state sums.

  1. the reduced Groebner basis printed by Singular (after GBSIZE) is read; the fixed t-values are added as
     linear polynomials; all F_{p^2}-points are found by backtracking (round32_stable_chartpoints.solve);
  2. each point becomes a Round 27 Point; King's equations are checked independently by Round 27's
     check_small_templates (U, T1, L~ on all m^6 colourings) and Round 32's random T-template check;
     bubble weights on the support;
  3. state sums by Round 31's variable elimination on two readings (Round 27 SP arcs, Round 30 FacePairing
     vertex cells) of the B^3 references (V2_2_thick, Bing, abalone) and of the requested spines (names looked
     up in results/round31_spines_spines.json, results/round32_stable_spines_R107small.json,
     results/round33_stable_spines_small.json), and optionally (--bt) Round 27's backtracking statesum.

usage: round33_stable_newpoint.py SINGULAR.out --m 5 --p 5 --dims 1,1,4,4,1 --t=-,+,-,+ [--spines C4,R107small]
       [--bt C4] [--maxpts N] [--checkall] [--json OUT]
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, Point, SP, canon, statesum  # noqa: E402
from round27_nullsector_verp import check_small_templates  # noqa: E402
from round31_spines_ve import ve_statesum  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402
from round25_statesum_core import ABALONE, BING  # noqa: E402
from round32_stable_verp import t_spot  # noqa: E402
from round32_stable_chartpoints import parse_poly, solve  # noqa: E402


def read_gb(path):
    lines = open(path).read().splitlines()
    i = next(k for k, ln in enumerate(lines) if ln.startswith("GBSIZE"))
    j = next(k for k, ln in enumerate(lines) if ln.startswith("BUBBLES"))
    vdim = int(next(ln.split()[1] for ln in lines if ln.startswith("VDIM")))
    polys = [ln.strip().rstrip(",") for ln in lines[i + 1:j] if ln.strip()]
    return polys, vdim


def spine_faces(nm):
    for fn in ("round31_spines_spines.json", "round32_stable_spines_R107small.json", "round33_stable_spines_small.json"):
        path = os.path.join(ROOT, "results", fn)
        if os.path.exists(path):
            d = json.load(open(path))
            if nm in d:
                return d[nm]["faces"]
    raise KeyError(nm)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--dims", required=True)
    ap.add_argument("--t", required=True)
    ap.add_argument("--spines", default="C4,R107small")
    ap.add_argument("--bt", default="")
    ap.add_argument("--maxpts", type=int, default=10 ** 9)
    ap.add_argument("--checkall", action="store_true")
    ap.add_argument("--tsample", type=int, default=20000)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    polys_s, vdim = read_gb(a.inp)
    tv = [1 if c == "+" else -1 for c in a.t.split(",")]
    polys_s += ["t%d%s" % (i + 1, "-1" if s == 1 else "+1") for i, s in enumerate(tv)]
    F = GF(a.p, 2)
    polys = [parse_poly(s, a.p) for s in polys_s]
    t0 = time.time()
    sols = solve(F, polys)
    distinct = len(set(tuple(sorted(s.items())) for s in sols))
    print("VDIM %d, F_%d^2-points %d (distinct %d) (%.1fs)" % (vdim, a.p, len(sols), distinct, time.time() - t0),
          flush=True)
    dims = [int(x) % a.p for x in a.dims.split(",")]
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    items = [("V2_2_thick", small[2]["matveev"]), ("Bing", BING), ("abalone", ABALONE)]
    items += [(nm, spine_faces(nm)) for nm in a.spines.split(",") if nm]
    readings = [(nm, SP(d, nm), L.facepairing_from_disks(d)) for nm, d in items]
    bt = set(x for x in a.bt.split(",") if x)
    out = {"vdim": vdim, "npoints": len(sols), "t": a.t, "points": []}
    cnt = {True: 0, False: 0}
    for k, s in enumerate(sols[:a.maxpts]):
        Vvals = {canon(tuple(int(ch) for ch in v[1:])): x for v, x in s.items() if v.startswith("V")}
        t = [F.join(1)] + [s["t%d" % i] for i in range(1, a.m)]
        pt = Point(F, a.m, Vvals, [F.join(d) for d in dims], t, name="pt%d" % k)
        rec = {"V": {v: F.fmt(x) for v, x in sorted(s.items()) if v.startswith("V")}, "t": [F.fmt(x) for x in t]}
        if k == 0 or a.checkall:
            t1 = time.time()
            rec["templates_U_T1_Lt"] = check_small_templates(pt)
            rec["T_spot"] = t_spot(pt, a.tsample)
            rec["B_values"] = sorted(set(F.fmt(pt.bubble(tau)) for tau in pt.supported_triads()))
            print("  point %d: templates U/T1/Lt %s, T spot %s, B on support %s (%.0fs)"
                  % (k, rec["templates_U_T1_Lt"], rec["T_spot"], rec["B_values"], time.time() - t1), flush=True)
        z = {}
        for nm, S, fp in readings:
            z1, _ = ve_statesum(S.arcs, S.tw, len(S.disks), pt)
            z2, _ = ve_statesum(fp.vcells, fp.tw, fp.nc, pt)
            z[nm] = [F.fmt(z1), F.fmt(z2)]
            if nm in bt:
                z[nm].append(F.fmt(statesum(S, pt)))
        rec["Z"] = z
        b3 = z["V2_2_thick"][0]
        rec["all_equal_B3"] = all(all(x == b3 for x in v) for v in z.values())
        cnt[rec["all_equal_B3"]] += 1
        print("  point %3d  %s  all = B^3: %s" % (k, "  ".join("%s %s" % (nm, "/".join(v)) for nm, v in z.items()),
                                               rec["all_equal_B3"]), flush=True)
        out["points"].append(rec)
    out["summary"] = dict(equal_B3=cnt[True], differ=cnt[False])
    print("summary: %d points evaluated; equal to the B^3 value on every polyhedron: %d; differ: %d"
          % (len(out["points"]), cnt[True], cnt[False]), flush=True)
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
