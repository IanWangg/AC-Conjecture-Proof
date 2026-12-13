#!/usr/bin/env python3
"""Round 30 `nullsector` (report §1): the sign-twisted Fib5 x VecZ2 component is the grading twist
T_{tau g} of the Deligne product Fib5 x VecZ2, and grading twists preserve every state sum.

  python3 -B round30_nullsector_twist.py <tri_pppm_p5.sing> <tri_pppm_p5_dchart_W70_comps.out> [--nrand N]
         [--maxtet K] [--seed S] [--json out.json]

1. loads the Round 29 twisted component (prime 1 of the (+++-) p = 5 D(W70)-piece, its 19-class
   pure-null triad component), exactly as round29_fourlabel_twist.py does;
2. compares it with T_B(Fib5 x VecZ2), A = {g, tau g}, B = {tau g}, after the label map of Round 29
   (0 -> 0, g -> 1, tau -> 3, tau g -> 2): exact equality of all V, w, t, or up to the triad sign gauge;
3. checks the move equations (Round 25 templates U, T1, L~ and the written-out T) for T_B of the
   product for every B in {g}, {tau g}, {g, tau g}, and for the twisted component itself;
4. checks the twistedness lemma on every Z/2-cycle of every test polyhedron with H_2(P;F_2) != 0
   (Round 27 test set and random face pairings with all six gluing maps);
5. compares state sums (twisted component, product, T_g(product), Fib5 * |H_2(P;F_2)|) with two
   evaluators: round27_nullsector_core.statesum on disk words and FacePairing.statesum read off the
   face pairing; on face pairings also colouring by colouring.
"""
import argparse
import itertools
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round29_fourlabel_points as P29  # noqa: E402
from round27_nullsector_core import GF, SP, Point, canon, node_triads, fib5_point, statesum, test_set  # noqa: E402
from round28_charp_identify import solve_prime, gauge_solvable  # noqa: E402
from round27_nullsector_verp import check_small_templates, check_T_fast  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402


def load_twisted(chart, compsfile, which=1):
    txt = open(chart).read()
    p = int(re.search(r"ring r = (\d+),", txt).group(1))
    classes = P29.parse_classes(txt)
    m = 1 + max(max(k) for k in classes.values())
    out = open(compsfile).read()
    primes = re.findall(r"@@PRIME (\d+) vdim (-?\d+) : (.*)", out)
    F = GF(p, 2)
    i, v, g = [x for x in primes if int(x[0]) == which][0]
    val = solve_prime(g.split(","), F)[0]
    Vv = {classes[k]: val.get("W%d" % k, 0) for k in classes}
    w = [val.get("w%d" % x, F(1)) for x in range(m)]
    pt = Point(F, m, {k: x for k, x in Vv.items() if x}, w, [F(s) for s in (1, 1, 1, -1)], name="r29")
    for T, cl in P29.components(pt):
        if len(cl) == 19:
            return P29.restrict(pt, cl), cl
    raise RuntimeError("no 19-class component")


