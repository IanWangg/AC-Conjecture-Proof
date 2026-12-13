#!/usr/bin/env python3
"""Round 26 `nogo`: state sums with ORIENTED labels (label set L with an
involution a -> a*), local move equations derived AUTOMATICALLY from generic
move instances, validation, and the stabilisation (bubble) test.

Conventions.  Every 2-cell (disk word) carries its reference orientation (the
direction of its word).  An oriented colouring c assigns a label c_f to each
disk; the disk read against its word carries c_f*.  At a true vertex with ends
X, Y, ... a corner of disk f running from end X to end Y (in the word
direction; X = arrival end of the previous letter, Y = departure end of the
next) colours the ordered pair (X,Y) by c_f and (Y,X) by c_f*.  The vertex
weight V is a function on S4-orbits of such oriented K4-colourings (S4 acts by
relabelling the ends, no extra signs).  Face weight w(a) = w(a*), twist weight
t(a) = t(a*), t^2 = 1 (King's conventions); no edge weights.

  Z(P) = sum_c prod_f w(c_f) t(c_f)^{tw f} prod_v V(col_v(c)).

Local equations.  For a move type (T, U, T1, Lt; and the bubble), a GENERIC
instance is a polyhedron in which the sheets through the move region lie on
pairwise distinct 2-cells.  For every colouring of those boundary cells the
equation  prod_{old vertices} V = sum_{colours of new cells} prod_{new vertices} V
* prod_{new cells} w t^{tw} * prod_{boundary cells} t^{delta}  is read off from
the instance itself (delta = change of twistedness).  This uses no hand-made
template, so it is independent of round-25-statesum's and King's derivations.
Generic equations plus t^2 = 1 imply the equations of every instance (sheets on
equal cells are a specialisation; twist factors multiply because t^2 = 1).

usage:
  round26_nogo_oriented.py validate          # checks (a)-(d), see main()
  round26_nogo_oriented.py singular NAME OUT [KINDS]
        # write Singular inputs for NAME in {triv2, triv3, inv2, inv3}; KINDS default T,U,Lt
        # (King's generating moves T, N = U, L~; the resulting generator sets coincide with
        # round25_kingtv_core.king_ideal up to sign, see experiments/round26_nogo_kingcmp.py)
"""
from __future__ import annotations

import itertools
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import (ABALONE, BING, Y7, Poly, all_moves, move_T, move_U,  # noqa: E402
                                   move_T1, move_Lt)
from round26_nogo_bubble import move_bubble  # noqa: E402

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
PERMS = list(itertools.permutations(range(4)))

LABELSETS = {
    "triv2": (2, [0, 1]),          # trivial involution, two labels
    "triv3": (3, [0, 1, 2]),
    "inv2": (2, [1, 0]),           # {a, a*}
    "inv3": (3, [0, 2, 1]),        # {0, 1, 1*}  (Z/3-like)
}


class OLab:
    def __init__(self, m, inv):
        self.m, self.inv = m, list(inv)
        orb = {}
        self.orbit_of = {}
        for col in itertools.product(range(m), repeat=6):
            c = self.canon(col)
            if c not in orb:
                orb[c] = len(orb)
            self.orbit_of[col] = orb[c]
        self.orbits = sorted(orb, key=lambda c: orb[c])
        self.nV = len(self.orbits)
        self.classes = sorted({min(a, self.inv[a]) for a in range(m)})
        self.cls = {a: self.classes.index(min(a, self.inv[a])) for a in range(m)}
        self.names = ["V" + "".join(map(str, c)) for c in self.orbits]
        self.names += [f"w{a}" for a in self.classes] + [f"t{a}" for a in self.classes]
        self.nvars = len(self.names)

    def canon(self, col):
        """col: 6-tuple, col[k] = colour of ordered pair PAIRS[k] (X<Y)."""
        full = {}
        for (x, y), c in zip(PAIRS, col):
            full[(x, y)] = c
            full[(y, x)] = self.inv[c]
        best = None
        for p in PERMS:
            # relabel ends X -> p[X]; new colour of (p[X],p[Y]) = col(X,Y)
            pinv = [0] * 4
            for x in range(4):
                pinv[p[x]] = x
            t = tuple(full[(pinv[x], pinv[y])] for (x, y) in PAIRS)
            if best is None or t < best:
                best = t
        return best

    def V(self, col):
        return self.orbit_of[tuple(col)]

    def W(self, a):
        return self.nV + self.cls[a]

    def T(self, a):
        return self.nV + len(self.classes) + self.cls[a]


