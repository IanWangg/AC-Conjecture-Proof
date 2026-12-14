#!/usr/bin/env python3
"""Round 37 `stable`: Biedenharn-Elliott normal forms (T-invariants) of many classes, deduplicated, and comparison
with the candidates' normal forms (research/round-37-stable.md, Section 3).

Same invariant as experiments/round36_orbifold_tvtclass.py (King's state sum tv~_{2,1} with colours {1, 2}, reduced
modulo a Groebner basis of the Biedenharn-Elliott ideal only; Theorem 3.1 of research/round-36-orbifold.md): the
state sums are computed with the same Round 25 core and the same variable table, identical state sums are reduced
once, and Singular reduces the distinct ones in one job.

  python3 -B round37_stable_nfscan.py LT_FILE [--tw 2] [--out OUT] [--cand RESULTS_FILE] [--limit N]
                                       [--reps REPS_OUT]
--cand: parse every "NF #" entry of the candidate sections of results/round36_orbifold_tvtclass.txt (sections whose
header line names r107/r137/c4 files) or of an OUT file of this script (lines "NF count minV ..."), and report the
shared normal forms.
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round36_orbifold_tvtclass as T  # noqa: E402  (ColourSet, VarTable, ideal, to_poly: same objects as Round 36)
from round25_kingtv_core import king_ideal, dedupe, state_sum, poly_to_singular  # noqa: E402


def parse_cand(fn):
    """normal forms listed in a results file: Round 36 format (candidate sections) or this script's OUT format."""
    out = {}
    lines = open(fn).read().splitlines()
    sec = None
    for i, l in enumerate(lines):
        m = re.match(r'^(\S+\.lt): \d+ polyhedra', l)
        if m:
            sec = m.group(1)
            continue
        m = re.match(r'\s+NF #(\d+): .*\(members (\d+)', l)
        if m and sec and not sec.startswith(('b3', 'tc_')):
            out.setdefault(lines[i + 1].strip(), []).append((sec, int(m.group(2))))
        m = re.match(r'^NF\t(\d+)\t(\d+)\t(.+)$', l)
        if m:
            out.setdefault(m.group(3).strip(), []).append((os.path.basename(fn), int(m.group(1))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--tw", type=int, default=2)
    ap.add_argument("--out", default=None)
    ap.add_argument("--cand", action="append", default=[])
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--reps", default=None, help="write one 'tw V code' line per normal form (smallest V)")
    a = ap.parse_args()
    t0 = time.time()
    gens = dedupe(king_ideal(T.VT, zero_classes=T.ZERO, one_classes=T.ONE, fixed=T.FIXED, which=('BE',)))
    gstr = sorted({poly_to_singular(g, T.NAMES) for _, _, g in gens})
    sums = {}  # state sum string -> [count, minV, code]
    n = 0
    for ln in open(a.inp):
        p = ln.split()
        if len(p) < 4 or int(p[0]) != a.tw:
            continue
        code = " ".join(p[2:])
        P = T.to_poly(code)
        assert sum(P.twisted()) == a.tw
        s = poly_to_singular(state_sum(P, T.VT, zero_classes=T.ZERO, one_classes=T.ONE, fixed=T.FIXED), T.NAMES)
        e = sums.get(s)
        V = int(p[1])
        if e is None:
            sums[s] = [1, V, code]
        else:
            e[0] += 1
            if V < e[1]:
                e[1], e[2] = V, code
        n += 1
        if n >= a.limit:
            break
    t1 = time.time()
    keys = list(sums)
    script = ["option(redSB); option(redTail);", "ring r = 0, (A,B,C,D,w2,t1,t2), dp;",
              "ideal I = " + ",".join(gstr) + ";", "ideal G = std(I);"]
    for i, sm in enumerate(keys):
        script.append("poly p = %s; print(\"NF %d\"); reduce(p, G); kill p;" % (sm, i))
    script.append("quit;")
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
        fh.write("\n".join(script) + "\n")
        path = fh.name
    out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True, timeout=7200).stdout
    os.unlink(path)
    nf = {}
    cur = None
    for line in out.splitlines():
        if line.startswith("NF "):
            cur = int(line[3:])
            continue
        if cur is not None and line.strip():
            nf[cur] = line.strip()
            cur = None
    assert len(nf) == len(keys), (len(nf), len(keys))
    agg = defaultdict(lambda: [0, 99, None])
    for i, k in enumerate(keys):
        c, V, code = sums[k]
        e = agg[nf[i]]
        e[0] += c
        if V < e[1]:
            e[1], e[2] = V, code
    lines = ["%s: %d classes with tw = %d, %d distinct state sums, %d distinct normal forms (%.0f s state sums, %.0f s "
             "Singular)" % (os.path.basename(a.inp), n, a.tw, len(keys), len(agg), t1 - t0, time.time() - t1)]
    for f, (c, V, code) in sorted(agg.items(), key=lambda x: -x[1][0]):
        lines.append("NF\t%d\t%d\t%s" % (c, V, f))
    if a.cand:
        cand = {}
        for fn in a.cand:
            for f, v in parse_cand(fn).items():
                cand.setdefault(f, []).extend(v)
        shared = [f for f in agg if f in cand]
        lines.append("candidate normal forms: %d; shared with this file: %d" % (len(cand), len(shared)))
        for f in shared:
            lines.append("  SHARED: %s | here: %d classes (min V %d) | candidates: %s" % (f, agg[f][0], agg[f][1], cand[f]))
    txt = "\n".join(lines)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)
    if a.reps:
        with open(a.reps, "w") as fh:
            for f, (c, V, code) in agg.items():
                fh.write("%d %d %s\n" % (a.tw, V, code))


if __name__ == "__main__":
    main()
