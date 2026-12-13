#!/usr/bin/env python3
"""Round 29 `fourlabel`: run msolve (F4, reduced grevlex Groebner basis, option -g 2) on a D(W_c)
chart, as an alternative engine to Singular's slimgb.

  python3 -B round29_fourlabel_msolve.py <chart.sing> <outdir> --one W90 [--inv W4,W14] [--zero ..]
         [--extrafile f] [--threads 1]

The chart generators, W_c - 1, the zero classes, extra generators and 1 - y_i*X_i (inversions) are
written in msolve format; the variable order is the chart's (then y1, y2, ...), so msolve's grevlex
equals Singular's dp on the same ring and the basis can be read back into Singular (attrib isSB).
"""
import argparse
import os
import re
import resource
import subprocess
import time

MSOLVE = "/tmp/claude-0/s/481689775154/scratchpad/nullsector/bin/msolve"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("outdir")
    ap.add_argument("--one", required=True)
    ap.add_argument("--inv", default="")
    ap.add_argument("--zero", default="")
    ap.add_argument("--extrafile", default="")
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--memkb", type=int, default=2900000)
    ap.add_argument("--timeout", type=int, default=3000)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    txt = open(a.chart).read()
    m = re.search(r"ring r = (\d+), \(([^)]*)\), dp;", txt)
    ch, vars_ = m.group(1), m.group(2).split(",")
    gens = re.search(r"ideal I = (.*?);\n", txt, re.S).group(1).replace("\n", "").split(",")
    invs = [x for x in a.inv.split(",") if x]
    ys = ["yy%d" % (i + 1) for i in range(len(invs))]
    extra = ["%s-1" % a.one] + [z for z in a.zero.split(",") if z] + ["1-%s*%s" % (y, x) for y, x in zip(ys, invs)]
    if a.extrafile:
        extra += [g.strip().replace("\n", "") for g in open(a.extrafile).read().split(";") if g.strip()]
    allg = [g.replace(" ", "") for g in gens + extra]
    base = os.path.basename(a.chart).replace(".sing", "") + "_ms_" + a.one + (("_" + a.tag) if a.tag else "")
    fin = os.path.join(a.outdir, base + ".ms")
    fout = os.path.join(a.outdir, base + ".msout")
    with open(fin, "w") as fh:
        fh.write(",".join(vars_ + ys) + "\n" + ch + "\n" + ",\n".join(allg) + "\n")

    def lim():
        resource.setrlimit(resource.RLIMIT_AS, (a.memkb * 1024, a.memkb * 1024))
        os.nice(max(0, 10 - os.nice(0)))
    env = dict(os.environ, LD_LIBRARY_PATH=os.path.dirname(MSOLVE))
    t0 = time.time()
    try:
        pr = subprocess.run([MSOLVE, "-f", fin, "-o", fout, "-g", "2", "-t", str(a.threads), "-v", "1"],
                            capture_output=True, text=True, timeout=a.timeout, preexec_fn=lim, env=env)
        log = pr.stdout + pr.stderr
        status = "rc=%d" % pr.returncode
    except subprocess.TimeoutExpired:
        log, status = "", "TIMEOUT"
    open(os.path.join(a.outdir, base + ".mslog"), "w").write(log)
    n = 0
    if os.path.exists(fout):
        s = open(fout).read()
        n = s.count(",") + 1 if s.strip() else 0
    print("%s: %s, %.1fs, output %s (%d comma-separated items)" % (base, status, time.time() - t0, fout, n))
    print(log[-800:])


if __name__ == "__main__":
    main()