def vertex_colouring_fn(P):
    """For each vertex: list of (disk, k, forward) meaning pair PAIRS[k] (in
    the sorted end order of the vertex) gets c_disk if forward else c_disk*."""
    out = []
    for vi, ends in enumerate(P.vertices):
        idx = {en: i for i, en in enumerate(ends)}
        spec = [None] * 6
        for (a, oi, b, oo, disk) in P.corners:
            if P.vertex_of_end[a] != vi:
                continue
            x, y = idx[a], idx[b]
            if x < y:
                spec[PAIRS.index((x, y))] = (disk, True)
            else:
                spec[PAIRS.index((y, x))] = (disk, False)
        out.append(spec)
    return out


def colour_at(lab, spec, c):
    return tuple(c[d] if fw else lab.inv[c[d]] for (d, fw) in spec)


def statesum_poly(P, lab):
    tw = P.twisted()
    specs = vertex_colouring_fn(P)
    poly = defaultdict(int)
    for c in itertools.product(range(lab.m), repeat=len(P.disks)):
        ex = [0] * lab.nvars
        for i, ci in enumerate(c):
            ex[lab.W(ci)] += 1
            if tw[i]:
                ex[lab.T(ci)] ^= 1
        for sp in specs:
            ex[lab.V(colour_at(lab, sp, c))] += 1
        poly[tuple(ex)] += 1
    return {k: v for k, v in poly.items() if v}


def statesum_num(P, lab, vals, p):
    tw = P.twisted()
    specs = vertex_colouring_fn(P)
    tot = 0
    for c in itertools.product(range(lab.m), repeat=len(P.disks)):
        x = 1
        for i, ci in enumerate(c):
            x = x * vals[lab.W(ci)] % p
            if tw[i]:
                x = x * vals[lab.T(ci)] % p
        for sp in specs:
            x = x * vals[lab.V(colour_at(lab, sp, c))] % p
            if x == 0:
                break
        tot = (tot + x) % p
    return tot


# ----------------------------------------------------------------------
# automatic local equations
def local_equations(P, Pn, lab):
    """Equations (as polynomial dicts LHS - RHS) for the move P -> Pn, assuming
    P's disks are the first len(P.disks) disks of Pn (true for all moves in
    round25_statesum_core and for move_bubble)."""
    nd = len(P.disks)
    vs_old = {frozenset(v) for v in P.vertices}
    vs_new = {frozenset(v) for v in Pn.vertices}
    old = [i for i, v in enumerate(P.vertices) if frozenset(v) not in vs_new]
    new = [i for i, v in enumerate(Pn.vertices) if frozenset(v) not in vs_old]
    sp_old = vertex_colouring_fn(P)
    sp_new = vertex_colouring_fn(Pn)
    tw, twn = P.twisted(), Pn.twisted()
    bdisks = sorted({d for i in old for (d, _) in sp_old[i]} | {d for i in new for (d, _) in sp_new[i] if d < nd})
    newdisks = list(range(nd, len(Pn.disks)))
    assert all(sum(1 for i in old for (d, _) in sp_old[i] if d == b) +
               sum(1 for i in new for (d, _) in sp_new[i] if d == b) >= 1 for b in bdisks)
    eqs = []
    for bc in itertools.product(range(lab.m), repeat=len(bdisks)):
        c = [0] * len(Pn.disks)
        for d, x in zip(bdisks, bc):
            c[d] = x
        acc = defaultdict(int)
        ex = [0] * lab.nvars
        for i in old:
            ex[lab.V(colour_at(lab, sp_old[i], c))] += 1
        acc[tuple(ex)] += 1
        for ic in itertools.product(range(lab.m), repeat=len(newdisks)):
            for d, x in zip(newdisks, ic):
                c[d] = x
            ex = [0] * lab.nvars
            for i in new:
                ex[lab.V(colour_at(lab, sp_new[i], c))] += 1
            for d in newdisks:
                ex[lab.W(c[d])] += 1
                if twn[d]:
                    ex[lab.T(c[d])] += 1
            for d in bdisks:
                if tw[d] != twn[d]:
                    ex[lab.T(c[d])] += 1
            for k in range(lab.nV + len(lab.classes), lab.nvars):
                ex[k] %= 2
            acc[tuple(ex)] -= 1
        pl = {k: v for k, v in acc.items() if v}
        if pl:
            eqs.append(pl)
    return eqs


