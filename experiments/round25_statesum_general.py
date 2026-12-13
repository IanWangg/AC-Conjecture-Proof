#!/usr/bin/env python3
"""Round 25 `statesum`: two-label model with an INDEPENDENT twisted-cell
weight u (instead of u = w*t with t^2 = 1), no invertibility assumed.

Local equations used (a subset of all sufficient local equations, so the
ideal is smaller and membership statements are stronger):
  (T)      as in round25_statesum_equations (no twist data involved);
  (U-gen)  for every boundary colouring (a..f) of the vertex and every
           twistedness pattern s in {0,1}^6 of the six sheets, assuming the
           six sheets lie on six different 2-cells (each sheet flips):
             V(abc;fed) * prod_i W_{s_i}(c_i)
               = sum_x u(x) V(bfa;xdc) V(efa;xcd) * prod_i W_{1-s_i}(c_i),
           where W_0 = w (untwisted weight), W_1 = u (twisted weight).
State sums: twisted 2-cells weighted by u, untwisted by w.

With --full, (U-gen) is replaced by the complete system over all partitions
of the six sheets into 2-cells (u_equations_full); WITHOUT --full the system
covers only the case of six distinct 2-cells, which is NOT sufficient for
invariance (e.g. the abalone's vertex has its six sheets on two 2-cells).

With --E, edge weights E (no invertibility) are included as well.

usage: round25_statesum_general.py OUTDIR [--full] [--E]
writes OUTDIR/gen2_{q,z}.sing (ring + ideal I), OUTDIR/gen2_tv.sing and
OUTDIR/rungen_{q,z}.sing.
"""
import itertools
import os
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import Labels, Poly  # noqa: E402
from round25_statesum_equations import equations, fs, k4col  # noqa: E402
from round25_statesum_singular import fmt, poly_of  # noqa: E402
from round25_statesum_tvpoly import test_polyhedra  # noqa: E402


def u_equations(lab):
    """Variables: lab.W(i) = w_i, lab.T(i) reinterpreted as u_i."""
    out = []
    m = lab.m
    for (a, b, c, d, e, f) in itertools.product(range(m), repeat=6):
        arc = {fs("A", "B"): a, fs("B", "C"): b, fs("A", "C"): c, fs("C", "D"): f,
               fs("A", "D"): e, fs("B", "D"): d}
        Vl = lab.V(k4col("ABCD", arc))
        sheets = (a, b, c, d, e, f)
        for s in itertools.product((0, 1), repeat=6):
            acc = defaultdict(int)
            ex = [0] * lab.nvars
            ex[Vl] += 1
            for si, ci in zip(s, sheets):
                ex[lab.T(ci) if si else lab.W(ci)] += 1
            acc[tuple(ex)] += 1
            for x in range(m):
                arc1 = {fs("B", "C"): b, fs("B", "h1"): a, fs("C", "h1"): f, fs("B", "h2"): d,
                        fs("C", "h2"): c, fs("h1", "h2"): x}
                arc2 = {fs("A", "D"): e, fs("A", "h1"): a, fs("D", "h1"): f, fs("D", "h2"): d,
                        fs("A", "h2"): c, fs("h1", "h2"): x}
                ex = [0] * lab.nvars
                ex[lab.V(k4col(["B", "C", "h1", "h2"], arc1))] += 1
                ex[lab.V(k4col(["A", "D", "h1", "h2"], arc2))] += 1
                ex[lab.T(x)] += 1                      # new twisted bigon: weight u(x)
                for si, ci in zip(s, sheets):
                    ex[lab.W(ci) if si else lab.T(ci)] += 1   # every sheet flips
                acc[tuple(ex)] -= 1
            pl = {k: v for k, v in acc.items() if v}
            if pl:
                out.append(pl)
    return out


def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for part in set_partitions(rest):
        yield [[first]] + part
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]


