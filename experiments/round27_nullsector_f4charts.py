#!/usr/bin/env python3
"""Round 27 `nullsector`: the chart computation of round27_nullsector_fpcharts.py with the Groebner
basis computed by msolve (F4, reduced basis, grevlex = Singular dp in the same variable order, one
thread), and the reductions done by Singular with the msolve basis declared as a standard basis.

For each chart (component file from round26_nilpotent_gen.py / round27_nullsector_gen2.py):
  1. msolve -g 2 -t 1  -> reduced Groebner basis G over F_p;
  2. Singular: G is read with attribute isSB; checks
       (a) every generator of I reduces to 0 modulo G         (I subset of <G>)
       (b) std(G) has the same size and leading ideal as G    (G is a standard basis)
     then  reduce(TV(X) - TV(B^3), G) == 0  for every test polyhedron X.
     Membership f in I needs only G subset of I (msolve's output consists of elements of I) and a
     division with remainder 0; (a) and (b) make G a Groebner basis of exactly I up to that
     inclusion, which is what a NON-membership statement needs.

usage: python3 -B experiments/round27_nullsector_f4charts.py <outdir> <p> <cs> "<signs>:<wvals>" [...]
          [--timeout s]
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
MSOLVE_DIR = "/tmp/claude-0/s/481689775154/scratchpad/nullsector/bin"   # copy of round-26's build
REF = "TV_V2_2_thick"


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def gen_component(outdir, p, cs, signs, wvals):
    tag = f"{cs}_{signs.replace('-', 'm').replace('+', 'p')}_w{wvals.replace(',', '')}_p{p}"
    comp = os.path.join(outdir, tag + ".sing")
    if not os.path.exists(comp):
        if signs == "free":
            cmd = [sys.executable, "-B", os.path.join(HERE, "round27_nullsector_gen2.py"), "--char", str(p),
                   "--wvals", wvals, "--", cs.replace("_free", ""), comp]
        else:
            cmd = [sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_gen.py"), "--char", str(p),
                   "--wvals", wvals, "--", cs, signs, comp]
        subprocess.run(cmd, check=True, capture_output=True)
    return tag, comp


def run_chart(outdir, p, cs, signs, wvals, timeout, memkb=2900000):
    tag, comp = gen_component(outdir, p, cs, signs, wvals)
    txt = open(comp).read()
    vars_ = re.search(r'ring r = \d+, \((.*?)\)', txt).group(1).split(',')
    gens = re.search(r'ideal I = (.*?);\n', txt, re.S).group(1).replace('\n', '')
    names = re.search(r'string ALLNAMES = "([^"]*)"', txt).group(1).split(",")
    ms_in = os.path.join(outdir, tag + ".ms")
    with open(ms_in, "w") as fh:
        fh.write(",".join(vars_) + "\n%d\n" % p)
        fh.write(gens.replace(',', ',\n') + "\n")
    res = {"tag": tag, "signs": signs, "wvals": wvals, "p": p, "engine": "msolve", "nvars": len(vars_)}
    t0 = time.time()
    env = dict(os.environ, LD_LIBRARY_PATH=MSOLVE_DIR)
    try:
        pr = subprocess.run([os.path.join(MSOLVE_DIR, "msolve"), "-f", ms_in, "-o", ms_in + ".out", "-g", "2",
                             "-t", "1", "-v", "0"], capture_output=True, text=True, timeout=timeout,
                            preexec_fn=limits(memkb), env=env)
    except subprocess.TimeoutExpired:
        res.update(status="TIMEOUT", time=round(time.time() - t0, 1))
        return res
    res["msolve_time"] = round(time.time() - t0, 1)
    if pr.returncode != 0 or not os.path.exists(ms_in + ".out"):
        res.update(status="MSOLVE_FAIL", error=(pr.stdout + pr.stderr)[-500:])
        return res
    out = open(ms_in + ".out").read()
    body = out[out.index('['):out.rindex(']') + 1].strip()[1:-1]
    polys = [s.strip().replace('\n', '') for s in body.split(',') if s.strip()]
    gbfile = os.path.join(outdir, tag + ".msgb")
    with open(gbfile, "w") as fh:
        fh.write(",".join(polys) + "\n")
    res["gb_size"] = len(polys)
    lines = [f'< "{comp}";', "option(redSB);", f'string sG = read("{gbfile}");',
             'execute("ideal G = " + sG + ";");', 'attrib(G, "isSB", 1);',
             'int bad = 0; int i; for (i = 1; i <= size(I); i++) { if (reduce(I[i], G) != 0) { bad++; } }',
             'print("@@IinG " + string(bad));',
             'ideal H = G[1..size(G)]; ideal G2 = std(H); print("@@STD " + string(size(G2)) + " " + string(size(G)) + " " + '
             'string(size(reduce(lead(G2), std(lead(G)))) == 0 && size(reduce(lead(G), std(lead(G2)))) == 0));',
             'print("@@DIM " + string(dim(G)));',
             f'print("@@REFZERO " + string(reduce({REF}, G) == 0));']
    for nm in names:
        if nm != REF:
            lines.append(f'print("@@DIFF {nm} " + string(reduce({nm} - {REF}, G) == 0) + " " + '
                         f'string(reduce({nm}, G) == 0));')
    lines.append("quit;")
    script = os.path.join(outdir, tag + ".red.sing")
    open(script, "w").write("\n".join(lines) + "\n")
    t1 = time.time()
    try:
        pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True,
                            timeout=timeout, preexec_fn=limits(memkb))
        sout = pr.stdout + pr.stderr
    except subprocess.TimeoutExpired:
        res.update(status="REDUCE_TIMEOUT")
        return res
    open(os.path.join(outdir, tag + ".red.out"), "w").write(sout)
    res["reduce_time"] = round(time.time() - t1, 1)
    m = re.search(r"@@IinG (\d+)", sout)
    res["I_not_in_G"] = int(m.group(1)) if m else None
    m = re.search(r"@@STD (\d+) (\d+) (\d)", sout)
    res["std_check"] = (m is not None and m.group(1) == m.group(2) and m.group(3) == "1")
    m = re.search(r"@@DIM (-?\d+)", sout)
    res["dim"] = int(m.group(1)) if m else None
    res["ref_zero"] = "@@REFZERO 1" in sout
    diffs = {mm.group(1): (mm.group(2) == "1") for mm in re.finditer(r"@@DIFF (\S+) (\d) (\d)", sout)}
    res["nonzero_diffs"] = sorted(k for k, z in diffs.items() if not z)
    res["n_diffs"] = len(diffs)
    res["singular_error"] = "? " in sout
    res["status"] = ("OK" if (not res["singular_error"] and len(diffs) == len(names) - 1 and res["I_not_in_G"] == 0
                              and res["std_check"]) else "INCOMPLETE")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("p", type=int)
    ap.add_argument("cs")
    ap.add_argument("charts", nargs="+")
    ap.add_argument("--timeout", type=int, default=3000)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    js = os.path.join(a.outdir, f"f4summary_{a.cs}_p{a.p}.json")
    old = json.load(open(js)) if os.path.exists(js) else []
    keep = {x["tag"]: x for x in old}
    for ch in a.charts:
        signs, wv = ch.split(":")
        r = run_chart(a.outdir, a.p, a.cs, signs, wv, a.timeout)
        print(json.dumps(r), flush=True)
        keep[r["tag"]] = r
        json.dump(list(keep.values()), open(js, "w"), indent=1)


if __name__ == "__main__":
    main()
