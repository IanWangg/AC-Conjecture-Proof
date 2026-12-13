#!/usr/bin/env python3
"""Round 33 `stable`: collect the verified descent paths into the repository.

Reads, for each candidate, the path file of round33_stable_mm (descend --path) and the JSON written by
round33_stable_pathverify.py, copies the path to certificates/round33_stable_path_<NAME>.txt, and writes
results/round33_stable_spines_small.json ({NAME + 'small': {'faces': Matveev code, 'V', 'tw', 'moves',
'verified', 'certified'}}), in the format of results/round32_stable_spines_R107small.json.

  python3 -B round33_stable_collect.py SCRATCHDIR R137,V20b,U18a,V22,V20c,V20a,F8
"""
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def main():
    scr, names = sys.argv[1], sys.argv[2].split(",")
    out = {}
    for nm in names:
        pv = os.path.join(scr, "pv_%s.json" % nm)
        path = os.path.join(scr, "desc_%s_Vtw.txt" % nm)
        if not (os.path.exists(pv) and os.path.exists(path)):
            print("%s: missing" % nm)
            continue
        rec = json.load(open(pv))
        shutil.copy(path, os.path.join(ROOT, "certificates", "round33_stable_path_%s.txt" % nm))
        out[nm + "small"] = dict(faces=rec["end_faces"], V=rec["endV"], tw=rec["end_inv"]["tw"], moves=rec["moves"],
                                 from_spine="results/round31_spines_spines.json:" + nm,
                                 path="certificates/round33_stable_path_%s.txt" % nm,
                                 steps_confirmed_both_directions=True,
                                 round31_certifier_start=rec.get("cert_start"), round31_certifier_end=rec.get("cert_end"))
        print("%s: %d -> %d vertices, tw %d, %d moves, certified start/end %s/%s"
              % (nm, rec["startV"], rec["endV"], rec["end_inv"]["tw"], rec["moves"], rec.get("cert_start"),
                 rec.get("cert_end")))
    json.dump(out, open(os.path.join(ROOT, "results", "round33_stable_spines_small.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
