#!/usr/bin/env python3
"""Round 25 `statesum`: local move equations for state sums on special
polyhedra (trivial involution), and the substitution-identity check.

For a move replacing a local piece, the state sum changes by replacing the
local weight (LHS) by a local sum over the colours of the new internal disks
(RHS).  Each function below returns, for given boundary colours, the list of
RHS terms as (coefficient, [variable indices]) so that the same code produces
(i) numerical RHS values and (ii) polynomial equations for Singular.

Conventions (see round25_statesum_core):
  vertex weight variable  V[orbit of K4 colouring]  (colouring given on the
  six pairs of four ends, order PAIRS = 01,02,03,12,13,23 of a chosen end
  order); face weight w[i]; twist t[i] (t^2 = 1); edge weight E[sorted triple].
"""
from __future__ import annotations

import itertools
import random
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import (PAIRS, PAIR_INDEX, Labels, Poly, ZMod, all_moves,  # noqa: E402
                                   move_Lt, move_T, move_T1, move_U)


def k4col(ends, arc):
    """ends: list of 4 symbolic end names; arc: dict frozenset({x,y}) -> colour.
    Returns the colour 6-tuple in PAIRS order."""
    return tuple(arc[frozenset((ends[a], ends[b]))] for (a, b) in PAIRS)


def fs(*x):
    return frozenset(x)


# ----------------------------------------------------------------------
# local templates.  Boundary colours of a vertex with ends A,B,C,D:
#   a=AB b=BC c=AC f=CD e=AD d=BD   (King's |a b c; f e d| convention)
def lhs_vertex(lab, a, b, c, d, e, f):
    arc = {fs("A", "B"): a, fs("B", "C"): b, fs("A", "C"): c, fs("C", "D"): f,
           fs("A", "D"): e, fs("B", "D"): d}
    return [(1, [lab.V(k4col("ABCD", arc))])]


def rhs_U(lab, a, b, c, d, e, f, twist=True):
    """U splitting {B,C} | {A,D}: v' keeps B,C; v'' keeps A,D.
    h1 carries (B,A)=a and (C,D)=f; h2 carries (B,D)=d and (C,A)=c.
    New twisted bigon x; all six boundary faces change twistedness."""
    terms = []
    for x in range(lab.m):
        arc1 = {fs("B", "C"): b, fs("B", "h1"): a, fs("C", "h1"): f, fs("B", "h2"): d,
                fs("C", "h2"): c, fs("h1", "h2"): x}
        arc2 = {fs("A", "D"): e, fs("A", "h1"): a, fs("D", "h1"): f, fs("D", "h2"): d,
                fs("A", "h2"): c, fs("h1", "h2"): x}
        vs = [lab.V(k4col(["B", "C", "h1", "h2"], arc1)), lab.V(k4col(["A", "D", "h1", "h2"], arc2)),
              lab.W(x)]
        if twist:
            vs += [lab.T(x)] + [lab.T(y) for y in (a, b, c, d, e, f)]
        if lab.with_E:
            vs += [lab.E(x, a, f), lab.E(x, d, c)]
        terms.append((1, vs))
    return terms


def rhs_T1(lab, a, b, c, d, e, f, tw_g=False, tw_h=False, tw_c=False):
    """Matveev T1 (V-move) / Dynnikov extraction along (B,D),(A,C)."""
    terms = []
    for g in range(lab.m):
        for h in range(lab.m):
            p1 = {fs("B", "D"): d, fs("B", "pA"): a, fs("B", "pC"): b, fs("D", "pA"): e,
                  fs("D", "pC"): f, fs("pA", "pC"): g}
            p2 = {fs("pA", "qB"): a, fs("pC", "qB"): b, fs("pA", "qD"): e, fs("pC", "qD"): f,
                  fs("pA", "pC"): g, fs("qB", "qD"): h}
            p3 = {fs("A", "qB"): a, fs("qB", "C"): b, fs("A", "qD"): e, fs("C", "qD"): f,
                  fs("A", "C"): c, fs("qB", "qD"): h}
            vs = [lab.V(k4col(["B", "D", "pA", "pC"], p1)), lab.V(k4col(["pA", "pC", "qB", "qD"], p2)),
                  lab.V(k4col(["qB", "qD", "A", "C"], p3)), lab.W(g), lab.W(h)]
            if tw_g:
                vs.append(lab.T(g))
            if tw_h:
                vs.append(lab.T(h))
            if tw_c:
                vs.append(lab.T(c))
            if lab.with_E:
                vs += [lab.E(a, e, g), lab.E(b, f, g), lab.E(a, b, h), lab.E(e, f, h)]
            terms.append((1, vs))
    return terms


