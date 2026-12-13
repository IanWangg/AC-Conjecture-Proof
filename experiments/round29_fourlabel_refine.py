#!/usr/bin/env python3
"""Round 29 `fourlabel`: label refinement (pull-back along a surjection of label sets).

Lemma R (report §4.4).  Let (V, w, t) be a solution on labels L and pi: L' -> L a surjection.  Put
V'(K) = V(pi K), t' = t o pi, and choose w' with  sum_{x' in pi^-1(x)} w'(x') = w(x)  for every x.
Then (V', w', t') is a solution on L' and Z'(P) = Z(P) for every special polyhedron P.
(Every move equation and every state sum is a sum over labels of internal 2-cells of products of
local factors that depend on the labels only through pi, apart from the face weight w'(x') and
the twist factor t'(x') = t(pi x'); summing over a fibre replaces w' by w.)

This script checks Lemma R on examples: the Round 25 templates U, T1, L~ (m^6) and T (m^9) at the
refined point, and equality of the state sums with the original point on the named test polyhedra.

  python3 -B round29_fourlabel_refine.py
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import Point, SP, canon, statesum, ver7_point, fib5_point, test_set  # noqa: E402
from round27_nullsector_verp import check_small_templates, check_T_fast  # noqa: E402

KEEP = ("abalone", "Bing", "Y7_statesum", "Y3_kingtv", "Y5_kingtv", "Y7_kingtv", "V2_2_thick",
        "C1_H1_3_tw2", "C1_H1_5_tw0", "C2_H1_2_tw0", "L72_King", "L83_King")


def refine(pt, pi, wnew):
    """pi: list, new label i -> old label pi[i]; wnew: new weights (field elements)."""
    F = pt.F
    m2 = len(pi)
    for x in range(pt.m):
        s = 0
        for i in range(m2):
            if pi[i] == x:
                s = F.add(s, wnew[i])
        assert s == pt.w[x], "fibre weights must sum to the old weight"
    Vv = {}
    for col in itertools.product(range(m2), repeat=6):
        if canon(col) == col:
            v = pt.V(tuple(pi[c] for c in col))
            if v:
                Vv[col] = v
    return Point(F, m2, Vv, wnew, [pt.t[pi[i]] for i in range(m2)], name=pt.name + "_ref" + "".join(map(str, pi)))


def main():
    sps = [(nm, SP(d, nm)) for nm, d, meta in test_set(fqw_max=0, with_enum=False) if nm in KEEP]
    cases = []
    f = fib5_point(w1=3)                     # w = (1, 3), t = (+, -)
    F = f.F
    cases.append((f, [0, 0, 1], [F(4), F(2), f.w[1]]))           # split the unit: 4 + 2 = 1
    cases.append((f, [0, 1, 1], [f.w[0], F(1), F(2)]))           # split tau: 1 + 2 = 3
    cases.append((f, [0, 0, 1, 1], [F(2), F(4), F(1), F(2)]))    # split both
    v = ver7_point(w2=5)                     # w = (1, 3, 5), t = (+, -, +)
    G = v.F
    cases.append((v, [0, 0, 1, 2], [G(3), G(5), v.w[1], v.w[2]]))   # split the unit: 3 + 5 = 1
    cases.append((v, [0, 1, 1, 2], [v.w[0], G(1), G(2), v.w[2]]))   # split spin 1: 1 + 2 = 3
    cases.append((v, [0, 1, 2, 2], [v.w[0], v.w[1], G(6), G(6)]))   # split spin 2: 6 + 6 = 5
    allok = True
    for pt, pi, wn in cases:
        q = refine(pt, pi, wn)
        r = check_small_templates(q)
        nT, bT = check_T_fast(q)
        zs = [(nm, statesum(P, pt), statesum(P, q)) for nm, P in sps]
        same = all(a == b for _, a, b in zs)
        ok = r["U"][1] == r["T1"][1] == r["Lt"][1] == bT == 0 and same
        allok &= ok
        print("%-14s pi=%s w'=%s : U %d/%d T1 %d/%d Lt %d/%d T %d/%d ; state sums equal on %d polyhedra: %s" % (
            pt.name, pi, [pt.F.fmt(x) for x in wn], r["U"][1], r["U"][0], r["T1"][1], r["T1"][0],
            r["Lt"][1], r["Lt"][0], bT, nT, len(zs), same))
    print("ALL REFINEMENT CHECKS PASSED" if allok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
