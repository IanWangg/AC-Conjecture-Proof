#!/usr/bin/env python3
"""Round 25 `statesum`: write the move ideals as Singular input.

usage: round25_statesum_singular.py m char kinds out.sing [--E] [--not]
kinds: comma list from T,U,T1,Lt.  Produces ideal generators (deduplicated)
plus t_i^2-1, and defines the ideal I in a ring with dp ordering."""
import sys
from collections import defaultdict
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import Labels
from round25_statesum_equations import equations


def poly_of(lhs, rhs, lab, modt=True):
    acc = defaultdict(int)
    for sign, terms in ((1, lhs), (-1, rhs)):
        for coef, vs in terms:
            ex = [0] * lab.nvars
            for v in vs:
                ex[v] += 1
            if modt and lab.with_t:
                for i in range(lab.m):
                    ex[lab.T(i)] %= 2
            acc[tuple(ex)] += sign * coef
    return {k: v for k, v in acc.items() if v != 0}


def fmt(poly, names):
    parts = []
    for ex, c in sorted(poly.items()):
        mon = "*".join(f"{names[i]}^{e}" if e > 1 else names[i] for i, e in enumerate(ex) if e)
        parts.append(f"({c})" + ("*" + mon if mon else ""))
    return "+".join(parts) if parts else "0"


def build(m, kinds, with_E=False, with_t=True):
    lab = Labels(m, with_E=with_E, with_t=with_t)
    seen = set()
    polys = []
    for lhs, rhs, tag in equations(lab, kinds):
        pl = poly_of(lhs, rhs, lab)
        if not pl:
            continue
        key = tuple(sorted(pl.items()))
        neg = tuple(sorted((k, -v) for k, v in pl.items()))
        if key in seen or neg in seen:
            continue
        seen.add(key)
        polys.append((tag[0], pl))
    return lab, polys


if __name__ == "__main__":
    m = int(sys.argv[1]); ch = int(sys.argv[2]); kinds = sys.argv[3].split(","); out = sys.argv[4]
    with_E = "--E" in sys.argv
    with_t = "--not" not in sys.argv
    lab, polys = build(m, kinds, with_E, with_t)
    names = lab.names
    with open(out, "w") as f:
        f.write(f"ring r = {ch},({','.join(names)}),dp;\n")
        f.write("option(redSB);\n")
        f.write("ideal I = \n")
        gens = [fmt(p, names) for _, p in polys]
        if with_t:
            gens += [f"t{i}^2-1" for i in range(m)]
        f.write(",\n".join(gens) + ";\n")
    print(f"{len(polys)} generators (+{m if with_t else 0} t-relations), {lab.nvars} variables -> {out}")
