#!/usr/bin/env python3
"""Round 26 (routes): intersect closed Aut-quotient AC components of the chirality
candidates with the public AC-19 list of AC-trivial presentations
(Fagan et al., arXiv:2606.21611, github.com/Math-AI-Caltech/ACSolverX, data/AC19.txt).

If a stored orbit of a candidate U's component equals the Aut(F2)-orbit of an AC-19
presentation P', then alpha(P') ~AC U for some automorphism alpha; AC-triviality is
Aut-invariant, so U would be AC-trivial.  No hit is NOT evidence of non-triviality.

Uses the Round 25 engine experiments/round25_c4_orbit.cpp (compiled as r25orb):
  run:    r25orb --source w1,w2 --cap C --store S --ref none --save CKPT
  lookup: r25orb --load CKPT --lookup LIST
Usage: python3 -B round26_routes_ac19_lookup.py ENGINE AC19.txt WORKDIR OUT.json SPEC...
SPEC = name:w1,w2:cap
"""
import ast
import json
import os
import re
import subprocess
import sys
import time

D = {1: "x", -1: "X", 2: "y", -2: "Y"}


def ac19_lines(path):
    out = []
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        a = ast.literal_eval(line)
        n = len(a) // 2
        w1 = "".join(D[v] for v in a[:n] if v)
        w2 = "".join(D[v] for v in a[n:] if v)
        out.append(f"{w1},{w2}")
    return out


def main():
    engine, ac19, work, outp = sys.argv[1:5]
    specs = sys.argv[5:]
    os.makedirs(work, exist_ok=True)
    lst = os.path.join(work, "ac19_pairs.txt")
    lines = ac19_lines(ac19)
    with open(lst, "w") as f:
        f.write("\n".join(lines) + "\n")
    res = {"ac19_count": len(lines), "runs": []}
    for spec in specs:
        name, pair, cap = spec.split(":")
        cap = int(cap)
        ck = os.path.join(work, f"{name}_cap{cap}.ckpt")
        t0 = time.time()
        r = subprocess.run([engine, "--source", pair, "--cap", str(cap), "--store", str(cap + 2),
                            "--ref", "none", "--maxorbits", "8000000", "--save", ck],
                           capture_output=True, text=True)
        t1 = time.time()
        summ = [l for l in r.stdout.splitlines() if l.startswith("orbits stored") or l.startswith("group generated")]
        r2 = subprocess.run([engine, "--load", ck, "--lookup", lst], capture_output=True, text=True)
        found = [l for l in r2.stdout.splitlines() if l.startswith("LOOKUP") and " FOUND " in l]
        tail = [l for l in r2.stdout.splitlines() if l.startswith("lookup:")]
        res["runs"].append({"name": name, "source": pair, "cap": cap, "engine_summary": summ,
                            "lookup_summary": tail, "hits": found[:50], "nhits": len(found),
                            "seconds_search": round(t1 - t0, 1), "seconds_lookup": round(time.time() - t1, 1)})
        os.remove(ck)
        json.dump(res, open(outp, "w"), indent=1)
        print(name, cap, summ, tail, len(found), flush=True)


if __name__ == "__main__":
    main()
