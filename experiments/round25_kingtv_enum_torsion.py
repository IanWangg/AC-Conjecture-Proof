#!/usr/bin/env python3
"""Round 25 kingtv: control polyhedra.  Enumerate special polyhedra with 1 or 2 true vertices and
chi = 1 whose H1 is finite and nonzero (rational homology spheres / "fake" ones), keep one
isomorphism-class representative per (H1, number of twisted 2-cells), and store them.  They are
used to see which homological information King's quotients detect.

Run: python3 experiments/round25_kingtv_enum_torsion.py   (about 3 minutes)
Output: results/round25_kingtv_torsion_polyhedra.json
"""
import itertools
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round25_kingtv_core import Poly, PolyError, SLOTS
from round25_kingtv_enum import matchings, canonical


def main():
    out = {}
    for V in (1, 2):
        halves = list(range(4 * V))
        seen = set()
        for m in matchings(halves):
            partner = [None] * (4 * V)
            for a, b in m:
                partner[a], partner[b] = b, a
            for sig in itertools.product(itertools.permutations(range(3)), repeat=len(m)):
                perm = [None] * (4 * V)
                for (a, b), sg in zip(m, sig):
                    oa = [x for x in SLOTS if x != a % 4]
                    ob = [x for x in SLOTS if x != b % 4]
                    pa = {oa[i]: ob[sg[i]] for i in range(3)}
                    perm[a] = pa
                    perm[b] = {y: x for x, y in pa.items()}
                P = Poly(V, partner, perm)
                try:
                    P.validate()
                except PolyError:
                    continue
                if len(P.faces()) - V != 1:
                    continue
                H = P.homology()
                if H['H1_rank'] != 0 or not H['H1_torsion']:
                    continue
                ntw = sum(P.twisted())
                key = (tuple(H['H1_torsion']), ntw)
                if key in out:
                    continue
                ck = canonical(P)
                if ck in seen:
                    continue
                seen.add(ck)
                out[key] = {"V": V, "H1_torsion": H['H1_torsion'], "n_twisted": ntw,
                            "matveev": P.matveev_code()}
    res = [out[k] for k in sorted(out)]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results',
                        'round25_kingtv_torsion_polyhedra.json')
    with open(path, 'w') as fh:
        json.dump(res, fh, indent=1)
    for d in res:
        print(d["V"], "H1 torsion", d["H1_torsion"], "twisted", d["n_twisted"])


if __name__ == '__main__':
    main()