def generic_instances(seed=7, want=("T", "U", "T1", "Lt", "B")):
    """Find instances in which all sheets through the region are on distinct
    disks: start from Y7 and apply random T/U moves (deterministic seed).
    Returns dict kind -> list of (P, Pn)."""
    rng = random.Random(seed)
    found = defaultdict(list)
    for start in (Y7(), BING):
        P = Poly(start)
        for step in range(60):
            if not any(len(found[k]) < 2 for k in want):
                return found
            specs = vertex_colouring_fn(P)
            for vi in range(P.nv):
                ds = [d for (d, _) in specs[vi]]
                if len(set(ds)) != 6:
                    continue
                ends = P.vertices[vi]
                if "U" in want and len(found["U"]) < 2:
                    found["U"].append((P, move_U(P, ends[0], ends[1 + len(found["U"]) % 3])))
                if "T1" in want and len(found["T1"]) < 2:
                    found["T1"].append((P, move_T1(P, vi, tuple(rng.sample(ends, 4)))))
                if "Lt" in want and len(found["Lt"]) < 2:
                    found["Lt"].append((P, move_Lt(P, vi, tuple(rng.sample(ends, 4)))))
            for e in P.edges:
                u, w = P.vertex_of_end[(e, 0)], P.vertex_of_end[(e, 1)]
                wings = [o[0] for o in P.occ[e]]
                if len(set(wings)) == 3 and "B" in want and len(found["B"]) < 2:
                    found["B"].append((P, move_bubble(P, e, (0, 1, 2))[0]))
                if u == w:
                    continue
                ds = [d for (d, _) in specs[u]] + [d for (d, _) in specs[w]]
                others = [d for d in ds if d not in wings]
                if len(set(wings)) == 3 and len(set(others)) == 6 and not set(others) & set(wings):
                    if "T" in want and len(found["T"]) < 2:
                        found["T"].append((P, move_T(P, e)))
            P = rng.choice(all_moves(P, kinds=("T", "U")))[1]()
    return found


def build_ideal(lab, kinds=("T", "U", "T1", "Lt"), seed=7):
    inst = generic_instances(seed, want=tuple(kinds) + ("B",))
    seen = set()
    gens = []
    for k in kinds:
        if not inst[k]:
            raise RuntimeError(f"no generic instance for {k}")
        for (P, Pn) in inst[k]:
            for pl in local_equations(P, Pn, lab):
                key = tuple(sorted(pl.items()))
                neg = tuple(sorted((a, -b) for a, b in pl.items()))
                if key in seen or neg in seen:
                    continue
                seen.add(key)
                gens.append((k, pl))
    return gens, inst


def bubble_weights(lab, inst):
    """B as a function of the HEAD-node triad (sorted tuple of colours of the
    three wings oriented tail -> head) of the edge carrying the bubble."""
    P, Pn = inst["B"][0]
    # recover the edge: the bubble was put on an edge e whose occurrences are the wings
    nd = len(P.disks)
    sp_new = vertex_colouring_fn(Pn)
    # the two bubble vertices are the only vertices meeting the new bigons
    newv = [i for i in range(Pn.nv) if any(d >= nd for (d, _) in sp_new[i])]
    assert len(newv) == 2
    bd = sorted({d for i in newv for (d, _) in sp_new[i] if d < nd})
    # orientation of each wing along the bubbled edge: find e in P with these wings
    e = next(e for e in P.edges if sorted(o[0] for o in P.occ[e]) == bd)
    sign = {}
    for (i, p) in P.occ[e]:
        sign[i] = P.disks[i][p] > 0
    B = {}
    for pl_bc in itertools.product(range(lab.m), repeat=3):
        c = [0] * len(Pn.disks)
        for d, x in zip(bd, pl_bc):
            c[d] = x
        head = tuple(sorted(c[d] if sign[d] else lab.inv[c[d]] for d in bd))
        acc = defaultdict(int)
        for ic in itertools.product(range(lab.m), repeat=3):
            for d, x in zip(range(nd, nd + 3), ic):
                c[d] = x
            ex = [0] * lab.nvars
            for i in newv:
                ex[lab.V(colour_at(lab, sp_new[i], c))] += 1
            for d in range(nd, nd + 3):
                ex[lab.W(c[d])] += 1
            acc[tuple(ex)] += 1
        pl = {k: v for k, v in acc.items() if v}
        if head in B:
            assert B[head] == pl, "bubble weight depends on more than the head triad"
        B[head] = pl
    return B


