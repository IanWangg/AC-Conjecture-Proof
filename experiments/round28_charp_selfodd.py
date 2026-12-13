#!/usr/bin/env python3
"""Round 28 `charp`: the self-odd constraint in characteristic 0, chart by chart.

For a CRT sign component of King's ideal (BE, N, L~, t := eps) and a Lemma-H chart w(x) = 1,
compute the reduced Groebner basis over Q (Singular slimgb, <= 2.9 GB), and test for every vertex
class W_c that contains a *self-odd* slot triad (a,a,a) with t(a) = -1 whether W_c lies in the chart
ideal (reduce(W_c, G) == 0).  For labels with an involution the slot triad is read with orientation:
the colours of the three corners leaving the slot, so (a,a,a) means a (x) a (x) a contains 1 in the
fusion-rule sense (e.g. Z/3: 1+1+1 = 0).

Also records the primes dividing the leading coefficients of the primitive integer basis elements
(the monic basis is p-integral for every other prime), and the full list of single-variable basis
elements.

By Lemma H (round-26 nilpotent; any char != 2) a homogeneous f lies in the full sign component iff it
lies in every chart w(x) = 1; W_c is homogeneous.  With the colour symmetry the charts below cover
all sign patterns of triv3 (see report §2).

  python3 -B experiments/round28_charp_selfodd.py <outdir> <colourset> <signs> <wvals> [--char 0]
"""
import argparse
import json
import os
import re
import resource
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def slot_triads(key, F):
    """outgoing corner colours at each slot s of the canonical key (c01,c02,c03,c12,c13,c23)."""
    lab = [F.labels[i] for i in key]
    col = {}
    for (x, y), v in zip(((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)), lab):
        col[(x, y)] = v
        col[(y, x)] = F.inv[v]
    return [tuple(col[(s, j)] for j in range(4) if j != s) for s in range(4)]


def selfodd_classes(F, VT, signs):
    tsign = {}
    for o, sg in zip(VT.worbs, signs):
        lab = F.labels[o]
        tsign[lab] = 1 if sg == "+" else -1
        tsign[F.inv[lab]] = tsign[lab]
    out = []
    for i, key in enumerate(VT.Wclasses):
        trs = slot_triads(key, F)
        if any(tr[0] == tr[1] == tr[2] and tsign[tr[0]] == -1 for tr in trs):
            out.append(i)
    return out


def factor_small(n, bound=200):
    n = abs(n)
    ps = []
    p = 2
    while p <= bound and n > 1:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return ps, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("cs")
    ap.add_argument("signs")
    ap.add_argument("wvals")
    ap.add_argument("--char", type=int, default=0)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--memkb", type=int, default=2900000)
    a = ap.parse_args()
    from round25_kingtv_core import VarTable
    from round25_kingtv_pipeline import colourset
    os.makedirs(a.outdir, exist_ok=True)
    F = colourset(a.cs)
    VT = VarTable(F)
    so = selfodd_classes(F, VT, a.signs)
    tag = "%s_%s_w%s_p%d" % (a.cs, a.signs.replace("-", "m").replace("+", "p"), a.wvals.replace(",", ""), a.char)
    comp = os.path.join(a.outdir, tag + ".sing")
    if not os.path.exists(comp):
        subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_gen.py"), "--char", str(a.char),
                        "--wvals", a.wvals, "--polys", "core", "--", a.cs, a.signs, comp], check=True,
                       capture_output=True)
    gbf = os.path.join(a.outdir, tag + ".gbq")
    lines = ['< "%s";' % comp, "option(redSB);", "option(redTail);", "int t0 = rtimer;", "ideal G = slimgb(I);",
             'print("@@GB " + string(size(G)) + " " + string(dim(G)) + " " + string(rtimer - t0));',
             "int i;",
             'for (i = 1; i <= ncols(G); i++) { write(":a %s", string(leadcoef(G[i])) + " ; " + string(G[i])); }' % gbf]
    for i in so:
        lines.append('print("@@SO W%d " + string(reduce(W%d, G) == 0));' % (i, i))
    lines.append("quit;")
    script = os.path.join(a.outdir, tag + ".so.sing")
    open(script, "w").write("\n".join(lines) + "\n")
    if os.path.exists(gbf):
        os.remove(gbf)
    t0 = time.time()
    pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True,
                        timeout=a.timeout, preexec_fn=limits(a.memkb))
    out = pr.stdout + pr.stderr
    m = re.search(r"@@GB (\d+) (-?\d+) (\d+)", out)
    res = {"tag": tag, "cs": a.cs, "signs": a.signs, "wvals": a.wvals, "char": a.char,
           "selfodd_classes": ["W%d" % i for i in so],
           "selfodd_names": [F.class_name(VT.Wclasses[i]) for i in so], "seconds": round(time.time() - t0, 1)}
    if not m:
        res["status"] = "NO_GB"
        res["tail"] = out[-400:]
        print(json.dumps(res))
        return
    res["gb_size"], res["dim"] = int(m.group(1)), int(m.group(2))
    inI = {mm.group(1): mm.group(2) == "1" for mm in re.finditer(r"@@SO (W\d+) (\d)", out)}
    res["selfodd_in_ideal"] = inI
    res["all_selfodd_in_ideal"] = all(inI.values()) and len(inI) == len(so)
    primes = set()
    big = []
    single = []
    for line in open(gbf):
        lc, poly = line.split(";", 1)
        lc = int(lc.strip())
        ps, rest = factor_small(lc)
        primes.update(ps)
        if rest > 1:
            big.append(rest)
        if re.fullmatch(r"W\d+", poly.strip()):
            single.append(poly.strip())
    res["leadcoef_primes"] = sorted(primes)
    res["leadcoef_unfactored"] = big
    res["single_variable_elements"] = single
    res["singular_error"] = "? " in out
    res["status"] = "OK" if not res["singular_error"] else "ERROR"
    print(json.dumps(res))


if __name__ == "__main__":
    main()
