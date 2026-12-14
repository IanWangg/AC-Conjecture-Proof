#!/usr/bin/env python3
"""Round 34, track e562: certified special spine of E562 (and of other members of the family
E(n) = (x^n y x^(1-n) y, W), W = xyXYYYXYYYXyxyyy) with the Round 31 construction and certifier.

E562 in the Round 33 form (x^4 y^-1 x^-3 y^-1, xyx^-1y^3x^-1yxy^-3xy^-3) has the same first relator as V20a, so
the automorphism phi: x -> v, y -> u v^-3 of Round 31 (V20a row of CANDS) takes it to (u^2 v^-7)^{+-1}.
This script registers the extra rows in round31_spines_run.CANDS (no file of an earlier round is modified) and
runs the Round 31 builder (strip search, resolution, polyhedron) and its independent verification
(cellular presentation, Tietze, Whitehead, amalgam conjugacy).  Output: JSON in the format of
results/round31_spines_spines.json, readable by `round31_spines_run.py eval --inp FILE` and by
`round33_stable_export.py spines OUT --inp FILE`.

Usage: python3 round34_e562_spine.py OUT.json [NAME ...]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round31_spines_run as RR  # noqa: E402

U, V = RR.U, RR.V
RR.CANDS["E562"] = ("xxxxYXXXY", "xyXyyyXyxYYYxYYY", 7, {1: [V], 2: [U, -V, -V, -V]},
                    "E562 (Round 32/33 form); T(2,7)+T(2,5); same first relator as V20a")


def main():
    out = sys.argv[1]
    names = sys.argv[2:] or ["E562"]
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
