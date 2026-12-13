#!/usr/bin/env python3
"""Round 25 kingtv: minimal primes of a weight-free CRT component of King's ideal.

For colour set F and twist signs eps, consider I_{F,eps} in k[W, w] (weights are variables).
We compute
  * whether I_{F,eps} is radical (radical(I) reduces to 0 modulo a standard basis of I),
  * its minimal primes P (primdec.lib, minAssGTZ), with dim P and the weight locus P ∩ k[w],
  * for test polyhedra Q: whether TV(Q) - TV(B^3) lies in each P.
If I is radical, R/I embeds in the product of the residue fields of the minimal primes, so the coset
of TV(Q) is determined by its images there (field-valued = "numerical" solutions over function fields).

  python3 round25_kingtv_primdec.py <colourset> <signs> [--char p] [--timeout s] [--json out]
"""
import argparse
import json
import os
import resource
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum, poly_to_singular
from round25_kingtv_pipeline import colourset
from round25_kingtv_eval import load_polys

REF = "V2_2_thick"
TESTS = ["Y7_AK3_FM", "Y5_AK2_FM", "C2_H1_2_tw0", "C2_H1_2x2_tw0", "C2_H1_3_tw0", "L83_King"]


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('signs')
    ap.add_argument('--char', type=int, default=0)
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--workdir', default='/tmp/claude-0/s/481689775154/scratchpad/kingtv/red')
    ap.add_argument('--json', default=None)
    a = ap.parse_args()
    F = colourset(a.colourset)
    VT = VarTable(F, Wclasses=F.all_classes())
    fixed = {VT.tidx[o]: (1 if sg == '+' else -1) for o, sg in zip(VT.worbs, a.signs)}
    names = VT.names()
    gens = dedupe(king_ideal(VT, zero_classes=frozenset(), one_classes=frozenset(), fixed=fixed))
    gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
    vars_ = [n for n in names if not n.startswith('t')]
    wvars = [n for n in vars_ if n.startswith('w')]
    polys = dict(load_polys())
    sums = {nm: poly_to_singular(state_sum(polys[nm], VT, zero_classes=frozenset(), one_classes=frozenset(),
                                           fixed=fixed), names) for nm in [REF] + TESTS}
    tag = "%s_%s_c%d" % (a.colourset, a.signs.replace('+', 'p').replace('-', 'm'), a.char)
    sc = ['LIB "primdec.lib";', 'LIB "elim.lib";',
          "ring r = %d, (%s), dp;" % (a.char, ",".join(vars_)),
          "ideal I = " + ",\n".join(gstr) + ";",
          "ideal G = std(I);",
          'print("@@DIM " + string(dim(G)) + " GB " + string(size(G)));',
          "ideal Rd = radical(I);",
          "int isr = 1; int j;",
          "for (j = 1; j <= ncols(Rd); j++) { if (reduce(Rd[j], G) != 0) { isr = 0; } }",
          'print("@@ISRADICAL " + string(isr));',
          "list L = minAssGTZ(I);",
          'print("@@NPRIMES " + string(size(L)));',
          "poly ref = %s;" % sums[REF]]
    for i, nm in enumerate(TESTS):
        sc.append("poly d%d = %s - ref;" % (i, sums[nm]))
    sc += ["int k; ideal P; ideal E;",
           "for (k = 1; k <= size(L); k++) {",
           "  P = std(L[k]);",
           "  E = eliminate(P, %s);" % "*".join(n for n in vars_ if n.startswith('W')),
           '  print("@@PRIME " + string(k) + " dim " + string(dim(P)) + " wlocus " + string(E));',
           '  print("@@REFIN " + string(reduce(ref, P) == 0));']
    for i, nm in enumerate(TESTS):
        sc.append('  print("@@T %s " + string(reduce(d%d, P) == 0));' % (nm, i))
    sc += ["}", "quit;"]
    os.makedirs(a.workdir, exist_ok=True)
    path = os.path.join(a.workdir, "primdec_%s.sing" % tag)
    with open(path, 'w') as fh:
        fh.write("\n".join(sc) + "\n")
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True,
                           timeout=a.timeout, preexec_fn=limits(a.memkb))
    except subprocess.TimeoutExpired:
        print(tag, "TIMEOUT")
        return
    rec = {"colourset": a.colourset, "signs": a.signs, "char": a.char, "weights": wvars, "primes": []}
    cur = None
    for line in p.stdout.splitlines():
        if line.startswith("@@DIM"):
            rec["dim_gb"] = line[2:]
        elif line.startswith("@@ISRADICAL"):
            rec["radical"] = line.split()[1] == "1"
        elif line.startswith("@@NPRIMES"):
            rec["n_minimal_primes"] = int(line.split()[1])
        elif line.startswith("@@PRIME"):
            parts = line.split()
            cur = {"dim": int(parts[3]), "weight_locus": " ".join(parts[5:]), "B3_vanishes": None, "differences_vanish": {}}
            rec["primes"].append(cur)
        elif line.startswith("@@REFIN"):
            cur["B3_vanishes"] = line.split()[1] == "1"
        elif line.startswith("@@T "):
            _, nm, v = line.split()
            cur["differences_vanish"][nm] = v == "1"
    if p.stderr.strip() or "error" in p.stdout.lower():
        rec["singular_error"] = (p.stdout[-400:] + p.stderr[-400:])
    print(json.dumps(rec, indent=1))
    if a.json:
        old = json.load(open(a.json)) if os.path.exists(a.json) else []
        old.append(rec)
        with open(a.json, 'w') as fh:
            json.dump(old, fh, indent=1)


if __name__ == '__main__':
    main()
