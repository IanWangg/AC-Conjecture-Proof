#!/usr/bin/env python3
"""Round 27 `nullsector`: exact verification of the null-sector points (Fibonacci mod 5,
Ver_7^+) against THREE independent derivations of the local move equations, the bubble
weights, a cross-check of two state-sum implementations, and move invariance.

  (i)   automatic equations read off generic move instances (round26_nogo_oriented.build_ideal;
        moves T, U, T1, Lt), evaluated exactly in GF(p^2);
  (ii)  round-25 hand templates (round25_statesum_equations.equations; T, U, T1, Lt);
  (iii) King's relations BE, N, L~ as hand-coded in round25_kingtv_core.king_ideal (variables
        matched through King's S4-classes as in round26_nogo_kingcmp), with t := the point's t
        (t^2 = 1 holds);
  (iv)  bubble weights B(tau) on the supported triads;
  (v)   state sums: this round's backtracking evaluator (round27_nullsector_core.statesum) versus
        the first implementation (round25_statesum_core.Poly + round26_nogo_oriented colourings,
        brute force), on the small polyhedra of the test set;
  (vi)  invariance along random T/U/T1/Lt move sequences (round25_statesum_core moves) and
        Z(bubbled P) = 0 (round26_nogo_bubble.move_bubble).

usage: python3 -B experiments/round27_nullsector_verify.py [fib5|ver7|all]
"""
from __future__ import annotations

import itertools
import random
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import (GF, SP, Point, canon, fib5_point, ver7_point,  # noqa: E402
                                     statesum, test_set, node_triads)


def ev_dict_poly(F, pl, vals):
    """pl: {exponent tuple: int coeff}; vals: list of GF elements."""
    tot = 0
    for ex, c in pl.items():
        x = F(c)
        for k, e in enumerate(ex):
            if e:
                x = F.mul(x, F.pow(vals[k], e))
        tot = F.add(tot, x)
    return tot


def vals_for_names(pt, names):
    """value list in the order of a list of variable names V<canon>, w<i>, t<i>."""
    F = pt.F
    out = []
    for n in names:
        if n.startswith("V"):
            col = tuple(int(ch) for ch in n[1:])
            assert canon(col) == col
            out.append(pt.V(col))
        elif n.startswith("w"):
            out.append(pt.w[int(n[1:])])
        elif n.startswith("t"):
            out.append(pt.t[int(n[1:])])
        else:
            raise ValueError(n)
    return out


def check_automatic(pt):
    from round26_nogo_oriented import OLab, build_ideal, bubble_weights
    lab = OLab(pt.m, list(range(pt.m)))
    gens, inst = build_ideal(lab, ("T", "U", "T1", "Lt"))
    vals = vals_for_names(pt, lab.names)
    bad = {}
    for kind, pl in gens:
        if ev_dict_poly(pt.F, pl, vals) != 0:
            bad[kind] = bad.get(kind, 0) + 1
    counts = {}
    for kind, _ in gens:
        counts[kind] = counts.get(kind, 0) + 1
    B = bubble_weights(lab, inst)
    Bv = {t: ev_dict_poly(pt.F, pl, vals) for t, pl in B.items()}
    return counts, bad, Bv


def check_templates(pt):
    from round25_statesum_core import Labels
    from round25_statesum_equations import equations
    lab = Labels(pt.m)
    eqs = equations(lab, ("T", "U", "T1", "Lt"))
    vals = vals_for_names(pt, lab.names)
    F = pt.F
    bad = {}
    cnt = {}

    def ev(terms):
        tot = 0
        for c, mono in terms:
            x = F(c)
            for i in mono:
                x = F.mul(x, vals[i])
            tot = F.add(tot, x)
        return tot
    for lhs, rhs, tag in eqs:
        cnt[tag[0]] = cnt.get(tag[0], 0) + 1
        if ev(lhs) != ev(rhs):
            bad[tag[0]] = bad.get(tag[0], 0) + 1
    return cnt, bad


def check_king(pt):
    from round25_kingtv_core import ColourSet, VarTable, king_ideal, dedupe
    from round26_nogo_oriented import OLab
    m = pt.m
    Fc = ColourSet(list(range(m)))
    VT = VarTable(Fc)
    kg = dedupe(king_ideal(VT, which=("BE", "N", "L")))
    lab = OLab(m, list(range(m)))
    vals_lab = vals_for_names(pt, lab.names)
    vm = {}
    for key in VT.Wclasses:
        col = tuple(Fc.labels[i] for i in key)
        vm[VT.Widx[key]] = vals_lab[lab.V(col)]
    for o in VT.worbs:
        c = Fc.labels[o]
        vm[VT.widx[o]] = pt.w[c]
        vm[VT.tidx[o]] = pt.t[c]
    F = pt.F
    bad = {}
    cnt = {}
    for tag, _x, Pl in kg:
        kind = tag if isinstance(tag, str) else str(tag)
        cnt[kind] = cnt.get(kind, 0) + 1
        tot = 0
        for mono, c in Pl.items():
            x = F(int(c))
            for i, e in mono:
                x = F.mul(x, F.pow(vm[i], e))
            tot = F.add(tot, x)
        if tot != 0:
            bad[kind] = bad.get(kind, 0) + 1
    return cnt, bad


