#!/usr/bin/env python3
"""Round 25 kingtv: enumerate all special polyhedra with 1 or 2 true vertices (slot encodings),
keep the contractible ones (chi = 1, H1 = 0, pi_1 trivial checked later with GAP), record
twistedness, and pick isomorphism-class representatives by a canonical form.

Output: results/round25_kingtv_small_polyhedra.json (Matveev codes + data).
Run: python3 experiments/round25_kingtv_enum.py
"""
import itertools
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round25_kingtv_core import Poly, PolyError, SLOTS


def matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for i in range(1, len(items)):
        b = items[i]
        rest = items[1:i] + items[i + 1:]
        for m in matchings(rest):
            yield [(a, b)] + m


def canonical(P):
    """canonical form of a slot encoding under vertex relabelling and slot permutations
    (brute force: small V only)."""
    V = P.V
    best = None
    for vperm in itertools.permutations(range(V)):
        for sps in itertools.product(itertools.permutations(SLOTS), repeat=V):
            # new half-edge index of old h: 4*vperm[v] + sps[v][s]
            def nh(h):
                return 4 * vperm[h // 4] + sps[h // 4][h % 4]
            partner = [None] * (4 * V)
            perm = [None] * (4 * V)
            for h in range(4 * V):
                v = h // 4
                h2 = P.partner[h]
                v2 = h2 // 4
                partner[nh(h)] = nh(h2)
                perm[nh(h)] = tuple(sorted((sps[v][a], sps[v2][b]) for a, b in P.perm[h].items()))
            key = tuple((partner[h], perm[h]) for h in range(4 * V))
            if best is None or key < best:
                best = key
    return best


def enumerate_V(V):
    hs = list(range(4 * V))
    found = {}
    for m in matchings(hs):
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
            F = len(P.faces())
            if F - V != 1:
                continue
            H = P.homology()
            if H['H1_rank'] != 0 or H['H1_torsion']:
                continue
            key = canonical(P)
            if key not in found:
                found[key] = P
    return list(found.values())


def main():
    out = []
    for V in (1, 2):
        Ps = enumerate_V(V)
        for P in Ps:
            tw = P.twisted()
            g, rels = P.presentation()
            out.append({"V": V, "faces": len(P.faces()), "twisted": tw, "n_twisted": sum(tw),
                        "matveev": P.matveev_code(), "face_lengths": [len(f) for f in P.faces()],
                        "presentation": {"gens": g, "rels": rels}})
        print("V=%d: %d acyclic (chi=1, H1=0) special polyhedra up to isomorphism" % (V, len(Ps)))
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results',
                        'round25_kingtv_small_polyhedra.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1)
    for d in out:
        print(d["V"], d["face_lengths"], "twisted:", d["n_twisted"], d["presentation"])


if __name__ == '__main__':
    main()
