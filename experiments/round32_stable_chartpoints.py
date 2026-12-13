"""Round 32 (stable): the points of a zero-dimensional King chart and their state sums.

Input: the Singular output of experiments/round32_stable_ngchart.py for a chart over F_p (NGENS/NVARS,
DIM 0, VDIM, GBSIZE, TVALS, reduced Groebner basis, BUBBLES), as printed by round32_stable_charts.sh.
  1. all F_{p^2}-points of the reduced Groebner basis are found by backtracking (each step solves the
     basis elements that have one unassigned variable left, by trying all p^2 field elements); the number
     of points is compared with VDIM (equal and all points distinct => the chart is reduced and every
     point is defined over F_{p^2});
  2. each point becomes a Round 27 Point (V on canonical K4 colourings, w = dims, t = (1, t_1, ...));
     independent check of King's equations with Round 27's check_small_templates (U, T1, L~ templates on
     all m^6 colourings) and Round 32's random T-template check, for the first point (or all: --checkall);
  3. state sums by Round 31's variable elimination on two readings (Round 27 SP arcs, Round 30
     FacePairing vertex cells) of the B^3 references (V2_2_thick, Bing, abalone) and the certified spines
     of results/round31_spines_spines.json.

usage: round32_stable_chartpoints.py OUT.txt --m M --p P --dims d0,d1,... [--spines C4,R107] [--maxpts N]
"""
import argparse
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, Point, SP, canon  # noqa: E402
from round27_nullsector_verp import check_small_templates  # noqa: E402
from round31_spines_ve import ve_statesum  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402
from round25_statesum_core import ABALONE, BING  # noqa: E402
from round32_stable_verp import t_spot  # noqa: E402


def read_gb(path, section=None):
    lines = open(path).read().splitlines()
    if section:
        i0 = next(i for i, ln in enumerate(lines) if ln.startswith("=== " + section + ":"))
        lines = lines[i0 + 1:]
        j = next((i for i, ln in enumerate(lines) if ln.startswith("=== ")), len(lines))
        lines = lines[:j]
    if any(ln.strip() == "UNIT_IDEAL" for ln in lines):
        return None, None
    vdim = int(next(ln.split()[1] for ln in lines if ln.startswith("VDIM")))
    i = lines.index("TVALS")
    j = lines.index("BUBBLES")
    polys, started = [], False
    for ln in lines[i + 1:j]:
        s = ln.strip().rstrip(",")
        if not started and re.fullmatch(r"-?\d+", s):
            continue
        started = True
        polys.append(s)
    return polys, vdim


def parse_poly(s, p):
    out = []
    for t in re.findall(r"[+-]?[^+-]+", s.replace(" ", "")):
        sign = -1 if t.startswith("-") else 1
        t = t.lstrip("+-")
        c, mono = 1, []
        for f in t.split("*"):
            if re.fullmatch(r"\d+", f):
                c *= int(f)
            elif "^" in f:
                v, e = f.split("^")
                mono += [v] * int(e)
            else:
                mono.append(f)
        out.append(((sign * c) % p, tuple(mono)))
    return out


def ev(F, poly, asg):
    tot = 0
    for c, mono in poly:
        x = F.join(c)
        for v in mono:
            x = F.mul(x, asg[v])
        tot = F.add(tot, x)
    return tot


