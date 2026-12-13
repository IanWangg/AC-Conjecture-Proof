#!/usr/bin/env python3
"""Round 25 kingtv: fundamental groups of the test polyhedra with GAP.

  python3 round25_kingtv_gap.py <out.g>  &&  gap -q <out.g>

Writes a GAP script that prints Size(pi_1) (coset enumeration) for Y7, Y3, Y5 and the 19 acyclic
special polyhedra with <= 2 vertices, and the TzGoGo-simplified presentation of Y3, Y5, Y7, Y9
(coset enumeration for Y9 = AK(4) is not attempted).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import from_matveev
from round25_kingtv_data import FM_Y7


def word(r):
    if not r:
        return 'One(F)'
    return '*'.join(('F.%d' % x) if x > 0 else ('F.%d^-1' % -x) for x in r)


def main(out):
    with open(os.path.join(HERE, '..', 'results', 'round25_kingtv_small_polyhedra.json')) as fh:
        small = json.load(fh)
    with open(os.path.join(HERE, '..', 'results', 'round25_kingtv_ym_surfaces.json')) as fh:
        ym = json.load(fh)
    items = [("Y7", FM_Y7, True), ("Y3", ym["Y3"]["matveev"], True), ("Y5", ym["Y5"]["matveev"], True),
             ("Y9", ym["Y9"]["matveev"], False)]
    items += [("small%d" % i, d["matveev"], True) for i, d in enumerate(small)]
    lines = []
    for nm, code, size in items:
        g, rels = from_matveev(code).presentation()
        s = 'F := FreeGroup(%d);; G := F / [%s];; ' % (g, ','.join(word(r) for r in rels))
        if size:
            s += 'Print("%s |pi1| = ", Size(G), "\\n");' % nm
        if nm.startswith("Y"):
            s += ' P := PresentationFpGroup(G);; TzGoGo(P);; Print("%s simplified:\\n"); TzPrint(P);' % nm
        lines.append(s)
    with open(out, 'w') as fh:
        fh.write("\n".join(lines) + "\nQUIT;\n")


if __name__ == '__main__':
    main(sys.argv[1])
