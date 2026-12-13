#!/usr/bin/env python3
"""Round 25 kingtv: is a weight-specialised CRT component of King's quotient REDUCED?

For colour set F, twist signs eps and integer weights c (all weights fixed), the algebra
    A = k[W] / (I_F^AC + (t - eps) + (w - c)),   k = F_p,
is a quotient of King's ring R/I_F^AC.  If A is zero-dimensional we compute
    vdim(A)                    (k-dimension, counted with multiplicity),
    vdim(A_red)                (= number of points over the algebraic closure, k perfect),
where rad(I) = I + (squarefree parts of univariate elements u_i in I, one per variable)
(Seidenberg's lemma; the u_i come from Singular's finduni on a standard basis).
A is reduced iff the two numbers agree.  If A has positive dimension (or some weights are left
free with 'x', i.e. a weight-free component), rad(I) is computed with primdec.lib's radical and A is
reduced iff every element of rad(I) reduces to 0 modulo a standard basis of I.  For a few polyhedra P we also test whether
TV(P) - TV(B^3) is 0 in A, and whether it is 0 in A_red (i.e. whether a difference is
seen by a k-bar point = a NUMERICAL solution of King's equations, or only by nilpotents).

  python3 round25_kingtv_reduced.py <colourset> <signs> <weights> [--char p] [--timeout s]
          [--workdir dir] [--json out.json]
"""
import argparse
import json
import os
import resource
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum, poly_to_singular
from round25_kingtv_pipeline import colourset
from round25_kingtv_eval import load_polys

REF = "V2_2_thick"
TESTS = ["Y7_AK3_FM", "Y5_AK2_FM", "Y9_AK4_FM", "V2_15_tw3", "C2_H1_2_tw0", "C2_H1_2_tw1", "C2_H1_2x2_tw0",
         "C2_H1_3_tw0", "C1_H1_4_tw0", "C1_H1_5_tw0", "C2_H1_6_tw1", "C2_H1_7_tw0",
         "L72_King", "L83_King"]


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('signs')
    ap.add_argument('weights')
    ap.add_argument('--char', type=int, default=32003)
    ap.add_argument('--timeout', type=int, default=3000)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--workdir', default='/tmp/claude-0/s/481689775154/scratchpad/kingtv/red')
    ap.add_argument('--json', default=None)
    a = ap.parse_args()
    F = colourset(a.colourset)
    VT = VarTable(F, Wclasses=F.all_classes())
    assert len(a.signs) == len(VT.worbs)
    vals = a.weights.split(',')
    assert len(vals) == len(VT.worbs)
    fixed = {}
    for o, sg, v in zip(VT.worbs, a.signs, vals):
        fixed[VT.tidx[o]] = 1 if sg == '+' else -1
        if v != 'x':                      # 'x' leaves the weight free (weight-free component)
            fixed[VT.widx[o]] = int(v)
    names = VT.names()
    gens = dedupe(king_ideal(VT, zero_classes=frozenset(), one_classes=frozenset(), fixed=fixed))
    gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
    freew = {names[VT.widx[o]] for o, v in zip(VT.worbs, vals) if v == 'x'}
    Wnames = [n for n in names if n.startswith('W') or n in freew]
    polys = dict(load_polys())
    sums = {}
    for nm in [REF] + TESTS:
        TV = state_sum(polys[nm], VT, zero_classes=frozenset(), one_classes=frozenset(), fixed=fixed)
        s = poly_to_singular(TV, names)
        toks = [tok.split('^')[0] for tok in s.replace('*', ' ').replace('+', ' ').replace('-', ' ').split()
                if tok and tok[0].isalpha()]
        assert all(tok in Wnames for tok in toks), "unsubstituted weight/twist variable"
        sums[nm] = s
    tag = "%s_%s_w%s_c%d" % (a.colourset, a.signs.replace('+', 'p').replace('-', 'm'), a.weights.replace(',', '_'), a.char)
    sc = ['LIB "primdec.lib";',
          "ring r = %d, (%s), dp;" % (a.char, ",".join(Wnames)),
          "option(redSB);",
          "ideal I = " + ",\n".join(gstr) + ";",
          "ideal G = std(I);",
          'print("@@DIM " + string(dim(G)));',
          "if (dim(G) == 0) {",
          '  print("@@VDIM " + string(vdim(G)));',
          "  ideal U = finduni(G);",
          "  ideal S; int i;",
          "  for (i = 1; i <= ncols(U); i++) { S[i] = sqrfree(U[i], 3); }",
          "  ideal Rd = std(G + S);",
          '  print("@@VDIMRED " + string(vdim(Rd)));',
          "} else {",
          "  ideal Rd = std(radical(I));",
          "  int isr = 1; int j;",
          "  for (j = 1; j <= ncols(Rd); j++) { if (reduce(Rd[j], G) != 0) { isr = 0; } }",
          '  print("@@ISRADICAL " + string(isr));',
          "}",
          "poly ref = %s;" % sums[REF],
          'print("@@REFG " + string(reduce(ref, G) == 0) + " REFRAD " + string(reduce(ref, Rd) == 0));']
    for nm in TESTS:
        sc.append("poly p = %s;" % sums[nm])
        sc.append('print("@@T %s " + string(reduce(p - ref, G) == 0) + " " + string(reduce(p - ref, Rd) == 0)); kill p;' % nm)
    sc.append("quit;")
    os.makedirs(a.workdir, exist_ok=True)
    path = os.path.join(a.workdir, "red_%s.sing" % tag)
    with open(path, 'w') as fh:
        fh.write("\n".join(sc) + "\n")
    t0 = time.time()
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True,
                           timeout=a.timeout, preexec_fn=limits(a.memkb))
    except subprocess.TimeoutExpired:
        print(tag, "TIMEOUT", a.timeout)
        return
    rec = {"colourset": a.colourset, "signs": a.signs, "weights": a.weights, "char": a.char,
           "seconds": round(time.time() - t0, 1), "tests": {}}
    for line in p.stdout.splitlines():
        if line.startswith("@@DIM "):
            rec["dim_W"] = int(line.split()[1])
        elif line.startswith("@@VDIM "):
            rec["vdim"] = int(line.split()[1])
        elif line.startswith("@@VDIMRED "):
            rec["vdim_reduced"] = int(line.split()[1])
        elif line.startswith("@@ISRADICAL "):
            rec["reduced"] = line.split()[1] == "1"
        elif line.startswith("@@REFG"):
            parts = line.split()
            rec["TV_B3_is_zero"] = parts[1] == "1"
            rec["TV_B3_is_nilpotent"] = parts[3] == "1"
        elif line.startswith("@@T "):
            _, nm, g, r = line.split()
            rec["tests"][nm] = {"equal_B3": g == "1", "equal_B3_mod_nilradical": r == "1"}
    if p.stderr.strip() or "error" in p.stdout.lower():
        rec["singular_error"] = (p.stdout[-400:] + p.stderr[-400:])
    if "vdim" in rec and "vdim_reduced" in rec:
        rec["reduced"] = rec["vdim"] == rec["vdim_reduced"]
    print(json.dumps(rec))
    if a.json:
        old = []
        if os.path.exists(a.json):
            old = json.load(open(a.json))
        old.append(rec)
        with open(a.json, 'w') as fh:
            json.dump(old, fh, indent=1)


if __name__ == '__main__':
    main()
