#!/usr/bin/env python3
"""Round 32 `stable`: higher Verlinde points Ver_p^+ (p = 17, 19, ...) on the certified spines.

  python3 -B round32_stable_verp.py --primes 17,19 --spines C4,R107 [--templates] [--bt C4] [--json out]

For each prime p:
  * the point Ver_p^+ = round27_nullsector_verp.verp_point(p) (classical SU(2) 6j-symbols mod p at
    integer spins 0..(p-3)/2, w_j = 2j+1, t_j = (-1)^j, over F_{p^2});
  * sum w^2 and the bubble weight B on every supported triad (pure-null check);
  * with --templates: Round 25 hand templates U, T1, Lt (m^6 equations each, exact) and a random
    spot check of the T template (2-3 move, m^9 equations in all) on --tsample colourings;
  * state sums by variable elimination (round31_spines_ve.ve_statesum) on two independent readings of
    each polyhedron (round27 SP and round30 FacePairing), for the B^3 references V2_2_thick, Bing,
    abalone and for the requested certified spines (results/round31_spines_spines.json);
  * with --bt NAMES: in addition the two backtracking evaluators (round27 statesum, round30
    FacePairing.statesum) on those spines (slow for many labels).
"""
import argparse
import itertools
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.join(HERE, "..")

from round27_nullsector_core import SP, statesum  # noqa: E402
from round27_nullsector_verp import verp_point, check_small_templates  # noqa: E402
from round31_spines_ve import ve_statesum  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402
from round25_statesum_core import ABALONE, BING  # noqa: E402


def t_spot(pt, nsample, seed=32):
    """random spot check of the written-out T template (as round27 check_T_fast)."""
    F = pt.F
    m = pt.m
    Vc = pt.Vc
    w = pt.w
    rnd = random.Random(seed)
    sup = [c for c, v in Vc.items() if v]
    bad = n = 0
    for _ in range(nsample):
        # bias towards supported colourings: pick j and u from a supported class
        c = rnd.choice(sup)
        j0, j1, j2, u01, u02, u12 = c
        w01, w02, w12 = (rnd.randrange(m) for _ in range(3))
        if rnd.random() < 0.5:
            c2 = rnd.choice([d for d in sup[:2000] if d[:3] == (j0, j1, j2)] or [c])
            w01, w02, w12 = c2[3:]
        n += 1
        lhs = F.mul(Vc[(j0, j1, j2, u01, u02, u12)], Vc[(j0, j1, j2, w01, w02, w12)])
        rhs = 0
        for J in range(m):
            a = Vc[(j0, u01, u02, w01, w02, J)]
            b = Vc[(j1, u12, u01, w12, w01, J)]
            cc = Vc[(j2, u02, u12, w02, w12, J)]
            rhs = F.add(rhs, F.mul(F.mul(w[J], a), F.mul(b, cc)))
        if lhs != rhs:
            bad += 1
    return n, bad


