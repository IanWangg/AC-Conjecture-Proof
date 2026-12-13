#!/usr/bin/env python3
"""Round 29 `fourlabel`: is the bubble weight locally constant on vertices?

For a vertex class K with node triads tau_0..tau_3 the test polynomials are
        W_K * (B(tau_i) - B(tau_j)),      B(tau) = sum_{x,y,z} w_x w_y w_z V(tau,x,y,z)^2
(Round 26 nogo Lemma 1.2; V(a,b,c,x,y,z) = vertex weight of the K4 colouring with arcs
01,02,03,12,13,23 coloured a,b,c,x,y,z, node 0 carrying (a,b,c)).  If all of them lie in the chart
ideal, then on every solution over every algebra of the chart B is constant along every non-zero
vertex, hence constant on every triad-connected component of the support (report §4, Lemma 4.2).
The script writes a Singular file that computes a GB of the chart ideal (+ optional extra
generators) and reduces every test polynomial; it also writes the polynomials B(tau) (for use as
extra generators: --nullgens writes W_K*B(tau) for every class K and node triad tau).

  python3 -B round29_fourlabel_bconst.py <chart.sing> <outdir> [--extra "..."] [--nullgens] [--run]
"""
import argparse
import itertools
import os
import re
import resource
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import canon, node_triads  # noqa: E402


def parse_chart(txt):
    classes = {}
    for m in re.finditer(r"//   W(\d+) = \|(\d) (\d) (\d); (\d) (\d) (\d)\|", txt):
        k = int(m.group(1))
        a, b, c, f, e, d = (int(m.group(i)) for i in range(2, 8))
        key = (a, b, d, c, e, f)       # PAIRS colouring (c01,c02,c03,c12,c13,c23), trivial involution
        assert canon(key) == key
        classes[key] = "W%d" % k
    ring = re.search(r"ring r = (\S+), \(([^)]*)\), dp;", txt)
    return classes, ring.group(1), ring.group(2).split(",")


def bubble_poly(tau, m, classes, varset):
    """B(tau) as a Singular string (terms w_x*w_y*w_z*W^2), using only variables present."""
    terms = {}
    a, b, c = tau
    for x, y, z in itertools.product(range(m), repeat=3):
        key = canon((a, b, c, x, y, z))
        W = classes.get(key)
        if W is None:          # class set to zero by a rule
            continue
        ws = tuple(sorted(("w%d" % x, "w%d" % y, "w%d" % z)))
        mono = ws + (W, W)
        terms[mono] = terms.get(mono, 0) + 1
    out = []
    for mono, cnt in sorted(terms.items()):
        fac = []
        for v in mono:
            fac.append(v if v in varset else "1")   # fixed weights are 1 in w1xx charts
        out.append("%d*%s" % (cnt, "*".join(fac)))
    return "+".join(out) if out else "0"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("outdir")
    ap.add_argument("--extra", default="")
    ap.add_argument("--nullgens", action="store_true", help="only write the W_K*B(tau) generators")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--gb", default="", help="use a stored reduced GB (Singular write format) instead of computing one")
    ap.add_argument("--yy", action="store_true", help="the stored GB lives in the ring with the extra variable yy")
    ap.add_argument("--memkb", type=int, default=2900000)
    ap.add_argument("--timeout", type=int, default=3000)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    txt = open(a.chart).read()
    classes, ch, vars_ = parse_chart(txt)
    varset = set(vars_)
    m = 1 + max(max(k) for k in classes)
    triads = sorted({tuple(sorted(t)) for t in itertools.combinations_with_replacement(range(m), 3)})
    B = {t: bubble_poly(t, m, classes, varset) for t in triads}
    base = os.path.basename(a.chart).replace(".sing", "")
    if a.nullgens:
        gens = []
        for key, W in sorted(classes.items(), key=lambda kv: int(kv[1][1:])):
            for t in sorted(set(node_triads(key))):
                if B[t] != "0":
                    gens.append("%s*(%s)" % (W, B[t]))
        path = os.path.join(a.outdir, base + "_nullgens.txt")
        open(path, "w").write(";\n".join(gens) + "\n")
        print("wrote %d null generators to %s" % (len(gens), path))
        return
    tests = []
    for key, W in sorted(classes.items(), key=lambda kv: int(kv[1][1:])):
        nt = sorted(set(node_triads(key)))
        for t1, t2 in itertools.combinations(nt, 2):
            tests.append((W, t1, t2, "%s*((%s)-(%s))" % (W, B[t1], B[t2])))
    L = ['< "%s";' % os.path.abspath(a.chart), "option(redSB);"]
    if a.gb:
        if a.yy:
            L += ["ring r2 = %s, (%s, yy), dp;" % (ch, ",".join(vars_)), "option(redSB);"]
        L += ['string sg = read("%s");' % os.path.abspath(a.gb), 'execute("ideal G = " + sg + ";");',
              "int t0 = rtimer;", "G = std(G);"]
    else:
        if a.extra:
            L.append("I = I + ideal(%s);" % a.extra)
        L += ["int t0 = rtimer;", "ideal G = slimgb(I);"]
    L += [
          'print("@@GB " + string(size(G)) + " " + string(dim(G)) + " " + string(rtimer - t0));',
          "int nz = 0; poly f;"]
    for W, t1, t2, s in tests:
        L.append("f = reduce(%s, G); if (f != 0) { nz++; print(\"@@NZ %s %s %s\"); }" % (
            s, W, "".join(map(str, t1)), "".join(map(str, t2))))
    L += ['print("@@TESTS %d NONZERO " + string(nz));' % len(tests), "quit;"]
    gtag = ("_" + os.path.basename(a.gb).replace(",", "+")) if a.gb else ""
    script = os.path.join(a.outdir, base + gtag + "_bconst.sing")
    open(script, "w").write("\n".join(L) + "\n")
    print("wrote %s (%d tests)" % (script, len(tests)))
    if a.run:
        t0 = time.time()

        def lim():
            resource.setrlimit(resource.RLIMIT_AS, (a.memkb * 1024, a.memkb * 1024))
            os.nice(max(0, 10 - os.nice(0)))   # total niceness 10 (no double nice)
        pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True,
                            timeout=a.timeout, preexec_fn=lim)
        out = pr.stdout + pr.stderr
        open(script.replace(".sing", ".out"), "w").write(out)
        gb = re.search(r"@@GB (\d+) (-?\d+) (\d+)", out)
        nz = re.search(r"@@TESTS (\d+) NONZERO (\d+)", out)
        print("chart %s: GB %s, tests %s, nonzero %s, %.1fs" % (
            base, gb.groups() if gb else None, nz.group(1) if nz else None, nz.group(2) if nz else None,
            time.time() - t0))
        for x in re.findall(r"@@NZ (.*)", out)[:20]:
            print("  nonzero:", x)


if __name__ == "__main__":
    main()
