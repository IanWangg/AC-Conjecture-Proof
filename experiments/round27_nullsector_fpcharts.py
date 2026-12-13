#!/usr/bin/env python3
"""Round 27 `nullsector`: King's ideal (= the T, U, L~ move ideal; round26_nogo_kingcmp) for three
colours over F_p, per CRT sign component and Lemma-H chart, and the membership test

        TV(X) - TV(B^3)  in  I_{F,eps} + (w_x - 1)   over F_p

for every test polyhedron X (Y3, Y5, Y7, Y9, the Poincare spine, 19 acyclic, 16 torsion controls,
lens spaces).  By Proposition A (CRT over t-signs, char != 2), Lemma H (round-26 nilpotent, proof
valid over any field of characteristic != 2) and the colour symmetry, a homogeneous difference lies
in King's full ideal over F_p iff it reduces to 0 in the six charts
    (---), (+++), (-++), (++-), (+--), (-+-)  at w(0) = 1         (triv3)
    (--), (-+), (+-), (++) at w(0) = 1 and at w(+-1) = 1           (inv3; signs (t(+-1), t(0)))
If all differences vanish, then Z_R(X) = Z_R(B^3) for EVERY solution of the local equations over
EVERY commutative F_p-algebra R (with t^2 = 1): null sector and nilpotents included.

usage: python3 -B experiments/round27_nullsector_fpcharts.py <outdir> <p> [triv3|inv3] [--timeout s]
       [--only signs:wvals,...] [--engine slimgb|std]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import resource
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CHARTS = {
    "triv3": [("---", "1,x,x"), ("+++", "1,x,x"), ("-++", "1,x,x"), ("++-", "1,x,x"), ("+--", "1,x,x"),
              ("-+-", "1,x,x")],
    # inv3 colours [-1, 0, 1]; weight orbits {+-1} (first), {0} (second); signs (t(+-1), t(0))
    "inv3": [(s, wv) for s in ("--", "-+", "+-", "++") for wv in ("1,x", "x,1")],
    # two colours: triv2 = {0,1} (charts at w(0) = 1 cover all by the 0 <-> 1 symmetry), inv2 = {+,-}
    "triv2": [("--", "1,x"), ("++", "1,x"), ("+-", "1,x"), ("-+", "1,x")],
    "inv2": [("-", "1"), ("+", "1")],
    # characteristic 2: no CRT; t kept free (t^2 - 1 = (t-1)^2 in I); by the colour symmetry one chart
    # per weight orbit up to permutation suffices
    "triv3_free": [("free", "1,x,x")],
    "inv3_free": [("free", "1,x"), ("free", "x,1")],
    "triv2_free": [("free", "1,x")],
    "inv2_free": [("free", "1")],
}
REF = "TV_V2_2_thick"


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def run_chart(outdir, p, cs, signs, wvals, timeout, engine, memkb=2900000):
    tag = f"{cs}_{signs.replace('-', 'm').replace('+', 'p')}_w{wvals.replace(',', '').replace('x', 'x')}_p{p}"
    comp = os.path.join(outdir, tag + ".sing")
    if not os.path.exists(comp):
        if signs == "free":
            subprocess.run([sys.executable, "-B", os.path.join(HERE, "round27_nullsector_gen2.py"), "--char", str(p),
                            "--wvals", wvals, "--", cs.replace("_free", ""), comp], check=True, capture_output=True)
        else:
            subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_gen.py"), "--char", str(p),
                            "--wvals", wvals, "--", cs, signs, comp], check=True, capture_output=True)
    names = re.search(r'string ALLNAMES = "([^"]*)"', open(comp).read()).group(1).split(",")
    gbfile = os.path.join(outdir, tag + ".gb")
    lines = [f'< "{comp}";', "option(redSB);", "int t0 = rtimer;", f"ideal G = {engine}(I);",
             'print("@@GB size " + string(size(G)) + " dim " + string(dim(G)) + " time " + string(rtimer-t0));',
             f'write(":w {gbfile}", G);',
             f'print("@@REFZERO " + string(reduce({REF}, G) == 0));']
    for nm in names:
        if nm == REF:
            continue
        lines.append(f'print("@@DIFF {nm} " + string(reduce({nm} - {REF}, G) == 0) + " " + string(reduce({nm}, G) == 0));')
    lines.append("quit;")
    script = os.path.join(outdir, tag + ".run.sing")
    open(script, "w").write("\n".join(lines) + "\n")
    t0 = time.time()
    try:
        pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True,
                            timeout=timeout, preexec_fn=limits(memkb))
        out = pr.stdout + pr.stderr
    except subprocess.TimeoutExpired:
        return {"tag": tag, "status": "TIMEOUT", "time": time.time() - t0}
    open(os.path.join(outdir, tag + ".out"), "w").write(out)
    res = {"tag": tag, "signs": signs, "wvals": wvals, "p": p, "time": round(time.time() - t0, 1)}
    m = re.search(r"@@GB size (\d+) dim (-?\d+) time (\d+)", out)
    if not m:
        res["status"] = "NO_GB"
        res["error"] = out[-500:]
        return res
    res["gb_size"], res["dim"] = int(m.group(1)), int(m.group(2))
    res["ref_zero"] = "@@REFZERO 1" in out
    diffs = {}
    for mm in re.finditer(r"@@DIFF (\S+) (\d) (\d)", out):
        diffs[mm.group(1)] = (mm.group(2) == "1", mm.group(3) == "1")
    res["nonzero_diffs"] = sorted(k for k, (z, _) in diffs.items() if not z)
    res["n_diffs"] = len(diffs)
    res["singular_error"] = "? " in out
    res["status"] = "OK" if not res["singular_error"] and len(diffs) == len(names) - 1 else "INCOMPLETE"
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("p", type=int)
    ap.add_argument("cs", nargs="?", default="triv3")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--only", default=None)
    ap.add_argument("--engine", default="slimgb")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    charts = CHARTS[a.cs]
    if a.only:
        want = [tuple(x.split(":")) for x in a.only.split(";")]
        charts = [c for c in charts if c in want]
    allres = []
    for signs, wv in charts:
        r = run_chart(a.outdir, a.p, a.cs, signs, wv, a.timeout, a.engine)
        allres.append(r)
        print(json.dumps(r), flush=True)
    js = os.path.join(a.outdir, f"summary_{a.cs}_p{a.p}.json")
    old = json.load(open(js)) if os.path.exists(js) else []
    keep = {x["tag"]: x for x in old}
    for r in allres:
        keep[r["tag"]] = r
    json.dump(list(keep.values()), open(js, "w"), indent=1)


if __name__ == "__main__":
    main()