def rhs_Lt(lab, a, b, c, d, e, f, tw_g=True, tw_h=False, tw_c=True):
    """King's L-tilde: v1 as p1 of T1; v2 arcs g=(e1,e2) h=(e3,e4) e=(e1,e3)
    a=(e1,e4) b=(e2,e3) f=(e2,e4); v3 arcs b=(e3,C) e=(e3,A) c=(A,C)
    f=(C,e4) a=(A,e4) h=(e3,e4)."""
    terms = []
    for g in range(lab.m):
        for h in range(lab.m):
            v1 = {fs("B", "D"): d, fs("B", "e1"): a, fs("B", "e2"): b, fs("D", "e1"): e,
                  fs("D", "e2"): f, fs("e1", "e2"): g}
            v2 = {fs("e1", "e2"): g, fs("e3", "e4"): h, fs("e1", "e3"): e, fs("e1", "e4"): a,
                  fs("e2", "e3"): b, fs("e2", "e4"): f}
            v3 = {fs("e3", "C"): b, fs("e3", "A"): e, fs("A", "C"): c, fs("C", "e4"): f,
                  fs("A", "e4"): a, fs("e3", "e4"): h}
            vs = [lab.V(k4col(["B", "D", "e1", "e2"], v1)), lab.V(k4col(["e1", "e2", "e3", "e4"], v2)),
                  lab.V(k4col(["e3", "e4", "A", "C"], v3)), lab.W(g), lab.W(h)]
            if tw_g:
                vs.append(lab.T(g))
            if tw_h:
                vs.append(lab.T(h))
            if tw_c:
                vs.append(lab.T(c))
            if lab.with_E:
                vs += [lab.E(a, e, g), lab.E(b, f, g), lab.E(b, e, h), lab.E(a, f, h)]
            terms.append((1, vs))
    return terms


def lhs_T(lab, j, cu, cw):
    """Two vertices u, w joined by edge with wing colours j[0..2]; at u the
    far ends of the wings are t0,t1,t2 and the other arcs have colours
    cu[(i,k)]; at w similarly cw."""
    arcu = {fs("e", f"t{i}"): j[i] for i in range(3)}
    arcw = {fs("e", f"h{i}"): j[i] for i in range(3)}
    for (i, k) in ((0, 1), (0, 2), (1, 2)):
        arcu[fs(f"t{i}", f"t{k}")] = cu[(i, k)]
        arcw[fs(f"h{i}", f"h{k}")] = cw[(i, k)]
    vs = [lab.V(k4col(["e", "t0", "t1", "t2"], arcu)), lab.V(k4col(["e", "h0", "h1", "h2"], arcw))]
    if lab.with_E:
        vs.append(lab.E(*j))
    return [(1, vs)]


