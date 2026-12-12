#!/usr/bin/env python3
"""Round 24, track `deformation`: the non-cocommutative k^G contraction with
larger groups (supplement to round24_deformation_invariants.py).

For the Hopf algebra k^G (functions on a finite group G; commutative, not
cocommutative for G nonabelian) the Kuperberg-style contraction of a
presentation needs an order of the occurrences of each generator.  We show:
  (a) the value depends on the chosen orders (so it is not a function of the
      presentation): computed on Q8 = <x,y | xyxY, yxyX> with G = A5 (values 256
      and 76).  On AK(3), AK(2) and <x,y|x,y> every order tried gives 1 (for a
      solvable G this is forced: see the report, Proposition 9(b));
  (b) with reading order it is #Hom(P*_read, G), a function of the exponent-sum
      matrix (and of the order of the relators); it is not invariant under the
      multiplication move or under permuting relators;
  (c) for every order it equals 1 on <x,y | x, y>.

Usage: nice -n 10 python3 experiments/round24_deformation_kg.py results/round24_deformation_kg.json
"""
import json
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import round24_deformation_invariants as M  # noqa: E402


def random_orders(P, rng):
    occ = M.occurrences(P)
    orders = {}
    for i, lst in occ.items():
        perm = list(range(len(lst)))
        rng.shuffle(perm)
        orders[i] = perm
    return orders


def main(argv):
    out = argv[1] if len(argv) > 1 else None
    rng = random.Random(24)
    SL23 = M.group_SL2(3)
    A5 = M.group_A5_perm()
    res = {"seed": 24, "groups": {SL23.name: 24, A5.name: 60, "S4 (perm matrices)": 24}}

    S4 = M.MatGroup("S4 (perm matrices)", [[[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
                                           [[0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]])
    assert len(S4.elements) == 24
    # (a) order dependence
    dep = {}
    cases = [("trivial", M.TRIV2, (SL23, A5), 12), ("AK(2)", M.AK2, (SL23, A5), 12),
             ("AK(3)", M.AK3, (SL23, A5), 12), ("AK(3)", M.AK3, (A5,), 100), ("Q8", M.Q_Q8, (A5,), 40)]
    for nm, P, groups, ntr in cases:
        for G in groups:
            vals = {"reading": M.ordered_dual_count(P, G), "random_orders_tried": ntr,
                    "H=#Hom(pi,G)": M.hom_count(P, G)}
            seen = {}
            for t in range(ntr):
                v = M.ordered_dual_count(P, G, random_orders(P, rng))
                seen[v] = seen.get(v, 0) + 1
            vals["random_orders_value_counts"] = {str(k): c for k, c in sorted(seen.items())}
            dep[f"{nm} / {G.name} / {ntr} orders"] = vals
    res["order_dependence"] = dep

    # (b) reading-order version under single moves, starting from presentations of nontrivial groups
    starts = {"Q8": (M.Q_Q8, SL23), "2T": (M.Q_2T, SL23),
              "Z/3*Z/3 <x,y|x^3,y^3>": (M.pres(2, [M.parse("xxx"), M.parse("yyy")]), SL23),
              "<x,y|x^2 y^3, x^3 y^5> (trivial group)": (M.pres(2, [M.parse("xxyyy"), M.parse("xxxyyyyy")]), SL23),
              # found by a random search (seed 5) over short rank-2 presentations:
              "<x,y|xyyxY, yyy>": (M.pres(2, [M.parse("xyyxY"), M.parse("yyy")]), S4),
              "<x,y|yXXXYX, xYYYYx>": (M.pres(2, [M.parse("yXXXYX"), M.parse("xYYYYx")]), S4),
              "<x,y|xyxYX, xx>": (M.pres(2, [M.parse("xyxYX"), M.parse("xx")]), S4),
              "<x,y|XX, YXXXYY>": (M.pres(2, [M.parse("XX"), M.parse("YXXXYY")]), S4)}
    moves = []
    for nm, (P, G) in starts.items():
        base = M.ordered_dual_count(P, G)
        rows = {"group": G.name, "base": base}
        Pm = M.mv_multiply(P, 0, 1, (), 1)
        rows["r0 -> r0 r1"] = M.ordered_dual_count(Pm, G)
        Pm2 = M.mv_multiply(P, 0, 1, (1,), 1)
        rows["r0 -> r0 x r1 X"] = M.ordered_dual_count(Pm2, G)
        Pp = M.mv_perm_rels(P, [1, 0])
        rows["swap relators"] = M.ordered_dual_count(Pp, G)
        rows["H = #Hom(pi,G) before / after r0 -> r0 r1 (invariant)"] = [M.hom_count(P, G), M.hom_count(Pm, G)]
        moves.append({"start": nm, "presentation": [M.show(r) for r in P[1]], "K_read": rows})
    res["reading_order_moves"] = moves
    js = json.dumps(res, indent=1)
    if out:
        open(out, "w").write(js + "\n")
    print(js)


if __name__ == "__main__":
    main(sys.argv)
