"""Round 32 (stable): certify a new spine of a candidate with Round 31's verifier (independent of the moves).

Round 31's verify_spine (round31_spines_build) reads the cellular presentation of a special polyhedron off
its disk words (Round 27 SP), Tietze-reduces it to two generators by Q**-eliminations, finds by Whitehead
reduction an automorphism taking one relator to u^2 v^-P, and tests the other relator for conjugacy to
phi(r2)^{+-1} in <u, v | u^2 = v^P> (Round 31 Proposition 1.3: then the polyhedron is 3-deformation
equivalent to the presentation complex of the candidate).  This script applies it to the start and to every
stage end of a round32_stable_descent.py certificate.  Round 31's results file is only read.

usage: round32_stable_reverify.py results/round32_stable_descent_R107.json
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import round31_spines_build as B  # noqa: E402
from round27_nullsector_core import SP  # noqa: E402


def main(path):
    rec = json.load(open(path))
    r31 = json.load(open(os.path.join(ROOT, "results", "round31_spines_spines.json")))[rec["spine"]]
    P = r31["P"]
    r2uv = B.parse(r31["phi_r2_uv"], "uv")
    todo = [("start", rec["start_faces"])] + [("stage %d end (V=%d)" % (k, st["toV"]), st["faces_to"])
                                              for k, st in enumerate(rec["stages"])]
    allok = True
    for nm, faces in todo:
        S = SP(faces)
        res = B.verify_spine(faces, P, r2uv, SP, tries=3000)
        allok &= bool(res["ok"])
        print("%-22s V=%d F=%d chi=%d H=%s: verified=%s attempts=%s rels2=%s auto=%s"
              % (nm, S.nv, len(S.disks), S.chi, S.homology(), res["ok"], res.get("attempts"), res.get("rels2"),
                 res.get("auto")), flush=True)
    print("all certified 3-deformation equivalent to the %s presentation complex: %s" % (rec["spine"], allok))


if __name__ == "__main__":
    main(sys.argv[1])