def solve(F, polys):
    allv = sorted(set(v for P in polys for _, mono in P for v in mono))
    pv = [set(v for _, mono in P for v in mono) for P in polys]
    sols = []

    def rec(asg):
        un = [v for v in allv if v not in asg]
        if not un:
            if all(ev(F, P, asg) == 0 for P in polys):
                sols.append(dict(asg))
            return
        # a variable that is the only unassigned one in some basis element
        best = None
        for k, P in enumerate(polys):
            rest = [v for v in pv[k] if v not in asg]
            if len(rest) == 1:
                best = rest[0]
                break
        if best is None:
            best = un[0]
        rel = [polys[k] for k in range(len(polys)) if pv[k] - set(asg) == {best}]
        for x in range(F.q):
            asg[best] = x
            if all(ev(F, P, asg) == 0 for P in rel):
                rec(asg)
            del asg[best]

    rec({})
    return sols


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--section", default=None, help="chart name inside a round32_stable_charts.sh log")
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--dims", required=True)
    ap.add_argument("--spines", default="C4,R107")
    ap.add_argument("--maxpts", type=int, default=10 ** 9, help="evaluate at most this many points")
    ap.add_argument("--checkall", action="store_true")
    ap.add_argument("--tsample", type=int, default=20000)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    polys_s, vdim = read_gb(a.inp, a.section)
    if polys_s is None:
        print("unit ideal: no points")
        return
    F = GF(a.p, 2)
    polys = [parse_poly(s, a.p) for s in polys_s]
    t0 = time.time()
    sols = solve(F, polys)
    distinct = len(set(tuple(sorted(s.items())) for s in sols))
    print("chart %s: VDIM %d, F_%d^2-points found %d (distinct %d) (%.1fs)"
          % (a.section or a.inp, vdim, a.p, len(sols), distinct, time.time() - t0), flush=True)
    dims = [int(x) % a.p for x in a.dims.split(",")]
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    data = json.load(open(os.path.join(ROOT, "results", "round31_spines_spines.json")))
    items = [("V2_2_thick", small[2]["matveev"]), ("Bing", BING), ("abalone", ABALONE)]
    items += [(nm, data[nm]["faces"]) for nm in a.spines.split(",") if nm]
    readings = []
    for nm, disks in items:
        S = SP(disks, nm)
        fp = L.facepairing_from_disks(disks)
        readings.append((nm, S, fp))
    out = {"vdim": vdim, "npoints": len(sols), "points": []}
    values = {}
    for k, s in enumerate(sols[:a.maxpts]):
        Vvals = {}
        for v, x in s.items():
            if v.startswith("V"):
                Vvals[canon(tuple(int(ch) for ch in v[1:]))] = x
        t = [1] + [s.get("t%d" % i, 1) for i in range(1, a.m)]
        t[0] = F.join(1)
        pt = Point(F, a.m, Vvals, [F.join(d) for d in dims], t, name="pt%d" % k)
        rec = {"t": [F.fmt(x) for x in t]}
        if k == 0 or a.checkall:
            t1 = time.time()
            rec["templates_U_T1_Lt"] = check_small_templates(pt)
            rec["T_spot"] = t_spot(pt, a.tsample)
            sup = pt.supported_triads()
            rec["B_values"] = sorted(set(F.fmt(pt.bubble(tau)) for tau in sup))
            print("  point %d: t=%s templates U/T1/Lt %s, T spot %s, B on support %s (%.0fs)"
                  % (k, rec["t"], rec["templates_U_T1_Lt"], rec["T_spot"], rec["B_values"], time.time() - t1),
                  flush=True)
        z = {}
        for nm, S, fp in readings:
            z1, _ = ve_statesum(S.arcs, S.tw, len(S.disks), pt)
            z2, _ = ve_statesum(fp.vcells, fp.tw, fp.nc, pt)
            z[nm] = (F.fmt(z1), F.fmt(z2))
        rec["Z"] = z
        b3 = z["V2_2_thick"][0]
        rec["all_equal_B3"] = all(x == b3 and y == b3 for x, y in z.values())
        values.setdefault(rec["all_equal_B3"], 0)
        values[rec["all_equal_B3"]] += 1
        print("  point %3d t=%s  %s  all = B^3 value: %s" % (
            k, ",".join(rec["t"]), "  ".join("%s %s/%s" % (nm, x, y) for nm, (x, y) in z.items()),
            rec["all_equal_B3"]), flush=True)
        out["points"].append(rec)
        if a.json:
            json.dump(out, open(a.json, "w"), indent=1)
    print("summary: %d points evaluated; all state sums equal the B^3 value for %d, differ for %d"
          % (len(out["points"]), values.get(True, 0), values.get(False, 0)), flush=True)
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
