#!/usr/bin/env python3
"""Round 26 `nogo`: the two TYPE (ii) (null-stabilisation) components of the
two-label T+U ideal over F_5, made explicit, verified, and evaluated.

Over F_5 the two-label ideal (round-25-statesum, 93 generators) has 31 minimal
primes (computed: Singular minAssGTZ, see research/round-26-nogo.md §7); two of
them, exchanged by the label swap 0 <-> 1, are of type (ii): the bubble weight
B vanishes on every supported triad.  Prime 30 (generators printed by Singular):

  t0 = 1, t1 = -1, w0 = 2 w1, V111111 = -2/w1, V000000 = V111111,
  V011111 = V011110 = 2 V111111, V000111^2 = 2 V111111^2, all other V = 0.

With w1 = 1 (scaling w -> l w, V -> V/l is a symmetry of the equations up to
the factor l^chi):  w = (2, 1), V111111 = V000000 = 3, V011111 = V011110 = 1,
V000111 = 3s with s^2 = 2 (s in F_25 \\ F_5).  Admissible triads 000, 011, 111:
Fibonacci fusion rules with 0 = unit, d(1) = 3 = golden ratio mod 5 (x^2 - x - 1
= (x - 3)^2 mod 5), global dimension 1 + 3^2 = 10 = 0 in F_5: the Fibonacci
(Yang-Lee / Ver_5^+) category in characteristic 5.

The script (1) verifies every local equation (T, U, T1, Lt; automatic
derivation of round26_nogo_oriented and, independently, the hand templates of
round25_statesum_equations) exactly in F_25 for both signs of s and both
primes; (2) checks B = 0 on supported triads; (3) evaluates Z on the sample of
round26_nogo_families (306 enumerated polyhedra, abalone, Bing, Y7, FQW test
surfaces, moved and bubbled versions) and on random move sequences, and
tabulates Z against (chi, H_1, H_2, hom counts, twisted cells).

usage: python3 -B experiments/round26_nogo_charp.py [check|table|char2]
"""
from __future__ import annotations

import itertools
import json
import os
import random
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_statesum_core import ABALONE, BING, Y7, Poly, all_moves  # noqa: E402
from round26_nogo_oriented import OLab, build_ideal, vertex_colouring_fn, colour_at, node_triads  # noqa: E402
from round26_nogo_bubble import move_bubble  # noqa: E402

P5 = 5


