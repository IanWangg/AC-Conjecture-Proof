#!/usr/bin/env python3
"""Round 49 `stable`: a certified special spine of AK(3) = <x, y | x^3 y^-4, xyx Y X Y> with the Round 31 builder
and certifier (as round34_e562_spine.py does for E562; no file of an earlier round is modified).

The trefoil relator xyxYXY is a T(2,3) relator: phi: x -> v^-1 u, y -> u^-1 v^2 is an automorphism of F(u, v)
(inverse u -> xyx, v -> xy) with phi(xyx) = u, phi(yxy) = u^-1 v^3, so phi(xyxYXY) = u v^-3 u ~ u^2 v^-3.
The builder (Fagan-McCammond model, P = 3) realises phi(x^3 y^-4) by strips; the certifier re-reads the cellular
presentation, Tietze-reduces it to two generators and checks conjugacy in <u, v | u^2 = v^3> (Round 31).

Usage: python3 -B round49_stable_spines.py OUT.json [NAME ...]   (default NAME: AK3; AK2 = positive control)
then   python3 -B round33_stable_export.py spines OUT.txt --inp OUT.json
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round31_spines_run as RR  # noqa: E402

U, V = RR.U, RR.V
RR.CANDS["AK3"] = ("xyxYXY", "xxxYYYY", 3, {1: [-V, U], 2: [-U, V, V]},
                   "AK(3) = <x,y | x^3 = y^4, xyx = yxy>; trefoil T(2,3) + x^3 y^-4")
# positive control from the same family: AK(2) = <x, y | x^2 = y^3, xyx = yxy> is AC-trivial (Myasnikov), so its
# spine lies in the 3-deformation class of B^3 (Bing's house)
RR.CANDS["AK2"] = ("xyxYXY", "xxYYY", 3, {1: [-V, U], 2: [-U, V, V]},
                   "AK(2) = <x,y | x^2 = y^3, xyx = yxy> (AC-trivial control); trefoil T(2,3) + x^2 y^-3")


def main():
    out = sys.argv[1]
    names = sys.argv[2:] or ["AK3"]
    data = json.load(open(out)) if os.path.exists(out) else {}
    for nm in names:
        rec = RR.build_one(nm)
        data[nm] = rec
        print("%-6s P=%d strips=%s fan=%d V=%d F=%d chi=%d H=%s tw=%d verified=%s (attempts %s) rels2=%s auto=%s %.1fs"
              % (nm, rec["P"], "".join(map(str, rec["strips"])), rec["fan_vertex"], rec["V"], rec["F"],
                 rec["chi"], rec["homology"], rec["twisted"], rec["verify"]["ok"],
                 rec["verify"].get("attempts"), rec["verify"].get("rels2"), rec["verify"].get("auto"), rec["secs"]),
              flush=True)
        json.dump(data, open(out, "w"), indent=0)


if __name__ == "__main__":
    main()
