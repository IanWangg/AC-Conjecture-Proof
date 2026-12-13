#!/usr/bin/env python3
"""Round 26 `nogo`: second check of the two-label family table (report §4.2)
and of Lemma 4.1 (every mod-2 2-cycle contains an even number of twisted
2-cells).

For each of the ten families (Zero, M0, M1, D, Tr, E, O, E+M1, O+M0, E+O)
random points are drawn modulo p = 1000003 (random face weights, random
edge-gauge signs sigma: triads -> {+-1}, random admissible twist signs), the
state sum Z(P) is computed from scratch (round25_statesum_equations.statesum_num)
and compared with
  (a) the closed form of the family table, and
  (b) the closed formula of Theorem 4.3 (statesum's Conjecture 6)
on: the 306 enumerated polyhedra of round-25-statesum (results/round25_statesum_enum{1,2}.json),
the abalone, Bing's house, Y7, the FQW test surfaces, and bubbled / moved
versions (to create mod-2 cycles through twisted cells).
Each family point is also checked to satisfy all T- and U-equations (and T1,
L-tilde) exactly mod p.

usage: python3 -B round26_nogo_families.py
"""
from __future__ import annotations

import itertools
import json
import os
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import ABALONE, BING, Y7, Labels, Poly, all_moves  # noqa: E402
from round25_statesum_equations import equations, eval_terms, statesum_num  # noqa: E402
from round26_nogo_bubble import move_bubble  # noqa: E402

P_MOD = 1000003
NODES = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)]
HERE = os.path.dirname(os.path.abspath(__file__))


def inv(x):
    return pow(x % P_MOD, P_MOD - 2, P_MOD)


def node_triads(col):
    return [tuple(sorted(col[i] for i in nd)) for nd in NODES]


def family_point(lab, fam, rng):
    """Return (vals, predictor) with predictor(chi, h2) -> predicted Z mod p."""
    vals = [0] * lab.nvars
    w0 = rng.randrange(2, P_MOD - 2)
    w1 = rng.randrange(2, P_MOD - 2)
    if fam in ("E", "O", "E+M1", "O+M0", "E+O"):
        w1 = w0
    if fam == "Tr" and (w0 + w1) % P_MOD == 0:
        w1 += 1
    t = [rng.choice([1, P_MOD - 1]), rng.choice([1, P_MOD - 1])]
    triads = sorted({tuple(sorted(x)) for x in itertools.product(range(2), repeat=3)})
    sigma = {tr: rng.choice([1, P_MOD - 1]) for tr in triads}
    base = {}
    for k, col in enumerate(lab.orbits):
        tri = node_triads(col)
        even = all(sum(tr) % 2 == 0 for tr in tri)
        odd = all(sum(tr) % 2 == 1 for tr in tri)
        allz = all(c == 0 for c in col)
        allo = all(c == 1 for c in col)
        v = 0
        if fam == "M0" and allz:
            v = inv(w0)
        elif fam == "M1" and allo:
            v = inv(w1)
        elif fam == "D":
            v = inv(w0) if allz else (inv(w1) if allo else 0)
        elif fam == "Tr":
            v = inv(w0 + w1)
        elif fam == "E" and even:
            v = inv(w0)
        elif fam == "O" and odd:
            v = inv(w0)
        elif fam == "E+M1" and (even or allo):
            v = inv(w0)
        elif fam == "O+M0" and (odd or allz):
            v = inv(w0)
        elif fam == "E+O" and (even or odd):
            v = inv(w0)
        g = 1
        for tr in tri:
            g = g * sigma[tr] % P_MOD
        base[k] = v * g % P_MOD
    for k in range(lab.nV):
        vals[k] = base[k]
    vals[lab.W(0)], vals[lab.W(1)] = w0 % P_MOD, w1 % P_MOD
    if fam == "M0":
        t[0] = 1
    if fam == "M1":
        t[1] = 1
    if fam in ("D", "Tr", "E+M1", "O+M0", "E+O"):
        t = [1, 1]
    if fam == "E":
        t[0] = 1
    if fam == "O":
        t[1] = 1
    vals[lab.T(0)], vals[lab.T(1)] = t

    def pw(x, e):
        return pow(x % P_MOD, e, P_MOD) if e >= 0 else pow(inv(x), -e, P_MOD)

    def pred(chi, h2):
        if fam == "Zero":
            return 0
        if fam == "M0":
            return pw(w0, chi)
        if fam == "M1":
            return pw(w1, chi)
        if fam == "D":
            return (pw(w0, chi) + pw(w1, chi)) % P_MOD
        if fam == "Tr":
            return pw(w0 + w1, chi)
        if fam in ("E", "O"):
            return pow(2, h2, P_MOD) * pw(w0, chi) % P_MOD
        if fam in ("E+M1", "O+M0"):
            return (pow(2, h2, P_MOD) + 1) * pw(w0, chi) % P_MOD
        if fam == "E+O":
            return pow(2, h2 + 1, P_MOD) * pw(w0, chi) % P_MOD
        raise ValueError(fam)
    return vals, pred