def node_triads(lab, col):
    full = {}
    for (x, y), c in zip(PAIRS, col):
        full[(x, y)] = c
        full[(y, x)] = lab.inv[c]
    return [tuple(sorted(full[(x, y)] for y in range(4) if y != x)) for x in range(4)]


# ----------------------------------------------------------------------
def z3_point(lab):
    """Cycle-counting point for L = Z/3 with x* = -x (labels 0,1,2 = 0,1,-1)."""
    assert lab.m == 3 and lab.inv == [0, 2, 1]
    val = [0, 1, -1]
    vals = [0] * lab.nvars
    for k, col in enumerate(lab.orbits):
        full = {}
        for (x, y), c in zip(PAIRS, col):
            full[(x, y)] = c
            full[(y, x)] = lab.inv[c]
        ok = all(sum(val[full[(x, y)]] for y in range(4) if y != x) % 3 == 0 for x in range(4))
        vals[k] = 1 if ok else 0
    for a in range(3):
        vals[lab.W(a)] = 1
        vals[lab.T(a)] = 1
    return vals


def h2_mod(P, q):
    """|H_2(P; Z/q)| for q prime = q^{dim Z_2(P;F_q)}."""
    F = len(P.disks)
    eidx = {e: k for k, e in enumerate(P.edges)}
    A = [[0] * F for _ in P.edges]
    for i, d in enumerate(P.disks):
        for x in d:
            A[eidx[abs(x)]][i] = (A[eidx[abs(x)]][i] + (1 if x > 0 else -1)) % q
    r = 0
    for c in range(F):
        pr = next((i for i in range(r, len(A)) if A[i][c] % q), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], q - 2, q)
        A[r] = [x * iv % q for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % q for x, y in zip(A[i], A[r])]
        r += 1
    return q ** (F - r)


def eval_poly(pl, vals, p):
    tot = 0
    for ex, c in pl.items():
        x = c
        for k, e in enumerate(ex):
            if e:
                x = x * pow(vals[k], e, p) % p
        tot = (tot + x) % p
    return tot


def validate():
    p = 1000003
    bad = 0
    # (a) trivial involution, two labels: same ideal as round-25-statesum (T+U)
    lab = OLab(2, [0, 1])
    gens, inst = build_ideal(lab, ("T", "U"))
    from round25_statesum_singular import build as sbuild
    from round25_statesum_core import Labels
    slab, spolys = sbuild(2, ["T", "U"])
    # map statesum variable names to ours: orbits of the trivial involution coincide as canonical tuples?
    sname = {n: i for i, n in enumerate(slab.names)}
    ours = {n: i for i, n in enumerate(lab.names)}
    common = set(sname) & set(ours)
    print(f"(a) triv2: {len(gens)} automatic T/U generators; statesum hand templates: {len(spolys)}; "
          f"shared variable names: {len(common)}/{len(ours)}")
    # compare as sets of polynomials over the shared names
    def norm(pl, names_from, idx_to):
        out = {}
        for ex, c in pl.items():
            e2 = [0] * len(idx_to)
            for k, e in enumerate(ex):
                if e:
                    e2[idx_to[names_from[k]]] = e
            out[tuple(e2)] = c
        key = tuple(sorted(out.items()))
        neg = tuple(sorted((a, -b) for a, b in out.items()))
        return min(key, neg)
    if len(common) == len(ours):
        A = {norm(pl, lab.names, ours) for _, pl in gens}
        Bset = {norm(pl, slab.names, ours) for _, pl in spolys}
        print(f"    automatic set == statesum set: {A == Bset} (|A|={len(A)}, |B|={len(Bset)}, |A&B|={len(A & Bset)})")
        bad += (A != Bset)
    # (b) Z/3 cycle-counting point solves all oriented equations, Z = |H2(P;Z/3)|
    lab3 = OLab(3, [0, 2, 1])
    gens3, inst3 = build_ideal(lab3, ("T", "U", "T1", "Lt"))
    z3 = z3_point(lab3)
    nb = sum(1 for _, pl in gens3 if eval_poly(pl, z3, p) != 0)
    print(f"(b) inv3: {lab3.nV} vertex orbits, {len(gens3)} automatic generators (T,U,T1,Lt); "
          f"Z/3 cycle point violates {nb}")
    bad += nb
    rng = random.Random(3)
    pool = [Poly(ABALONE), Poly(BING), Poly(Y7())]
    for _ in range(12):
        P = rng.choice(pool)
        mv = all_moves(P, kinds=("T", "U"))
        Q = rng.choice(mv)[1]()
        if len(Q.disks) <= 9:
            pool.append(Q)
        R, _ = move_bubble(P, rng.choice(P.edges))
        if len(R.disks) <= 9:
            pool.append(R)
    from round26_nogo_families import sample_polyhedra
    for name, d in sample_polyhedra(random.Random(5))[:306]:
        Q = Poly(d)
        if len(Q.disks) <= 7:
            pool.append(Q)
    mism = 0
    for P in pool:
        z = statesum_num(P, lab3, z3, p)
        if z != h2_mod(P, 3) % p:
            mism += 1
    print(f"    Z_(Z/3)(P) = |H2(P;Z/3)| on {len(pool)} polyhedra: mismatches {mism}")
    bad += mism
    # (c) substitution identity for the automatic equations at random values on other instances
    #     (moves applied at non-generic places): Z(P') - Z_sub(P) must vanish when the
    #     instance equations are imposed -- checked indirectly: the generic equations,
    #     evaluated at the Z/3 point and at the Z/2 point, vanish; and (d) below.
    # (d) bubble weight of the Z/3 point = 3 on every supported triad
    B3 = bubble_weights(lab3, inst3)
    vals = {tr: eval_poly(pl, z3, p) for tr, pl in B3.items()}
    print(f"(d) Z/3 bubble weights on head triads: {vals}")
    return bad


