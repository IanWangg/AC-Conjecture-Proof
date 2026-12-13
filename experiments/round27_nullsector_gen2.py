#!/usr/bin/env python3
"""Round 27 `nullsector`: King's ideal I_F^AC with the twist variables t KEPT as variables (no CRT
substitution t := eps), for characteristic 2, where t^2 - 1 = (t - 1)^2 and Proposition A (CRT over
t-signs) is not available.  Weights may be fixed (Lemma-H charts, e.g. --wvals 1,x,x).

Writes the same Singular library format as experiments/round26_nilpotent_gen.py (whose generators,
state sums and test polyhedra are reused unchanged; only the t-substitution is dropped):

    ring r = <char>, (W0,...,w..,t..), dp;  ideal I = ...;  poly TV_<name> = ...;  string ALLNAMES

usage: python3 -B experiments/round27_nullsector_gen2.py <colourset> <out.sing> [--char p] [--wvals 1,x,x]
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum, poly_to_singular, from_matveev  # noqa: E402
from round25_kingtv_pipeline import colourset  # noqa: E402
from round25_kingtv_eval import load_polys  # noqa: E402
from round26_nilpotent_gen import POINCARE, sname  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('out')
    ap.add_argument('--char', type=int, default=2)
    ap.add_argument('--wvals', default=None)
    a = ap.parse_args()
    F = colourset(a.colourset)
    VT = VarTable(F, Wclasses=F.all_classes())
    fixed = {}
    if a.wvals:
        vals = a.wvals.split(',')
        assert len(vals) == len(VT.worbs)
        for o, v in zip(VT.worbs, vals):
            if v != 'x':
                fixed[VT.widx[o]] = int(v)
    names = VT.names()
    polys = load_polys()
    polys.append((POINCARE[0], from_matveev(POINCARE[1])))
    gens = dedupe(king_ideal(VT, fixed=fixed))
    kinds = {}
    for k, _, _ in gens:
        kinds[k] = kinds.get(k, 0) + 1
    gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
    sums = {nm: poly_to_singular(state_sum(P, VT, fixed=fixed), names) for nm, P in polys}
    vars_ = [n for i, n in enumerate(names) if i not in fixed]
    lines = ["// King ideal, colourset %s, t FREE (t^2-1 among the generators), weights %s, char %d; kinds %s" % (
        a.colourset, a.wvals or "free", a.char, kinds)]
    for i, k in enumerate(VT.Wclasses):
        lines.append("//   W%d = %s" % (i, F.class_name(k)))
    lines.append("ring r = %d, (%s), dp;" % (a.char, ",".join(vars_)))
    lines.append("ideal I = " + ",\n".join(gstr) + ";")
    for nm, s in sums.items():
        lines.append("poly %s = %s;" % (sname(nm), s))
    lines.append('string ALLNAMES = "%s";' % ",".join(sname(nm) for nm in sums))
    with open(a.out, 'w') as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote %s: %d variables, %d generators (%s), %d state sums" % (a.out, len(vars_), len(gstr), kinds,
                                                                          len(sums)))


if __name__ == '__main__':
    main()