def conj6(lab, vals, chi, h2):
    """Closed formula of Theorem 4.3 evaluated at vals."""
    name = {n: i for i, n in enumerate(lab.names)}
    V = lambda s: vals[name[s]]  # noqa: E731
    w0, w1 = vals[lab.W(0)], vals[lab.W(1)]

    def pw(x, e):
        return pow(x % P_MOD, e, P_MOD) if e >= 0 else pow(inv(x), -e, P_MOD)
    tot = V("V000000") * pw(w0, chi + 1)
    tot += V("V011111") * (pw(w0 + w1, chi + 1) - pw(w0, chi + 1) - pw(w1, chi + 1))
    tot += V("V111111") * pw(w1, chi + 1)
    tot += (pow(2, h2, P_MOD) - 1) * (V("V001100") + V("V011110") - 2 * V("V011111")) * pw(w1, chi + 1)
    return tot % P_MOD


def z2_cycles(P):
    """Basis of Z_2(P;F_2) = kernel of the mod-2 boundary map C_2 -> C_1."""
    F = len(P.disks)
    eidx = {e: k for k, e in enumerate(P.edges)}
    rows = []
    for e in P.edges:
        rows.append([0] * F)
    for i, d in enumerate(P.disks):
        for x in d:
            rows[eidx[abs(x)]][i] ^= 1
    # Gaussian elimination to reduced row echelon form
    A = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(F):
        pr = next((i for i in range(r, len(A)) if A[i][c]), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        for i in range(len(A)):
            if i != r and A[i][c]:
                A[i] = [x ^ y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(F) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * F
        v[fc] = 1
        for i, pc in enumerate(piv):
            if A[i][fc]:
                v[pc] = 1
        basis.append(v)
    return basis


def sample_polyhedra(rng):
    out = []
    for fn in ("round25_statesum_enum1.json", "round25_statesum_enum2.json"):
        for rec in json.load(open(os.path.join(HERE, "..", "results", fn))):
            out.append(("enum", rec["disks"]))
    out += [("abalone", ABALONE), ("Bing", BING), ("Y7", Y7())]
    try:
        from round25_statesum_tvpoly import test_polyhedra
        out += [(n, d) for n, d in test_polyhedra() if n not in ("abalone", "Bing", "Y7")]
    except Exception as exc:  # FQW data not present
        print("FQW test surfaces skipped:", exc)
    # bubbled and moved versions of small ones
    extra = []
    for name, d in out[:60]:
        P = Poly(d)
        e = rng.choice(P.edges)
        Q, _ = move_bubble(P, e, tuple(rng.sample(range(3), 3)))
        if len(Q.disks) <= 9:
            extra.append((name + "+bub", Q.disks))
        mv = all_moves(P, kinds=("T", "U"))
        if mv:
            R = rng.choice(mv)[1]()
            if len(R.disks) <= 9:
                extra.append((name + "+mv", R.disks))
    return out + extra


def main():
    rng = random.Random(2026)
    lab = Labels(2)
    fams = ["Zero", "M0", "M1", "D", "Tr", "E", "O", "E+M1", "O+M0", "E+O"]
    # 1. every family point solves all local equations
    eqs = equations(lab, ("T", "U", "T1", "Lt"))
    for fam in fams:
        for _ in range(3):
            vals, _ = family_point(lab, fam, rng)
            bad = sum(1 for lhs, rhs, tag in eqs if eval_terms(lhs, vals, P_MOD) != eval_terms(rhs, vals, P_MOD))
            if bad:
                print("family", fam, "violates", bad, "equations")
                return 1
    print(f"all 10 families satisfy all {len(eqs)} T/U/T1/Lt equations at 3 random points each")
    polys = sample_polyhedra(rng)
    nlem = 0
    ncyc = 0
    ntw = 0
    mism_a = mism_b = 0
    ncheck = 0
    for name, d in polys:
        P = Poly(d)
        tw = P.twisted()
        basis = z2_cycles(P)
        for c in basis:
            ncyc += 1
            if any(a & b for a, b in zip(c, tw)):
                ntw += 1
            if sum(a & b for a, b in zip(c, tw)) % 2:
                nlem += 1
                print("LEMMA 4.1 VIOLATED on", name, c, tw)
        h2 = len(basis)
        chi = P.euler
        for fam in fams:
            vals, pred = family_point(lab, fam, rng)
            z = statesum_num(P, lab, vals, P_MOD)
            ncheck += 1
            if z != pred(chi, h2):
                mism_a += 1
                print("TABLE MISMATCH", fam, name)
            if z != conj6(lab, vals, chi, h2):
                mism_b += 1
                print("FORMULA MISMATCH", fam, name)
    print(f"polyhedra: {len(polys)}; mod-2 cycle basis vectors checked: {ncyc} "
          f"({ntw} of them contain twisted 2-cells); Lemma 4.1 violations: {nlem}")
    print(f"family evaluations: {ncheck}; table mismatches: {mism_a}; Theorem 4.3 formula mismatches: {mism_b}")
    return 1 if (nlem or mism_a or mism_b) else 0


if __name__ == "__main__":
    sys.exit(main())
