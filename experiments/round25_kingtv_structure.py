#!/usr/bin/env python3
"""Round 25 kingtv: structure of King's quotient at generic weights.

For a colour set and a sign pattern t = eps (Proposition A of the report), build the component
ideal I_{F,eps} in Q(w)[W]  (the weights w(x) become field parameters) and let Singular report
  dim, vdim (= number of points with multiplicity), vdim of the radical, number of minimal primes,
and, if the component is zero-dimensional, the value of every test polyhedron's state sum at
every point is implicit in the normal forms (also printed, grouped).

  python3 round25_kingtv_structure.py <colourset> <signs> [--char p] [--timeout s]

e.g.  python3 round25_kingtv_structure.py triv2 ++
"""
import argparse
import os
import resource
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum, poly_to_singular
from round25_kingtv_pipeline import colourset
from round25_kingtv_eval import load_polys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('signs')
    ap.add_argument('--char', type=int, default=0)
    ap.add_argument('--timeout', type=int, default=1800)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--nopolys', action='store_true')
    args = ap.parse_args()
    F = colourset(args.colourset)
    VT = VarTable(F)
    assert len(args.signs) == len(VT.worbs)
    fixed = {VT.tidx[o]: (1 if s == '+' else -1) for o, s in zip(VT.worbs, args.signs)}
    names = VT.names()
    Wn = [n for n in names if n.startswith('W')]
    wn = [n for n in names if n.startswith('w')]
    gens = dedupe(king_ideal(VT, fixed=fixed))
    gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
    lines = ['LIB "primdec.lib";',
             "ring P = (%d,%s), (%s), dp;" % (args.char, ",".join(wn), ",".join(Wn)),
             "ideal I = " + ",\n".join(gstr) + ";",
             "ideal G = std(I);",
             'print("dim " + string(dim(G)) + "  vdim " + string(vdim(G)));',
             "ideal RI = radical(I); ideal GR = std(RI);",
             'print("vdim(radical) " + string(vdim(GR)) + "  #minimal primes " + string(size(minAssGTZ(I))));']
    if not args.nopolys:
        for nm, P in load_polys():
            TV = state_sum(P, VT, fixed=fixed)
            lines.append("poly p = %s;" % poly_to_singular(TV, names))
            lines.append('print("@@%s"); print(reduce(p, G)); kill p;' % nm)
    lines.append("quit;")
    path = "/tmp/claude-0/s/481689775154/scratchpad/kingtv/adm/struct_%s_%s.sing" % (
        args.colourset, args.signs.replace('+', 'p').replace('-', 'm'))
    if not os.path.isdir(os.path.dirname(path)):
        path = os.path.join(os.getcwd(), os.path.basename(path))
    with open(path, 'w') as fh:
        fh.write("\n".join(lines) + "\n")

    def lim():
        resource.setrlimit(resource.RLIMIT_AS, (args.memkb * 1024, args.memkb * 1024))
        os.nice(10)
    p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True,
                       timeout=args.timeout, preexec_fn=lim)
    groups = {}
    cur = None
    for line in p.stdout.splitlines():
        if line.startswith("@@"):
            cur = line[2:]
            continue
        if cur is not None:
            groups.setdefault(line.strip(), []).append(cur)
            cur = None
        else:
            print(line)
    for val, nms in groups.items():
        print("NF =", val[:200])
        print("     ", ", ".join(nms))
    if p.stderr.strip():
        print(p.stderr[-800:])


if __name__ == '__main__':
    main()