def u_equations_full(lab):
    """All sheet-to-2-cell partitions of the six sheets at the vertex (each
    block monochromatic).  A 2-cell meeting the vertex in an odd number of
    sheets flips its twistedness; its weight W_s(c) appears once.  Even
    blocks do not flip and are cancelled (King's convention)."""
    out = []
    m = lab.m
    parts = list(set_partitions(list(range(6))))
    for (a, b, c, d, e, f) in itertools.product(range(m), repeat=6):
        sheets = (a, b, c, d, e, f)
        arc = {fs("A", "B"): a, fs("B", "C"): b, fs("A", "C"): c, fs("C", "D"): f,
               fs("A", "D"): e, fs("B", "D"): d}
        Vl = lab.V(k4col("ABCD", arc))
        rhs_core = []
        for x in range(m):
            arc1 = {fs("B", "C"): b, fs("B", "h1"): a, fs("C", "h1"): f, fs("B", "h2"): d,
                    fs("C", "h2"): c, fs("h1", "h2"): x}
            arc2 = {fs("A", "D"): e, fs("A", "h1"): a, fs("D", "h1"): f, fs("D", "h2"): d,
                    fs("A", "h2"): c, fs("h1", "h2"): x}
            core = [lab.V(k4col(["B", "C", "h1", "h2"], arc1)),
                    lab.V(k4col(["A", "D", "h1", "h2"], arc2)), lab.T(x)]
            if lab.with_E:
                core += [lab.E(x, a, f), lab.E(x, c, d)]
            rhs_core.append(core)
        done = set()
        for part in parts:
            if any(len({sheets[i] for i in blk}) > 1 for blk in part):
                continue
            odd_cols = tuple(sorted(sheets[blk[0]] for blk in part if len(blk) % 2))
            if odd_cols in done:
                continue
            done.add(odd_cols)
            for st in itertools.product((0, 1), repeat=len(odd_cols)):
                acc = defaultdict(int)
                ex = [0] * lab.nvars
                ex[Vl] += 1
                for si, ci in zip(st, odd_cols):
                    ex[lab.T(ci) if si else lab.W(ci)] += 1
                acc[tuple(ex)] += 1
                for core in rhs_core:
                    ex = [0] * lab.nvars
                    for v in core:
                        ex[v] += 1
                    for si, ci in zip(st, odd_cols):
                        ex[lab.W(ci) if si else lab.T(ci)] += 1
                    acc[tuple(ex)] -= 1
                pl = {k: v for k, v in acc.items() if v}
                if pl:
                    out.append(pl)
    return out


def statesum_u(P, lab):
    tw = P.twisted()
    wings = P.edge_wings()
    poly = defaultdict(int)
    for col in itertools.product(range(lab.m), repeat=len(P.disks)):
        ex = [0] * lab.nvars
        for i, c in enumerate(col):
            ex[lab.T(c) if tw[i] else lab.W(c)] += 1
        for arcs in P.vertex_arcs:
            ex[lab.V([col[k] for k in arcs])] += 1
        if lab.with_E:
            for e, wing in wings.items():
                ex[lab.E(*[col[k] for k in wing])] += 1
        poly[tuple(ex)] += 1
    return dict(poly)


def main(d, full=False, with_E=False):
    os.makedirs(d, exist_ok=True)
    lab = Labels(2, with_E=with_E, with_t=True)
    names = [n.replace("t", "u") if n.startswith("t") else n for n in lab.names]
    seen = set()
    gens = []
    for lhs, rhs, tag in equations(lab, ("T",)):
        pl = poly_of(lhs, rhs, lab, modt=False)
        if pl:
            key = tuple(sorted(pl.items()))
            if key not in seen:
                seen.add(key)
                gens.append(pl)
    nT = len(gens)
    for pl in (u_equations_full(lab) if full else u_equations(lab)):
        key = tuple(sorted(pl.items()))
        neg = tuple(sorted((k, -v) for k, v in pl.items()))
        if key not in seen and neg not in seen:
            seen.add(key)
            gens.append(pl)
    print(f"{nT} T-generators, {len(gens) - nT} U-gen generators, {len(names)} variables")
    for c, ch in (("q", "0"), ("z", "integer")):
        with open(os.path.join(d, f"gen2_{c}.sing"), "w") as f:
            f.write(f"ring r = {ch},({','.join(names)}),dp;\noption(redSB);\n")
            f.write("ideal I = \n" + ",\n".join(fmt(p, names) for p in gens) + ";\n")
        with open(os.path.join(d, f"rungen_{c}.sing"), "w") as f:
            f.write(f'< "gen2_{c}.sing";\n< "gen2_tv.sing";\nideal G = std(I);\n'
                    f'"general twisted weights, |L|=2, T+U-gen, coefficients {c}: dim", dim(G), " GB size", size(G);\n'
                    'int i;\nfor (i=1;i<=size(TVS);i++){ TVNAMES[i], reduce(TVS[i]-TVS[1], G); }\nquit;\n')
    with open(os.path.join(d, "gen2_tv.sing"), "w") as f:
        tvn = []
        for name, dd in test_polyhedra():
            nm = "TV_" + name.replace(".", "_")
            tvn.append(nm)
            f.write(f"poly {nm} = {fmt(statesum_u(Poly(dd), lab), names)};\n")
        f.write("list TVNAMES = " + ",".join(f'"{n}"' for n in tvn) + ";\n")
        f.write("list TVS = " + ",".join(tvn) + ";\n")


if __name__ == "__main__":
    main(sys.argv[1], full="--full" in sys.argv, with_E="--E" in sys.argv)
