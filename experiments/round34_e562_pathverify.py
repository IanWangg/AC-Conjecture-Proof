#!/usr/bin/env python3
"""Round 34, track e562: run Round 33's independent path verifier (round33_stable_pathverify.py) on a descent path
of the E562 spine.  The only change: the certifier reads the candidate (P, phi(r2)) from the spine JSON written by
experiments/round34_e562_spine.py instead of results/round31_spines_spines.json (which has no E562 row).
No file of an earlier round is modified.

  python3 -B round34_e562_pathverify.py SPINE.json PATHFILE --cand E562 [--json OUT]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round33_stable_pathverify as PV  # noqa: E402
from round27_nullsector_core import SP  # noqa: E402

SPINE_JSON = sys.argv.pop(1)


def certify(faces, cand):
    import round31_spines_build as B
    r = json.load(open(SPINE_JSON))[cand]
    r2uv = B.parse(r["phi_r2_uv"], "uv")
    return B.verify_spine(faces, r["P"], r2uv, SP, tries=3000)


PV.certify = certify

if __name__ == "__main__":
    PV.main()
