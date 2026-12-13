#!/usr/bin/env python3
"""Round 25 kingtv: membership certificates  TV_F(P1) - TV_F(P2) = sum_i c_i g_i  (g_i generators of
King's ideal I_F^AC), produced with Singular's lift() and written as JSON for the independent checker
round25_kingtv_second.py certify.

  python3 round25_kingtv_cert.py <colourset> <out.json> [--ref NAME] [--char p] [--names N1,N2,...]

Polyhedra: Y7 (Fagan-McCammond AK(3) fake surface), the 19 acyclic special polyhedra with <= 2
vertices (results/round25_kingtv_small_polyhedra.json, names small<i>), King's L72, L83.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum, from_matveev, poly_to_singular
from round25_kingtv_pipeline import colourset
from round25_kingtv_data import FM_Y7, KING_L72, KING_L83
import round25_kingtv_second as second


def all_polys():
    d = {"Y7": FM_Y7, "L72": KING_L72, "L83": KING_L83}
    with open(os.path.join(HERE, '..', 'results', 'round25_kingtv_small_polyhedra.json')) as fh:
        small = json.load(fh)
    for i, e in enumerate(small):
        d["small%d" % i] = e["matveev"]
    ympath = os.path.join(HERE, '..', 'results', 'round25_kingtv_ym_surfaces.json')
    if os.path.exists(ympath):
        with open(ympath) as fh:
            ym = json.load(fh)
        for nm in ("Y3", "Y5", "Y9"):
            d[nm] = ym[nm]["matveev"]
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('out')
    ap.add_argument('--ref', default='small2')
    ap.add_argument('--char', type=int, default=0)
    ap.add_argument('--names', default=None)
    args = ap.parse_args()
    F = colourset(args.colourset)
    VT = VarTable(F)
    names = VT.names()
    gens = dedupe(king_ideal(VT))
    gstr = [poly_to_singular(g, names) for _, _, g in gens]
    polys = all_polys()
    targets = args.names.split(',') if args.names else [n for n in polys if n != args.ref]
    tv = {}
    for n in targets + [args.ref]:
        tv[n] = poly_to_singular(state_sum(from_matveev(polys[n]), VT), names)
    script = ["ring r = %d, (%s), dp;" % (args.char, ",".join(names)),
              "option(redSB);",
              "ideal I = " + ",\n".join(gstr) + ";",
              "ideal G = std(I);",
              "poly d; matrix T; int i;"]
    for n in targets:
        script.append("d = (%s) - (%s);" % (tv[n], tv[args.ref]))
        script.append('if (reduce(d, G) != 0) { print("CERT %s NONMEMBER"); } else {' % n)
        script.append('  T = lift(I, d); print("CERT %s BEGIN");' % n)
        script.append('  for (i = 1; i <= nrows(T); i++) { if (T[i,1] != 0) { print("C " + string(i-1) + " " + string(T[i,1])); } }')
        script.append('  print("CERT %s END"); }' % n)
    script.append("quit;")
    p = subprocess.run(["Singular", "-q", "--no-warn"], input="\n".join(script), capture_output=True,
                       text=True)
    out = p.stdout
    certs = []
    status = {}
    cur = None
    for line in out.splitlines():
        line = line.strip()
        m = re.match(r"CERT (\S+) (BEGIN|END|NONMEMBER)", line)
        if m:
            if m.group(2) == 'BEGIN':
                cur = [m.group(1), args.ref, []]
            elif m.group(2) == 'END':
                certs.append(cur)
                status[cur[0]] = 'member'
                cur = None
            else:
                status[m.group(1)] = 'NOT a member'
            continue
        if line.startswith("C ") and cur is not None:
            _, gi, cs = line.split(" ", 2)
            cur[2].append([int(gi), cs])
    # variable map first implementation -> second implementation names
    labels, inv = second.colourset(args.colourset)
    C = second.Canon(labels, inv)
    mp = {}
    for i, k in enumerate(VT.Wclasses):
        c01, c02, c03, c12, c13, c23 = [F.labels[j] for j in k]
        mp["W%d" % i] = C.canon((F.inv[c01], c02, F.inv[c12], F.inv[c23], c13, F.inv[c03]))
    cert = {"colourset": args.colourset, "char": args.char, "generators": gstr, "variable_map": mp,
            "polys": {n: polys[n] for n in targets + [args.ref]}, "certificates": certs,
            "status": status}
    with open(args.out, 'w') as fh:
        json.dump(cert, fh)
    for n in targets:
        print("%-10s - %s : %s" % (n, args.ref, status.get(n, 'NO OUTPUT')))
    if p.stderr.strip():
        print("Singular stderr:", p.stderr[:2000])


if __name__ == '__main__':
    main()
