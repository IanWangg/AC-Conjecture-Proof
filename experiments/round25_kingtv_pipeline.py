#!/usr/bin/env python3
"""Round 25 kingtv: King's ideal 3-deformation invariant tv_F(P) = TV_F(P) + I_F^AC.

Usage:
  python3 round25_kingtv_pipeline.py <colourset> <outdir> [--char p] [--simplify spec]

colourset names:
  triv1      F={0}
  triv2      F={0,1}, trivial involution
  inv2       F={+,-} with the swap involution (written 1,-1)
  triv3      F={0,1,2}, trivial involution
  inv3       F={-1,0,1}, -(1) = -1
Writes <outdir>/ideal_<name>.sing (generators), runs Singular std(), stores the Groebner basis,
computes TV_F for the polyhedra in POLYS and their normal forms, and writes a JSON summary.
"""
import argparse
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round25_kingtv_core import (ColourSet, VarTable, king_ideal, dedupe, state_sum, from_matveev,
                                 poly_to_singular)


def colourset(name):
    if name == 'triv1':
        return ColourSet([0])
    if name == 'triv2':
        return ColourSet([0, 1])
    if name == 'inv2':
        return ColourSet([1, -1], {1: -1, -1: 1})
    if name == 'triv3':
        return ColourSet([0, 1, 2])
    if name == 'inv3':
        return ColourSet([-1, 0, 1], {-1: 1, 0: 0, 1: -1})
    if name == 'triv4':
        return ColourSet([0, 1, 2, 3])
    if name == 'inv4':
        return ColourSet([-1, 0, 1, 2], {-1: 1, 1: -1, 0: 0, 2: 2})
    raise ValueError(name)


def write_ideal(F, VT, path, char=0, ordering='dp'):
    gens = dedupe(king_ideal(VT))
    names = VT.names()
    lines = ["// King ideal I_F^AC, colours %s, involution %s" % (F.labels, F.inv),
             "// W classes (canonical keys -> King symbol):"]
    for i, k in enumerate(VT.Wclasses):
        lines.append("//   W%d = %s" % (i, F.class_name(k)))
    lines.append("ring r = %d, (%s), %s;" % (char, ",".join(names), ordering))
    gstr = sorted({poly_to_singular(g, names) for _, _, g in gens})
    lines.append("ideal I = " + ",\n ".join(gstr) + ";")
    with open(path, 'w') as fh:
        fh.write("\n".join(lines) + "\n")
    return len(gstr), names


def run_singular(script, timeout=None):
    t0 = time.time()
    p = subprocess.run(["Singular", "-q", "--no-warn"], input=script, capture_output=True, text=True,
                       timeout=timeout)
    return p.stdout, p.stderr, time.time() - t0


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('outdir')
    ap.add_argument('--char', type=int, default=0)
    args = ap.parse_args()
    F = colourset(args.colourset)
    VT = VarTable(F)
    os.makedirs(args.outdir, exist_ok=True)
    ipath = os.path.join(args.outdir, 'ideal_%s_c%d.sing' % (args.colourset, args.char))
    ngen, names = write_ideal(F, VT, ipath, char=args.char)
    print("variables:", len(names), "distinct generators:", ngen)
