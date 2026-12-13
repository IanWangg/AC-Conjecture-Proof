#!/usr/bin/env python3
"""Round 31 `spines`: the Bobtcheva-Quinn law on the family "resolved M(2,P) + one disc".

  python3 -B round31_spines_family.py --P 5 --mmax 7 [--P2 7 --mmax2 5] [--json out.json]

For every FM strip sequence j in {0..P-1}^m (m odd <= mmax) whose arcs are disjoint and have no
U-turn, the special polyhedron N_P u_gamma D is built (fan vertex 0, flips at fixed times; a
different resolution of the P-fold line gives a 3-deformation equivalent polyhedron), duplicates
(same disk words up to rotation/inversion) removed, and Fib5 and Ver7+ are evaluated with both
evaluators.  The BQ law (Round 27 §2.1) predicts, for chi = 1:
    Z = c * t1^{-2} in F_p  if b2 = 0 and p does not divide t1,   Z = 0 otherwise,
with c = Z(B^3) and t1 = |Tors H_1|.  Every polyhedron is checked against it.
"""
import argparse
import itertools
import json
import os
import sys
import time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round31_spines_build as B  # noqa: E402
from round27_nullsector_core import SP, statesum, fib5_point, ver7_point  # noqa: E402
import round30_nullsector_lib as L  # noqa: E402


def canon_key(faces):
    return tuple(sorted(L.canon_cyclic(list(f)) for f in faces))


def bq_prediction(pt, p, c, hom):
    b1, tors, b2 = hom
    t1 = 1
    for t in tors:
        t1 *= t
    if b2 > 0 or t1 % p == 0:
        return pt.F(0)
    inv = pt.F.inv(pt.F(t1 % p))
    return pt.F.mul(c, pt.F.mul(inv, inv))


def run(P, mmax, pts, cvals, out, seen):
    nb = 0
    for m in range(3, mmax + 1, 2):
        for seq in itertools.product(range(P), repeat=m):
            arcs = B.strip_arcs(P, list(seq))
            if not B.arcs_disjoint(arcs, P)[0]:
                continue
            try:
                faces, info = B.build_spine(P, arcs, fan_vertex=0)
            except ValueError:
                continue
            key = canon_key(faces)
            if key in seen:
                continue
            seen.add(key)
            S = SP(faces, "f")
            hom = S.homology()
            if S.chi != 1:
                continue
            fp = L.facepairing_from_disks(faces)
            rec = dict(P=P, seq="".join(map(str, seq)), V=S.nv, F=len(S.disks), homology=str(hom),
                       twisted=sum(map(bool, S.tw)), Z={}, agree=True, bq=True)
            for nm, (pt, p) in pts.items():
                z1 = statesum(S, pt)
                z2 = fp.statesum(pt)
                rec["Z"][nm] = pt.F.fmt(z1)
                if z1 != z2:
                    rec["agree"] = False
                if z1 != bq_prediction(pt, p, cvals[nm], hom):
                    rec["bq"] = False
            if not rec["bq"] or not rec["agree"]:
                nb += 1
                print("  VIOLATION/DISAGREEMENT", rec, flush=True)
            out.append(rec)
    return nb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--P", type=int, default=5)
    ap.add_argument("--mmax", type=int, default=7)
    ap.add_argument("--P2", type=int, default=0)
    ap.add_argument("--mmax2", type=int, default=5)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    fib = fib5_point(w1=1, sgn=1)
    v7 = ver7_point()
    pts = {"Fib5": (fib, 5), "Ver7": (v7, 7)}
    from round25_statesum_core import ABALONE
    Sab = SP(ABALONE, "abalone")
    cvals = {nm: statesum(Sab, pt) for nm, (pt, p) in pts.items()}
    out = []
    seen = set()
    t0 = time.time()
    nb = run(a.P, a.mmax, pts, cvals, out, seen)
    if a.P2:
        nb += run(a.P2, a.mmax2, pts, cvals, out, seen)
    from collections import Counter
    homs = Counter(r["homology"] for r in out)
    nac = sum(1 for r in out if r["homology"] == "(0, [], 0)")
    print("polyhedra: %d distinct (P=%d m<=%d%s), acyclic %d, BQ-law violations or evaluator disagreements: %d, %.0fs"
          % (len(out), a.P, a.mmax, (", P=%d m<=%d" % (a.P2, a.mmax2)) if a.P2 else "", nac, nb, time.time() - t0))
    print("homology types:", dict(homs.most_common(25)))
    print("max V:", max(r["V"] for r in out), " twisted>0:", sum(1 for r in out if r["twisted"]))
    if a.json:
        json.dump(dict(summary=dict(n=len(out), acyclic=nac, violations=nb, homology=dict(homs)), records=out),
                  open(a.json, "w"))


if __name__ == "__main__":
    main()
