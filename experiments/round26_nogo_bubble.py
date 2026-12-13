#!/usr/bin/env python3
"""Round 26, track `nogo`: the bubble (S^2-insertion) move on special polyhedra
and its local weight B(tau).

bubble(P, e, (o1,o2,o3)): replace a short segment of the triple edge e by a
"theta-sphere": e = k_a . (three parallel edges g, h, k_m from v1 to v2) . k_b,
three new bigons X = (g,-h), Y1 = (k_m,-g), Y2 = (k_m,-h).  The wings of e on
the occurrences o1, o2, o3 are rerouted along g, h, k_m respectively.  The
result P' is special, chi(P') = chi(P)+1, and P' = P u_gamma D^2 with gamma
null-homotopic, hence P' ~3 P v S^2 (homotopic attaching maps).

For a state sum (V, w, t[, E]) the local weight of the bubble is (Lemma 1 of
round-25-statesum: locality)

  B(a,b,c) = sum_{x,y,z} w(x) w(y) w(z) V(a,b,c,x,y,z)^2 [* E(a,b,c) E(a,x,y) E(b,x,z) E(c,y,z) / E(a,b,c)]

with the K4-colouring written in PAIRS order (01,02,03,12,13,23) and node 0
carrying the triad (a,b,c) of e.  (No twist factor: checked below, the bubble
changes no twistedness and its three bigons are untwisted.)

Checks performed by main():
  (1) P' is special (validated by Poly), chi increases by 1, integral homology
      changes by H2 + Z only;
  (2) twistedness of every old 2-cell is unchanged, the three new bigons are
      untwisted;
  (3) substitution identity  Z(P') = sum_c W_P(c) * B(c|e)  with random values
      modulo a large prime, for m = 2 (with and without E) and m = 3.
"""
from __future__ import annotations

import itertools
import random
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import (ABALONE, BING, Y7, Labels, Poly, all_moves)  # noqa: E402
from round25_statesum_equations import statesum_num, eval_terms  # noqa: E402


def move_bubble(P, e, order=None):
    """Insert a theta-sphere on edge e.  order: permutation of the three
    occurrences of e (o1 -> g, o2 -> h, o3 -> k_m)."""
    occs = list(P.occ[e])
    if order is not None:
        occs = [occs[i] for i in order]
    m = max(P.edges)
    ka, kb, g, h, km = m + 1, m + 2, m + 3, m + 4, m + 5
    via = {occs[0]: g, occs[1]: h, occs[2]: km}
    out = []
    for i, d in enumerate(P.disks):
        w = []
        for p, x in enumerate(d):
            if abs(x) != e:
                w.append(x)
                continue
            z = via[(i, p)]
            if x > 0:
                w.extend([ka, z, kb])
            else:
                w.extend([-kb, -z, -ka])
        out.append(tuple(w))
    out.extend([(g, -h), (km, -g), (km, -h)])
    return Poly(out), occs


def bubble_terms(lab, a, b, c):
    """Local weight of the bubble region of P' for wing colours (a,b,c): it
    replaces the edge weight E(a,b,c) of the cut segment of e (or 1 if no edge
    weights).  B(a,b,c) = (this) / E(a,b,c)."""
    terms = []
    for x, y, z in itertools.product(range(lab.m), repeat=3):
        col = (a, b, c, x, y, z)
        vs = [lab.V(col), lab.V(col), lab.W(x), lab.W(y), lab.W(z)]
        if lab.with_E:
            # new edges: k_a, k_b carry (a,b,c) (they replace e), g:(a,x,y), h:(b,x,z), k_m:(c,y,z)
            vs += [lab.E(a, b, c), lab.E(a, b, c), lab.E(a, x, y), lab.E(b, x, z), lab.E(c, y, z)]
        terms.append((1, vs))
    return terms


def check(P, lab, rng, p=1000003, trials=2):
    bad = 0
    n = 0
    for e in P.edges:
        for order in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            Pn, occs = move_bubble(P, e, order)
            assert Pn.euler == P.euler + 1
            h0, h1 = P.homology_Z(), Pn.homology_Z()
            assert h1["b1"] == h0["b1"] and h1["torsion_H1"] == h0["torsion_H1"] and h1["b2"] == h0["b2"] + 1
            tw0, tw1 = P.twisted(), Pn.twisted()
            assert tw1[:len(tw0)] == tw0 and tw1[len(tw0):] == [False, False, False], (tw0, tw1)
            for _ in range(trials):
                vals = [rng.randrange(1, p) for _ in range(lab.nvars)]
                for i in range(lab.m):
                    vals[lab.T(i)] = rng.choice([1, p - 1])
                wing = [o[0] for o in occs]

                def fn(col):
                    a, b, c = col[wing[0]], col[wing[1]], col[wing[2]]
                    return eval_terms(bubble_terms(lab, a, b, c), vals, p)
                ov_e = {e} if lab.with_E else set()
                zs = statesum_num(P, lab, vals, p, override=(set(), ov_e, fn))
                zn = statesum_num(Pn, lab, vals, p)
                n += 1
                if zs != zn:
                    bad += 1
    return n, bad


def main():
    rng = random.Random(26)
    pool = [Poly(ABALONE), Poly(BING)]
    for _ in range(4):
        P = rng.choice(pool)
        mv = rng.choice(all_moves(P, kinds=("T", "U")))
        pool.append(mv[1]())
    tot, totbad = 0, 0
    for lab in (Labels(2), Labels(2, with_E=True), Labels(3)):
        for P in pool:
            if len(P.disks) + 3 > (8 if lab.m == 2 else 6):
                continue
            n, bad = check(P, lab, rng)
            tot += n
            totbad += bad
            print(f"m={lab.m} E={lab.with_E} P(V={P.nv},F={len(P.disks)},tw={sum(P.twisted())}): "
                  f"{n} bubble instances, {bad} mismatches")
    # Y7: structural checks only (state sum with 11 cells is fine for m=2)
    P = Poly(Y7())
    lab = Labels(2)
    n, bad = check(P, lab, rng, trials=1)
    tot += n
    totbad += bad
    print(f"m=2 Y7: {n} bubble instances, {bad} mismatches")
    print("TOTAL bubble instances", tot, "mismatches", totbad)
    return totbad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
