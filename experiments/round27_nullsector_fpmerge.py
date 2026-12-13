#!/usr/bin/env python3
"""Round 27 `nullsector`: merge the per-run chart summaries written by round27_nullsector_fpcharts.py
(DIR/summary_<colourset>_p<p>.json) into one JSON file and print markdown tables.

Classification of the 41 differences TV(X) - TV(B^3) (B^3 = V2_2_thick):
  controls  = names starting with TV_C (torsion controls C<V>_H1_<tors>_tw<k>) or TV_L (lens spaces);
  others    = the 25 acyclic / contractible test polyhedra (Y3, Y5, Y7, Y9, P120, King's acyclic ones, ...).
A chart is "clean" if no difference outside the controls is non-zero modulo its Groebner basis.

usage: python3 -B experiments/round27_nullsector_fpmerge.py DIR OUT.json
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys


def ctrl_class(names):
    """'2' if some separated control has even torsion (H^1(.;Z/2) != 0; L(8,3) included); an odd prime q
    if some separated control has ODD torsion divisible by q (L(7,2): q = 7)."""
    tors = set()
    for n in names:
        m = re.match(r"TV_C\d+_H1_([0-9x]+)_tw\d+", n)
        if m:
            order = 1
            for t in m.group(1).split("x"):
                order *= int(t)
            if order % 2 == 0:
                tors.add(2)
            else:
                for q in (3, 5, 7, 11, 13):
                    if order % q == 0:
                        tors.add(q)
        elif n == "TV_L83_King":
            tors.add(2)
        elif n == "TV_L72_King":
            tors.add(7)
    return "ctrl" + ",".join(str(q) for q in sorted(tors)) if tors else "nothing"


def main(d, out):
    rows = []
    for fn in sorted(glob.glob(os.path.join(d, "summary_*.json"))):
        data = json.load(open(fn))
        rows.extend(data if isinstance(data, list) else list(data.values()))
    for r in rows:
        nz = r.get("nonzero_diffs")
        if nz is not None:
            r["noncontrol_nonzero"] = [x for x in nz if not (x.startswith("TV_C") or x.startswith("TV_L"))]
            r["controls_separated"] = ctrl_class(nz)
    json.dump({"description": "Round 27 nullsector: King's move ideal over F_p, dehomogenised charts "
                              "(Lemma H / H_2), reduced Groebner bases (Singular slimgb, <= 2.9 GB), and the "
                              "reduction of TV(X) - TV(V2_2_thick) for the 41 test polyhedra. "
                              "status NO_GB = Singular out of memory or timeout.",
               "charts": rows}, open(out, "w"), indent=1)
    # tables
    by = {}
    for r in rows:
        by[(r["tag"].split("_")[0] + ("_free" if "free" in r["tag"] else ""), r["p"], r["signs"], r["wvals"])] = r
    clean_all = all(not r.get("noncontrol_nonzero") for r in rows if r.get("status") == "OK")
    print(f"{len(rows)} chart runs; OK: {sum(r.get('status') == 'OK' for r in rows)}; "
          f"every completed chart clean (no acyclic polyhedron separated): {clean_all}")

    def cell(r):
        if r is None:
            return "–"
        if r.get("status") != "OK":
            return "OOM"
        c = "✓" if not r["noncontrol_nonzero"] else "SEPARATES " + ",".join(r["noncontrol_nonzero"])
        sep = r["controls_separated"]
        return f"{r['gb_size']} {c} ({sep})"
    signs3 = ["---", "+++", "-++", "++-", "+--", "-+-"]
    print("\n| p | " + " | ".join(f"({s.replace('-', '−')})" for s in signs3) + " |")
    print("|---|" + "---|" * len(signs3))
    for p in (3, 5, 7, 11, 13):
        print(f"| {p} | " + " | ".join(cell(by.get(("triv3", p, s, "1,x,x"))) for s in signs3) + " |")
    print()
    signs2 = ["--", "++", "+-", "-+"]
    print("| p | " + " | ".join(f"triv2 ({s.replace('-', '−')})" for s in signs2) + " | inv2 (−) | inv2 (+) |")
    print("|---|" + "---|" * 6)
    for p in (3, 5, 7, 11, 13):
        c2 = [cell(by.get(("triv2", p, s, "1,x"))) for s in signs2]
        ci = [cell(by.get(("inv2", p, s, "1"))) for s in ("-", "+")]
        print(f"| {p} | " + " | ".join(c2 + ci) + " |")
    for key, r in sorted(by.items()):
        if key[0].endswith("_free") or key[0] == "inv3":
            print(f"| {key[0]} p={key[1]} {key[2]} {key[3]} | {cell(r)} |")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