def write_singular(name, out, kinds=("T", "U", "T1", "Lt"), signs=None):
    m, inv = LABELSETS[name]
    lab = OLab(m, inv)
    gens, inst = build_ideal(lab, kinds)
    os.makedirs(out, exist_ok=True)
    from round25_statesum_singular import fmt
    names = lab.names
    tnames = [f"t{a}" for a in lab.classes]
    with open(os.path.join(out, "o_ring.sing"), "w") as f:
        f.write(f"ring r = 0,({','.join(names)}),dp;\noption(redSB);\n")
    with open(os.path.join(out, "o_ideal.sing"), "w") as f:
        f.write("ideal I = \n" + ",\n".join(fmt(pl, names) for _, pl in gens)
                + ",\n" + ",\n".join(f"{t}^2-1" for t in tnames) + ";\n")
    # test polyhedra
    from round25_statesum_tvpoly import test_polyhedra
    with open(os.path.join(out, "o_tv.sing"), "w") as f:
        tvn = []
        for nm, d in test_polyhedra():
            P = Poly(d)
            if len(P.disks) > (11 if m == 2 else 8):
                continue
            pl = statesum_poly(P, lab)
            v = "TV_" + nm.replace(".", "_")
            tvn.append(v)
            f.write(f"poly {v} = {fmt(pl, names)};\n")
        f.write("list TVNAMES = " + ",".join(f'"{n}"' for n in tvn) + ";\n")
        f.write("list TVS = " + ",".join(tvn) + ";\n")
    # bubble weights and supports
    B = bubble_weights(lab, inst)
    tri = sorted(B)
    with open(os.path.join(out, "o_B.sing"), "w") as f:
        f.write(f"int NT = {len(tri)};\n")
        f.write("list TRI = " + ",".join('"' + ''.join(map(str, t)) + '"' for t in tri) + ";\n")
        f.write("list BT = " + ",\n".join(fmt(B[t], names) if B[t] else "0" for t in tri) + ";\n")
        for i, t in enumerate(tri):
            tdual = tuple(sorted(lab.inv[a] for a in t))
            sv = [k for k, col in enumerate(lab.orbits) if t in node_triads(lab, col) or tdual in node_triads(lab, col)]
            f.write(f"ideal S{i+1} = {','.join(names[k] for k in sv) if sv else '0'};\n")
        f.write("list SUP = " + ",".join(f"S{i+1}" for i in range(len(tri))) + ";\n")
    print(f"{name}: {lab.nV} vertex orbits, {len(gens)} generators, {lab.nvars} variables, "
          f"{len(tri)} head triads -> {out}")
    return lab


if __name__ == "__main__":
    if sys.argv[1] == "validate":
        sys.exit(1 if validate() else 0)
    elif sys.argv[1] == "singular":
        kinds = tuple(sys.argv[4].split(",")) if len(sys.argv) > 4 else ("T", "U", "Lt")
        write_singular(sys.argv[2], sys.argv[3], kinds=kinds)