def rhs_T(lab, j, cu, cw):
    """z_i holds t_i, h_i; new edge g_i joins z_j, z_k ((i,j,k) cyclic) and
    carries the corners (t_j,t_k) and (h_j,h_k); new straight triangle J."""
    def c(dct, i, k):
        return dct[(min(i, k), max(i, k))]
    terms = []
    for J in range(lab.m):
        vs = [lab.W(J)]
        for i in range(3):
            jj, kk = (i + 1) % 3, (i + 2) % 3
            # ends at z_i: t_i, h_i, g_kk (to z_jj), g_jj (to z_kk)
            arc = {fs("t", "h"): j[i],
                   fs("t", "gk"): c(cu, i, jj), fs("t", "gj"): c(cu, i, kk),
                   fs("h", "gk"): c(cw, i, jj), fs("h", "gj"): c(cw, i, kk),
                   fs("gk", "gj"): J}
            vs.append(lab.V(k4col(["t", "h", "gk", "gj"], arc)))
        if lab.with_E:
            for i in range(3):
                jj, kk = (i + 1) % 3, (i + 2) % 3
                vs.append(lab.E(J, c(cu, jj, kk), c(cw, jj, kk)))
        terms.append((1, vs))
    return terms


# ----------------------------------------------------------------------
def equations(lab, kinds=("T", "U", "T1", "Lt")):
    """All local equations as lists of (lhs_terms, rhs_terms, tag)."""
    m = lab.m
    eqs = []
    six = list(itertools.product(range(m), repeat=6))
    if "U" in kinds:
        for (a, b, c, d, e, f) in six:
            eqs.append((lhs_vertex(lab, a, b, c, d, e, f), rhs_U(lab, a, b, c, d, e, f), ("U", (a, b, c, d, e, f))))
    if "T1" in kinds:
        for (a, b, c, d, e, f) in six:
            eqs.append((lhs_vertex(lab, a, b, c, d, e, f), rhs_T1(lab, a, b, c, d, e, f), ("T1", (a, b, c, d, e, f))))
    if "Lt" in kinds:
        for (a, b, c, d, e, f) in six:
            eqs.append((lhs_vertex(lab, a, b, c, d, e, f), rhs_Lt(lab, a, b, c, d, e, f), ("Lt", (a, b, c, d, e, f))))
    if "T" in kinds:
        for j in itertools.product(range(m), repeat=3):
            for cuv in itertools.product(range(m), repeat=3):
                for cwv in itertools.product(range(m), repeat=3):
                    cu = {(0, 1): cuv[0], (0, 2): cuv[1], (1, 2): cuv[2]}
                    cw = {(0, 1): cwv[0], (0, 2): cwv[1], (1, 2): cwv[2]}
                    eqs.append((lhs_T(lab, j, cu, cw), rhs_T(lab, j, cu, cw), ("T", (j, cuv, cwv))))
    return eqs


def eval_terms(terms, vals, p):
    tot = 0
    for coef, vs in terms:
        x = coef
        for v in vs:
            x = (x * vals[v]) % p
        tot = (tot + x) % p
    return tot


# ----------------------------------------------------------------------
# numerical state sum with an override at one vertex (or two, for T)
def statesum_num(P, lab, vals, p, override=None):
    """override: (set_of_vertices, set_of_edges, fn(col) -> value) replacing
    the product of V over those vertices and E over those edges."""
    tw = P.twisted()
    nd = len(P.disks)
    wings = P.edge_wings()
    ov_v, ov_e, ov_fn = override if override else (set(), set(), None)
    tot = 0
    for col in itertools.product(range(lab.m), repeat=nd):
        x = 1
        for i in range(nd):
            x = x * vals[lab.W(col[i])] % p
            if tw[i]:
                x = x * vals[lab.T(col[i])] % p
        for vi, arcs in enumerate(P.vertex_arcs):
            if vi in ov_v:
                continue
            x = x * vals[lab.V([col[a] for a in arcs])] % p
        if lab.with_E:
            for e in P.edges:
                if e in ov_e:
                    continue
                a, b, c = wings[e]
                x = x * vals[lab.E(col[a], col[b], col[c])] % p
        if ov_fn is not None:
            x = x * ov_fn(col) % p
        tot = (tot + x) % p
    return tot


def arc_disk(P, v, x, y):
    """disk index of the corner joining ends x and y at vertex v."""
    ends = P.vertices[v]
    k = PAIR_INDEX[(ends.index(x), ends.index(y))]
    return P.vertex_arcs[v][k]