def small_spot(pt, nsample, seed=33):
    """random spot check of the U, T1, Lt templates (round27 check_small_templates on a sample of
    boundary colourings, half of them drawn from supported classes)."""
    from round25_statesum_core import Labels
    from round25_statesum_equations import lhs_vertex, rhs_U, rhs_T1, rhs_Lt
    from round27_nullsector_verify import vals_for_names
    lab = Labels(pt.m)
    vals = vals_for_names(pt, lab.names)
    F = pt.F
    rnd = random.Random(seed)
    sup = [c for c, v in pt.Vc.items() if v]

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
        for k in range(nsample):
            six = rnd.choice(sup) if k % 2 == 0 else tuple(rnd.randrange(pt.m) for _ in range(6))
            n += 1
            if ev(lhs_vertex(lab, *six)) != ev(fn(lab, *six)):
                bad += 1
        res[kind] = (n, bad)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--primes", default="17,19")
    ap.add_argument("--spines", default="C4,R107")
    ap.add_argument("--templates", action="store_true")
    ap.add_argument("--tsample", type=int, default=20000)
    ap.add_argument("--bt", default="")
    ap.add_argument("--spot", type=int, default=0, help="random spot checks of U, T1, Lt and T")
    ap.add_argument("--json", default=None)
    ap.add_argument("--inp", default=os.path.join(ROOT, "results", "round31_spines_spines.json"))
    a = ap.parse_args()
    data = json.load(open(a.inp))
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    refs = [("V2_2_thick", small[2]["matveev"]), ("Bing", BING), ("abalone", ABALONE)]
    items = refs + [(nm, data[nm]["faces"]) for nm in a.spines.split(",") if nm]
    bt = set(x for x in a.bt.split(",") if x)
    out = {}
    for p in [int(x) for x in a.primes.split(",")]:
        t0 = time.time()
        pt = verp_point(p)
        F = pt.F
        rec = {"m": pt.m, "w": [F.fmt(x) for x in pt.w], "t": [F.fmt(x) for x in pt.t]}
        sw2 = 0
        for x in pt.w:
            sw2 = F.add(sw2, F.mul(x, x))
        sup = pt.supported_triads()
        Bv = sorted(set(F.fmt(pt.bubble(tau)) for tau in sup))
        rec.update(sum_w2=F.fmt(sw2), n_supported_triads=len(sup), B_values=Bv,
                   n_classes=sum(1 for c, v in pt.Vc.items() if v), build_secs=round(time.time() - t0, 1))
        print("== Ver%d+: m=%d labels, sum w^2 = %s, %d supported triads, B on support %s (%.1fs)"
              % (p, pt.m, rec["sum_w2"], len(sup), Bv, time.time() - t0), flush=True)
        if a.templates:
            t1 = time.time()
            res = check_small_templates(pt)
            rec["templates_U_T1_Lt"] = res
            print("   templates U/T1/Lt (equations, violated): %s (%.0fs)" % (res, time.time() - t1), flush=True)
            t1 = time.time()
            n, bad = t_spot(pt, a.tsample)
            rec["T_spot"] = (n, bad)
            print("   T template spot check: %d equations, %d violated (%.0fs)" % (n, bad, time.time() - t1),
                  flush=True)
        if a.spot and not a.templates:
            t1 = time.time()
            res = small_spot(pt, a.spot)
            rec["spot_U_T1_Lt"] = res
            n, bad = t_spot(pt, a.spot)
            rec["T_spot"] = (n, bad)
            print("   spot checks U/T1/Lt %s, T (%d, %d) (%.0fs)" % (res, n, bad, time.time() - t1), flush=True)
        rec["Z"] = {}
        for nm, disks in items:
            S = SP(disks, nm)
            fp = L.facepairing_from_disks(disks)
            t1 = time.time()
            z1, ms1 = ve_statesum(S.arcs, S.tw, len(S.disks), pt)
            z2, ms2 = ve_statesum(fp.vcells, fp.tw, fp.nc, pt)
            r = {"V": S.nv, "F": len(S.disks), "tw": sum(map(bool, S.tw)), "VE_SP": F.fmt(z1),
                 "VE_FP": F.fmt(z2), "maxscope": (ms1, ms2), "secs": round(time.time() - t1, 1)}
            if nm in bt:
                t2 = time.time()
                r["BT"] = F.fmt(statesum(S, pt))
                r["FPBT"] = F.fmt(fp.statesum(pt))
                r["bt_secs"] = round(time.time() - t2, 1)
            rec["Z"][nm] = r
            print("   %-10s V=%2d F=%2d tw=%2d  VE(SP)=%s VE(FP)=%s %s  scope=%s  %.1fs" % (
                nm, r["V"], r["F"], r["tw"], r["VE_SP"], r["VE_FP"],
                ("BT=%s FPBT=%s (%.0fs)" % (r["BT"], r["FPBT"], r["bt_secs"])) if "BT" in r else "",
                r["maxscope"], r["secs"]), flush=True)
            out[str(p)] = rec
            if a.json:
                json.dump(out, open(a.json, "w"), indent=1)
        b3 = rec["Z"]["V2_2_thick"]["VE_SP"]
        rec["all_equal_B3"] = all(r["VE_SP"] == b3 and r["VE_FP"] == b3 and r.get("BT", b3) == b3
                                  and r.get("FPBT", b3) == b3 for r in rec["Z"].values())
        print("   all values equal the B^3 value %s: %s" % (b3, rec["all_equal_B3"]), flush=True)
        out[str(p)] = rec
        if a.json:
            json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