def statesum_first(P_disks, pt):
    """first implementation: round25_statesum_core.Poly (vertex arcs, twistedness) and
    round26_nogo_oriented.vertex_colouring_fn / colour_at, brute force over all colourings."""
    from round25_statesum_core import Poly
    from round26_nogo_oriented import OLab, vertex_colouring_fn, colour_at
    P = Poly(P_disks)
    lab = OLab(pt.m, list(range(pt.m)))
    specs = vertex_colouring_fn(P)
    tw = P.twisted()
    F = pt.F
    tot = 0
    for c in itertools.product(range(pt.m), repeat=len(P.disks)):
        x = 1
        for i, ci in enumerate(c):
            x = F.mul(x, pt.w[ci])
            if tw[i]:
                x = F.mul(x, pt.t[ci])
        if x == 0:
            continue
        for sp in specs:
            col = colour_at(lab, sp, c)
            x = F.mul(x, pt.V(col))
            if x == 0:
                break
        tot = F.add(tot, x)
    return tot


def check_statesums(pt, maxdisks):
    mism = 0
    n = 0
    for name, d, meta in test_set(fqw_max=3):
        if len(d) > maxdisks:
            continue
        P = SP(d, name)
        if P.nv == 0:
            continue
        z1 = statesum(P, pt)
        z2 = statesum_first(d, pt)
        n += 1
        if z1 != z2:
            mism += 1
            print("  STATE-SUM MISMATCH", name, pt.F.fmt(z1), pt.F.fmt(z2))
    return n, mism


def check_moves(pt, seed=27, nsteps=25, maxdisks=12):
    from round25_statesum_core import Poly, all_moves, ABALONE, BING, Y7
    from round26_nogo_bubble import move_bubble
    rng = random.Random(seed)
    bad = 0
    tested = 0
    bubbles = []
    for start in (Y7(), BING, ABALONE):
        P = Poly(start)
        z0 = statesum(SP(P.disks), pt)
        for _ in range(nsteps):
            mv = all_moves(P, kinds=("T", "U", "T1", "Lt"))
            cand = rng.choice(mv)[1]()
            if len(cand.disks) > maxdisks:
                continue
            P = cand
            z = statesum(SP(P.disks), pt)
            tested += 1
            if z != z0:
                bad += 1
        Q, _ = move_bubble(P, rng.choice(P.edges))
        bubbles.append(pt.F.fmt(statesum(SP(Q.disks), pt)))
    return tested, bad, bubbles


def run(pt, maxdisks):
    F = pt.F
    print(f"== point {pt.name} over GF({F.p}^{F.deg}); w = {[F.fmt(x) for x in pt.w]}, "
          f"t = {[F.fmt(x) for x in pt.t]}")
    sup = pt.supported_triads()
    print("  supported triads:", ["".join(map(str, t)) for t in sup])
    print("  bubble weights (direct formula):", {"".join(map(str, t)): F.fmt(pt.bubble(t)) for t in sup})
    D = 0
    for a in range(pt.m):
        D = F.add(D, F.mul(pt.w[a], pt.w[a]))
    print("  sum_a w(a)^2 =", F.fmt(D))
    cnt, bad, Bv = check_automatic(pt)
    print(f"  (i) automatic equations: {cnt}; violated: {bad or 'none'}")
    print("      automatic bubble weights on head triads:", {"".join(map(str, t)): F.fmt(v) for t, v in Bv.items() if tuple(sorted(t)) in sup})
    cnt, bad2 = check_templates(pt)
    print(f"  (ii) round-25 hand templates: {cnt}; violated: {bad2 or 'none'}")
    cnt, bad3 = check_king(pt)
    print(f"  (iii) King's relations (round25_kingtv_core): {cnt}; violated: {bad3 or 'none'}")
    n, mism = check_statesums(pt, maxdisks)
    print(f"  (v) two state-sum implementations on {n} polyhedra (<= {maxdisks} disks): mismatches {mism}")
    tested, badm, bubs = check_moves(pt)
    print(f"  (vi) {tested} moved polyhedra: invariance violations {badm}; Z(bubbled) = {bubs}")
    ok = not bad and not bad2 and not bad3 and mism == 0 and badm == 0
    print("  ALL CHECKS PASSED" if ok else "  SOME CHECK FAILED")
    return ok


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    ok = True
    if what in ("fib5", "all"):
        for w1 in (1, 3):
            for sgn in (1, -1):
                ok &= run(fib5_point(w1=w1, sgn=sgn), maxdisks=9)
    if what in ("ver7", "all"):
        for (sgn, e2, e3) in [(1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1), (1, -1, -1)]:
            ok &= run(ver7_point(w2=5, sgn=sgn, e2=e2, e3=e3), maxdisks=7)
        # negative control: the inconsistent sign choice must violate the T-equations
        F = ver7_point().F
        pt = ver7_point(w2=5, sgn=1, e2=1, e3=1)
        bad = Point(pt.F, 3, {k: (F.neg_t[v] if k in ((0, 1, 1, 2, 2, 1), (0, 1, 1, 2, 2, 2)) else v)
                              for k, v in pt.Vc.items() if canon(k) == k and v}, pt.w, pt.t, "Ver7-bad")
        cnt, badT, _ = check_automatic(bad)
        print("negative control (V011221, V011222 sign-flipped alone): automatic equations violated:", badT)
        ok &= bool(badT)
    sys.exit(0 if ok else 1)