def check_move_instance(P, move, lab, vals, p):
    """Return (Z(P'), Z_sub(P)) for one move instance."""
    kind = move[0]
    if kind == "U":
        _, a_end, b_end = move
        v = P.vertex_of_end[a_end]
        c_end, d_end = [x for x in P.vertices[v] if x not in (a_end, b_end)]
        # template names: B=a_end, C=b_end, A=c_end, D=d_end
        nm = {"A": c_end, "B": a_end, "C": b_end, "D": d_end}
        Pn = move_U(P, a_end, b_end)
        rhs = rhs_U
    elif kind in ("T1", "Lt"):
        _, v, perm = move
        nm = dict(zip("ABCD", perm))
        Pn = (move_T1 if kind == "T1" else move_Lt)(P, v, perm)
        rhs = rhs_T1 if kind == "T1" else rhs_Lt
    elif kind == "T":
        e = move[1]
        u, w = P.vertex_of_end[(e, 0)], P.vertex_of_end[(e, 1)]
        occs = P.occ[e]
        tail = [P.at_end[(e, 0)][o][1] for o in occs]
        head = [P.at_end[(e, 1)][o][1] for o in occs]
        Pn = move_T(P, e)

        def fn(col):
            j = [col[o[0]] for o in occs]
            cu = {(i, k): col[arc_disk(P, u, tail[i], tail[k])] for (i, k) in ((0, 1), (0, 2), (1, 2))}
            cw = {(i, k): col[arc_disk(P, w, head[i], head[k])] for (i, k) in ((0, 1), (0, 2), (1, 2))}
            return eval_terms(rhs_T(lab, j, cu, cw), vals, p)
        zs = statesum_num(P, lab, vals, p, override=({u, w}, {e}, fn))
        zn = statesum_num(Pn, lab, vals, p)
        return zn, zs, Pn
    else:
        raise ValueError(kind)

    def fn(col):
        def ac(X, Y):
            return col[arc_disk(P, v, nm[X], nm[Y])]
        a, b, c, d, e, f = ac("A", "B"), ac("B", "C"), ac("A", "C"), ac("B", "D"), ac("A", "D"), ac("C", "D")
        return eval_terms(rhs(lab, a, b, c, d, e, f), vals, p)
    zs = statesum_num(P, lab, vals, p, override=({v}, set(), fn))
    zn = statesum_num(Pn, lab, vals, p)
    return zn, zs, Pn


def random_vals(lab, p, rng):
    vals = [rng.randrange(1, p) for _ in range(lab.nvars)]
    for i in range(lab.m):
        vals[lab.T(i)] = rng.choice([1, p - 1])
    return vals


def main():
    rng = random.Random(20261213)
    p = 1000003
    from round25_statesum_core import ABALONE, BING, Y7
    seeds = [Poly(ABALONE), Poly(BING)]
    # grow a few random polyhedra by random moves
    pool = list(seeds)
    for _ in range(6):
        P = rng.choice(pool)
        mv = rng.choice(all_moves(P, kinds=("T", "U")))
        pool.append(mv[1]())
    report = defaultdict(lambda: [0, 0])
    for lab in (Labels(2, with_E=True), Labels(2, with_E=False), Labels(3, with_E=False)):
        for P in pool:
            if len(P.disks) > (6 if lab.m == 2 else 5):
                continue
            moves = all_moves(P)
            rng.shuffle(moves)
            for (name, mk) in moves[:12]:
                vals = random_vals(lab, p, rng)
                zn, zs, Pn = check_move_instance(P, name, lab, vals, p)
                key = (lab.m, lab.with_E, name[0])
                report[key][0] += 1
                if zn != zs:
                    report[key][1] += 1
    for k in sorted(report):
        print("m=%d E=%s move=%s: instances %d, mismatches %d" % (k[0], k[1], k[2], *report[k]))
    bad = sum(v[1] for v in report.values())
    print("TOTAL MISMATCHES", bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
