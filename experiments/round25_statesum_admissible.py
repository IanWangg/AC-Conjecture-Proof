#!/usr/bin/env python3
"""Round 25 `statesum`: move ideals under an admissibility ansatz (King's
'simplifying assumption'): V vanishes on K4-colourings with an inadmissible
triad.  Writes ring, ideal and test state sums to Singular files.

usage: round25_statesum_admissible.py m NAME triples out_prefix [char]
  triples: comma list of sorted admissible triads, e.g. 000,011,022,122,222
"""
import sys
from collections import defaultdict
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import PAIRS, Labels, Poly, statesum_poly
from round25_statesum_equations import equations
from round25_statesum_singular import fmt
from round25_statesum_tvpoly import test_polyhedra

NODES = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)]


def admissible_orbits(lab, A):
    ok = set()
    for k, c in enumerate(lab.orbits):
        if all(tuple(sorted(c[i] for i in nd)) in A for nd in NODES):
            ok.add(k)
    return ok


def reduce_poly(pl, lab, okV):
    out = {}
    for ex, c in pl.items():
        if any(ex[k] and k not in okV for k in range(lab.nV)):
            continue
        out[ex] = c
    return out


def build(m, A, kinds=("T", "U")):
    lab = Labels(m)
    okV = admissible_orbits(lab, A)
    seen = set()
    polys = []
    for lhs, rhs, tag in equations(lab, kinds):
        acc = defaultdict(int)
        for sign, terms in ((1, lhs), (-1, rhs)):
            for coef, vs in terms:
                ex = [0] * lab.nvars
                for v in vs:
                    ex[v] += 1
                for i in range(m):
                    ex[lab.T(i)] %= 2
                acc[tuple(ex)] += sign * coef
        pl = reduce_poly({k: v for k, v in acc.items() if v}, lab, okV)
        if not pl:
            continue
        key = tuple(sorted(pl.items()))
        neg = tuple(sorted((k, -v) for k, v in pl.items()))
        if key in seen or neg in seen:
            continue
        seen.add(key)
        polys.append(pl)
    return lab, okV, polys


if __name__ == "__main__":
    m = int(sys.argv[1]); name = sys.argv[2]
    A = set(tuple(int(ch) for ch in t) for t in sys.argv[3].split(","))
    pre = sys.argv[4]
    ch = sys.argv[5] if len(sys.argv) > 5 else "0"
    lab, okV, polys = build(m, A)
    used = sorted(set(i for pl in polys for ex in pl for i, e in enumerate(ex) if e)
                  | {lab.W(i) for i in range(m)} | {lab.T(i) for i in range(m)})
    names = lab.names
    with open(pre + "_ring.sing", "w") as f:
        f.write(f"ring r = {ch},({','.join(names[i] for i in used)}),dp;\n")
    with open(pre + "_ideal.sing", "w") as f:
        f.write("ideal I = \n" + ",\n".join(fmt(pl, names) for pl in polys)
                + ",\n" + ",\n".join(f"t{i}^2-1" for i in range(m)) + ";\n")
    with open(pre + "_tv.sing", "w") as f:
        tvn = []
        for nm, d in test_polyhedra():
            pl = reduce_poly(statesum_poly(Poly(d), lab), lab, okV)
            v = "TV_" + nm.replace(".", "_")
            tvn.append(v)
            f.write(f"poly {v} = {fmt(pl, names) if pl else '0'};\n")
        f.write("list TVNAMES = " + ",".join(f'"{n}"' for n in tvn) + ";\n")
        f.write("list TVS = " + ",".join(tvn) + ";\n")
    print(name, "admissible V orbits:", len(okV), "generators:", len(polys), "vars:", len(used))