class F25:
    """a + b s, s^2 = 2, over F_5."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = a % P5, b % P5

    def __add__(self, o):
        o = o if isinstance(o, F25) else F25(o)
        return F25(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, F25) else F25(o)
        return F25(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        o = o if isinstance(o, F25) else F25(o)
        return F25(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = F25(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        o = o if isinstance(o, F25) else F25(o)
        return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def iszero(self):
        return self.a == 0 and self.b == 0

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        return f"{self.a}+{self.b}s"


def point(lab, prime=30, sgn=1, w1=1):
    """values (list indexed like lab.names) of the type (ii) point."""
    vals = [F25(0)] * lab.nvars
    name = {n: i for i, n in enumerate(lab.names)}
    s = F25(0, sgn)
    inv = {1: 1, 2: 3, 3: 2, 4: 4}
    if prime == 30:
        v = F25(-2 * inv[w1 % 5])
        V = {"V111111": v, "V000000": v, "V011111": 2 * v, "V011110": 2 * v, "V000111": s * v}
        W = {"w0": F25(2 * w1), "w1": F25(w1)}
        T = {"t0": F25(1), "t1": F25(-1)}
    else:  # prime 21 (label swap of prime 30)
        v = F25(inv[w1 % 5])
        V = {"V111111": v, "V000000": v, "V000001": 2 * v, "V001100": 2 * v, "V001011": s * v}
        W = {"w0": F25(-2 * w1), "w1": F25(w1)}
        T = {"t0": F25(-1), "t1": F25(1)}
    for d in (V, W, T):
        for k, x in d.items():
            vals[name[k]] = x
    return vals


def ev_poly(pl, vals):
    tot = F25(0)
    for ex, c in pl.items():
        x = F25(c)
        for k, e in enumerate(ex):
            if e:
                x = x * vals[k] ** e
        tot = tot + x
    return tot


def statesum(P, lab, vals):
    specs = vertex_colouring_fn(P)
    tw = P.twisted()
    F = len(P.disks)
    tot = F25(0)
    for c in itertools.product(range(lab.m), repeat=F):
        x = F25(1)
        for d in range(F):
            x = x * vals[lab.W(c[d])]
            if tw[d]:
                x = x * vals[lab.T(c[d])]
        if x.iszero():
            continue
        for sp in specs:
            x = x * vals[lab.V(colour_at(lab, sp, c))]
            if x.iszero():
                break
        tot = tot + x
    return tot


def check():
    lab = OLab(2, [0, 1])
    gens, inst = build_ideal(lab, ("T", "U", "T1", "Lt"))
    # independent: round-25 hand templates (same variable names, validated in round26_nogo_oriented (a))
    from round25_statesum_equations import equations
    from round25_statesum_core import Labels
    slab = Labels(2)
    eqs = equations(slab, ("T", "U", "T1", "Lt"))
    sidx = {n: i for i, n in enumerate(slab.names)}
    ok = True
    for prime in (30, 21):
        for sgn in (1, -1):
            for w1 in (1, 2, 3, 4):
                vals = point(lab, prime, sgn, w1)
                bad = sum(1 for _, pl in gens if not ev_poly(pl, vals).iszero())
                # hand templates: terms are lists of (coeff, [var names...])? evaluate generically
                sv = [vals[lab.names.index(n)] for n in slab.names]
                bad2 = 0
                for lhs, rhs, tag in eqs:
                    if not (ev_terms(lhs, sv) - ev_terms(rhs, sv)).iszero():
                        bad2 += 1
                print(f"prime {prime} s-sign {sgn:+d} w1={w1}: automatic eqs violated {bad}/{len(gens)}, "
                      f"round-25 template eqs violated {bad2}/{len(eqs)}")
                ok &= (bad == 0 and bad2 == 0)
    # bubble weights
    from round26_nogo_oriented import bubble_weights
    B = bubble_weights(lab, inst)
    for prime in (30, 21):
        vals = point(lab, prime, 1, 1)
        sup = set()
        for k, col in enumerate(lab.orbits):
            if not vals[k].iszero():
                sup |= set(node_triads(lab, col))
        print(f"prime {prime}: supported triads {sorted(sup)}; B on them:",
              {t: ev_poly(B[t], vals) for t in sorted(sup)})
    return ok


def ev_terms(terms, sv):
    """round25_statesum_equations term lists: list of (coeff, monomial) where the
    monomial is a dict/tuple of variable indices (see that module)."""
    tot = F25(0)
    for term in terms:
        c, mono = term
        x = F25(c)
        for i in mono:
            x = x * sv[i]
        tot = tot + x
    return tot


def load_sample(rng):
    from round26_nogo_families import sample_polyhedra
    meta = {}
    for fn in ("round25_statesum_enum1.json", "round25_statesum_enum2.json"):
        for rec in json.load(open(os.path.join(HERE, "..", "results", fn))):
            meta[json.dumps(rec["disks"])] = rec
    return sample_polyhedra(rng), meta


def h_mod(P, q):
    """dim H_2(P;F_q) and dim H_1(P;F_q) (q prime) from the cellular chain complex."""
    F = len(P.disks)
    eidx = {e: k for k, e in enumerate(P.edges)}
    A = [[0] * F for _ in P.edges]
    for i, d in enumerate(P.disks):
        for x in d:
            A[eidx[abs(x)]][i] = (A[eidx[abs(x)]][i] + (1 if x > 0 else -1)) % q
    r2 = rank_mod(A, q)
    # boundary of edges: vertex_of_end
    V = P.nv
    B1 = [[0] * len(P.edges) for _ in range(V)]
    for k, e in enumerate(P.edges):
        u, w = P.vertex_of_end[(e, 0)], P.vertex_of_end[(e, 1)]
        B1[u][k] = (B1[u][k] - 1) % q
        B1[w][k] = (B1[w][k] + 1) % q
    r1 = rank_mod(B1, q)
    return F - r2, (len(P.edges) - r1) - r2


def rank_mod(A, q):
    A = [row[:] for row in A]
    r = 0
    ncol = len(A[0]) if A else 0
    for c in range(ncol):
        pr = next((i for i in range(r, len(A)) if A[i][c] % q), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], q - 2, q)
        A[r] = [x * iv % q for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % q:
                f = A[i][c]
                A[i] = [(x - f * y) % q for x, y in zip(A[i], A[r])]
        r += 1
    return r


def table():
    lab = OLab(2, [0, 1])
    rng = random.Random(26)
    sample, meta = load_sample(rng)
    rows = defaultdict(lambda: defaultdict(int))
    contractible_vals = defaultdict(list)
    allvals = {}
    for name, d in sample:
        P = Poly(d)
        if P.nv == 0:
            continue
        chi = P.nv - len(P.edges) + len(P.disks)
        h2_2, h1_2 = h_mod(P, 2)
        h2_3, h1_3 = h_mod(P, 3)
        h2_5, h1_5 = h_mod(P, 5)
        ntw = sum(P.twisted())
        z30 = statesum(P, lab, point(lab, 30, 1, 1))
        z30m = statesum(P, lab, point(lab, 30, -1, 1))
        z21 = statesum(P, lab, point(lab, 21, 1, 1))
        key = (chi, h1_2, h2_2, h1_3, h1_5)
        rows[key][(repr(z30), repr(z30m), repr(z21))] += 1
        allvals[name + str(len(allvals))] = (key, ntw, P.nv, repr(z30), repr(z30m), repr(z21))
        rec = meta.get(json.dumps(d))
        if rec is not None:   # exact integral homology and hom counts from round-25-statesum
            acyc = (chi == 1 and rec["H"]["b1"] == 0 and not rec["H"]["torsion_H1"] and rec["H"]["b2"] == 0
                    and all(v == 1 for v in rec["homs"].values()))
        else:                 # not enumerated: acyclic over F_2, F_3, F_5, F_7 (integral H_1 not computed)
            acyc = (chi == 1 and h1_2 == 0 and h1_3 == 0 and h1_5 == 0 and h_mod(P, 7)[1] == 0)
        if acyc:
            contractible_vals[(repr(z30), repr(z30m), repr(z21))].append((name, P.nv, ntw))
    print("key = (chi, dim H1(F2), dim H2(F2), dim H1(F3), dim H1(F5)) -> {(Z30(s), Z30(-s), Z21(s)): count}")
    for key in sorted(rows):
        print(" ", key, dict(rows[key]))
    print("chi = 1 and acyclic (enumerated: H_*(P;Z) = 0 and all hom counts to Z2,Z3,S3,A4 trivial;"
          " others: acyclic over F2,F3,F5,F7):")
    for v, lst in contractible_vals.items():
        nv2 = sum(1 for (_, nv, _) in lst if nv >= 2)
        print(f"  Z = {v}: {len(lst)} polyhedra ({nv2} with >= 2 vertices); e.g. {[x[0] for x in lst[:6]]}")
    return rows, contractible_vals


def moves_check(nsteps=40, seed=11):
    """Z is constant along random T/U/T1/Lt move sequences and Z(bubbled) = 0."""
    lab = OLab(2, [0, 1])
    rng = random.Random(seed)
    vals = point(lab, 30, 1, 1)
    bad = 0
    tested = 0
    for start in (Y7(), BING, ABALONE):
        P = Poly(start)
        z0 = statesum(P, lab, vals)
        for _ in range(nsteps):
            mv = all_moves(P, kinds=("T", "U", "T1", "Lt"))
            mv = [m for m in mv if True]
            if not mv:
                break
            cand = rng.choice(mv)[1]()
            if len(cand.disks) > 13:
                # move back towards smaller ones: choose another
                continue
            P = cand
            z = statesum(P, lab, vals)
            tested += 1
            if z != z0:
                bad += 1
        Q, _ = move_bubble(P, rng.choice(P.edges))
        zb = statesum(Q, lab, vals)
        print(f"start {len(start)}-disk polyhedron: Z = {z0}; {tested} moved versions checked; "
              f"Z(bubbled) = {zb}")
    print("move-invariance violations:", bad)
    return bad == 0


# ----------------------------------------------------------------------
# characteristic 2: the five type (ii) primes of the two-label ideal over F_2
# (Singular minAssGTZ over F_2; generators printed in research/round-26-nogo.md
# §7).  On all of them t = 1, w0 = w1 =: 1, and V is 0/1-valued:
CHAR2 = {
    1: ["V000111", "V011110", "V000000"],
    2: ["V111111", "V011110", "V001100", "V001011", "V000111", "V000000"],
    3: ["V111111", "V001100", "V001011", "V000000"],
    4: ["V111111", "V011110", "V000111", "V000000"],
    5: ["V111111", "V001100", "V001011"],
}


def char2_points(lab):
    pts = {}
    for k, ones in CHAR2.items():
        vals = [0] * lab.nvars
        for n in ones:
            vals[lab.names.index(n)] = 1
        for a in range(2):
            vals[lab.W(a)] = 1
            vals[lab.T(a)] = 1
        pts[k] = vals
    return pts


def char2():
    from round26_nogo_oriented import statesum_num, eval_poly
    lab = OLab(2, [0, 1])
    gens, inst = build_ideal(lab, ("T", "U", "T1", "Lt"))
    from round26_nogo_oriented import bubble_weights
    B = bubble_weights(lab, inst)
    pts = char2_points(lab)
    for k, vals in pts.items():
        bad = sum(1 for _, pl in gens if eval_poly(pl, vals, 2) != 0)
        sup = set()
        for i, col in enumerate(lab.orbits):
            if vals[i]:
                sup |= set(node_triads(lab, col))
        print(f"F_2 prime {k}: violated {bad}/{len(gens)}; supported {sorted(sup)}; "
              f"B = {[eval_poly(B[t], vals, 2) for t in sorted(sup)]}")
    groups = defaultdict(lambda: defaultdict(int))
    for fn in ("round25_statesum_enum1.json", "round25_statesum_enum2.json"):
        for rec in json.load(open(os.path.join(HERE, "..", "results", fn))):
            P = Poly(rec["disks"])
            if P.nv == 0:
                continue
            h2 = h_mod(P, 2)[0]
            zs = tuple(statesum_num(P, lab, pts[k], 2) for k in sorted(pts))
            groups[(rec["chi"], rec["H"]["b1"], tuple(rec["H"]["torsion_H1"]), h2)][zs] += 1
    print("(chi, b1, torsion H1, dim H2(F2)) -> {(Z_1..Z_5 mod 2): count}")
    for key in sorted(groups):
        print(" ", key, dict(groups[key]))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "check"
    if what == "check":
        ok = check()
        ok &= moves_check()
        sys.exit(0 if ok else 1)
    elif what == "table":
        table()
    elif what == "char2":
        char2()