def compare(F, X, Y, classes_only=None):
    """exact comparison of two points on the same labels; returns (equal, ratios, gauge)."""
    if X.w != Y.w or X.t != Y.t:
        return ("w/t differ", None, None)
    rat = []
    for col in itertools.product(range(X.m), repeat=6):
        if canon(col) != col:
            continue
        x, y = X.V(col), Y.V(col)
        if (x == 0) != (y == 0):
            return ("support differs", None, None)
        if x:
            rat.append((col, F.mul(x, F.inv(y))))
    vals = sorted({F.fmt(r) for _, r in rat})
    if vals == ["1"]:
        return ("equal", vals, True)
    if set(vals) <= {"1", "-1"}:
        gs = gauge_solvable([(node_triads(c), 0 if F.fmt(r) == "1" else 1) for c, r in rat])
        return ("signs", vals, gs)
    return ("other ratios", vals, None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("comps")
    ap.add_argument("--nrand", type=int, default=3000)
    ap.add_argument("--maxtet", type=int, default=5)
    ap.add_argument("--seed", type=int, default=30)
    ap.add_argument("--fqw", type=int, default=0)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    res = {}

    tw, cl = load_twisted(a.chart, a.comps)
    F = tw.F
    print("twisted component: w", [F.fmt(x) for x in tw.w], "t", [F.fmt(x) for x in tw.t], "classes", len(cl))
    # the Deligne product with the Round 29 label map 0->0, g->1, tau->3, tau g->2
    found = None
    for sgn in (1, -1):
        A = fib5_point(w1=3, sgn=sgn)
        prod = L.relabel(P29.product_pt(A, P29.vecz2_pt(A.F, 1, 1)), (0, 1, 3, 2))
        for B in ([2], [1], [1, 2], []):
            Tq = L.grading_twist(prod, [1, 2], B)
            r = compare(F, tw, Tq)
            print("  Fib5(sgn=%+d) x VecZ2, T_B with B = %s : %s ratios %s gauge %s" % (sgn, B, r[0], r[1], r[2]))
            res["cmp_sgn%d_B%s" % (sgn, "".join(map(str, B)))] = r[0] + ("" if r[2] is None else " gauge=%s" % r[2])
            if r[0] == "equal" and found is None:
                found = (sgn, B)
    print("exact match:", found)
    res["exact_match"] = found
    sgn = found[0] if found else 1
    A = fib5_point(w1=3, sgn=sgn)
    prod = L.relabel(P29.product_pt(A, P29.vecz2_pt(A.F, 1, 1)), (0, 1, 3, 2))
    variants = {"product": prod, "twisted_r29": tw}
    for B in ([1], [2], [1, 2]):
        variants["T%s(product)" % "".join(map(str, B))] = L.grading_twist(prod, [1, 2], B)
    # move equations
    for nm, q in variants.items():
        r = check_small_templates(q)
        tT = check_T_fast(q)
        viol = (r["U"][1], r["T1"][1], r["Lt"][1], tT[1])
        print("  move equations %-14s violations U,T1,Lt,T = %s (of %s)" % (nm, viol, (r["U"][0], r["T1"][0], r["Lt"][0], tT[0])), flush=True)
        res["moves_" + nm] = viol
    # Fib5 restricted to {0,3} (labels 0 -> 0, tau -> 3) for the predicted formula
    fibsub = Point(F, 4, {k: tw.V(k) for k in cl if set(k) <= {0, 3}}, tw.w, tw.t, name="fibsub")

    # polyhedra: Round 27 test set (no enumeration of FQW beyond --fqw) and random face pairings
    polys = []
    for nm, d, meta in test_set(fqw_max=a.fqw, with_enum=True):
        try:
            polys.append((nm, SP(d, nm), None))
        except Exception as exc:  # noqa: BLE001
            print("skip", nm, exc)
    rng = random.Random(a.seed)
    nfp = 0
    tries = 0
    while nfp < a.nrand and tries < 50 * a.nrand:
        tries += 1
        n = rng.randint(1, a.maxtet)
        pair = L.random_face_pairing(n, rng)
        if not L.connected(n, pair):
            continue
        fp = L.FacePairing(n, pair)
        if fp.z2_dim() == 0 or fp.nc > 11:
            continue
        try:
            S = SP(fp.disks, "fp%d" % nfp)
        except Exception as exc:  # noqa: BLE001
            print("face pairing not accepted by SP:", exc, pair)
            res.setdefault("sp_reject", 0)
            res["sp_reject"] += 1
            continue
        polys.append(("fp%d" % nfp, S, fp))
        nfp += 1
    print("polyhedra: %d (of which %d random face pairings)" % (len(polys), nfp), flush=True)

    # 4. twistedness lemma
    ncyc = ncell = nviol = 0
    npoly = 0
    tw_mismatch = 0
    for nm, S, fp in polys:
        if fp is not None and [bool(x) for x in fp.tw] != [bool(x) for x in S.tw]:
            tw_mismatch += 1
        basis = L.z2_cycle_basis(S)
        if not basis:
            continue
        npoly += 1
        for z in L.all_cycles(basis, limit=10):
            ncyc += 1
            ncell += bin(z).count("1")
            nviol += L.twistedness_lemma_check(S, z)
    print("twistedness lemma: %d polyhedra with H_2(F_2) != 0, %d cycles, %d cells, %d violations; "
          "twistedness SP vs face pairing mismatches: %d" % (npoly, ncyc, ncell, nviol, tw_mismatch), flush=True)
    res["lemma"] = dict(polys=npoly, cycles=ncyc, cells=ncell, violations=nviol, tw_mismatch=tw_mismatch)

    # 5. state sums
    names = ["twisted_r29", "product", "T1(product)", "T2(product)"]
    diff = {k: 0 for k in names}
    fpdiff = 0
    term_diff = 0
    formula_bad = 0
    n_eval = 0
    n_tw_h2 = 0
    n_tw_h2_nz = 0
    n_terms = 0
    rows = []
    for nm, S, fp in polys:
        if len(S.disks) > 12:
            continue
        z = {k: statesum(S, variants[k]) for k in names}
        h2 = len(L.all_cycles(L.z2_cycle_basis(S), limit=30)) + 1
        zf = statesum(S, fibsub)
        n_eval += 1
        if any(S.tw) and h2 > 1:
            n_tw_h2 += 1
            if z["product"] != 0:
                n_tw_h2_nz += 1
        if F.mul(zf, F(h2)) != z["product"]:
            formula_bad += 1
        for k in names:
            if z[k] != z["product"]:
                diff[k] += 1
        if fp is not None:
            z2 = {k: fp.statesum(variants[k]) for k in ("twisted_r29", "product")}
            if z2["twisted_r29"] != z["twisted_r29"] or z2["product"] != z["product"]:
                fpdiff += 1
            if True:
                s1, t1 = fp.statesum(variants["twisted_r29"], want_terms=True)
                s2, t2 = fp.statesum(variants["product"], want_terms=True)
                d1 = dict(t1)
                d2 = dict(t2)
                n_terms += len(d1)
                if set(d1) != set(d2) or any(d1[c] != d2[c] for c in d1):
                    term_diff += 1
        rows.append((nm, len(S.disks), sum(map(bool, S.tw)), h2, {k: F.fmt(v) for k, v in z.items()}))
    print("state sums on %d polyhedra (%d with twisted cells and H_2(F_2) != 0, %d of them with Z != 0): "
          "differences from the product: %s; evaluator disagreements on face pairings: %d; colouring-wise "
          "differences: %d (of %d admissible colourings compared); Z_product != Z_Fib5 * |H_2(P;F_2)|: %d"
          % (n_eval, n_tw_h2, n_tw_h2_nz, diff, fpdiff, term_diff, n_terms, formula_bad))
    res["sums"] = dict(n=n_eval, n_twisted_and_h2=n_tw_h2, n_twisted_and_h2_nonzero=n_tw_h2_nz, diff=diff,
                       evaluator_disagree=fpdiff, colouringwise_diff=term_diff, colourings=n_terms,
                       formula_bad=formula_bad)
    for r in rows[:12] + [r for r in rows if r[2] and r[3] > 1][:12]:
        print("   ", r)
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
