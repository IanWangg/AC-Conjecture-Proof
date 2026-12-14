#!/usr/bin/env python3
"""Round 36 `orbifold`: dihedral hom counts of Gamma(P) from the homology of the 2^k - 1 double covers.

Proposition 5.2 of research/round-36-orbifold.md.  Let P be a contractible special polyhedron with twisted cells
f_1..f_k, Gamma = Gamma(P), p an odd prime and D_p the dihedral group of order 2p.  Every phi in
Hom(Gamma, Z/2) = F_2^k (phi <-> J = {f twisted : phi(boundary f) = 1}) has an index-2 kernel, and
    |Hom(Gamma, D_p)| = 1 + p * sum_{phi != 0} p^{dim H_1(ker phi; F_p)},
    dim H_1(ker phi; F_p) = |J| - 1 + h_J,   h_J = dim H_2(P_J; F_p) >= 0,
where P_J is the double cover of P branched at the cone points of the cells in J.  Hence
|Hom(Gamma, D_p)| >= (1 + p)^k with equality iff every h_J vanishes.

This script computes, for each class of an .lt file ("tw V code", round35_stable_mm --dumptw), all phi by linear
algebra over F_2, dim H_1(ker phi; F_p) by Reidemeister-Schreier and rank mod p, checks dim >= |J| - 1, and
prints the predicted |Hom(Gamma, D_p)|.  With --check FILE (orbtest output "tw V s3 d5 s4 a5 stage", same line
order) it compares the prediction for p = 3 with the exact backtracking count |Hom(Gamma, S_3)| of
round36_orbifold_mm (S_3 = D_3), and for p = 5 with the capped D_5 count (exact when <= 6^tw).

With --integral it also computes H_1(ker phi; Z) for every phi != 0 and compares with the values for
Gamma = (Z/2)^{*k}, namely Z^{|J|-1} + (Z/2)^{2(k-|J|)}; a deviation certifies that Gamma is not free.

  python3 -B round36_orbifold_dncover.py LT_FILE [--maxtw 4] [--primes 3,5,7] [--check ORBTEST_OUT] [--limit N]
          [--integral [--verbose]]
"""
import argparse
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402
from round35_stable_cover import spanning_tree, face_words  # noqa: E402
from round27_nullsector_core import snf_diag  # noqa: E402


def rank_mod(rows, ncols, p):
    """rank of an integer matrix (list of rows) over F_p, by Gaussian elimination."""
    M = [[x % p for x in r] for r in rows]
    rank = 0
    col = 0
    nr = len(M)
    while rank < nr and col < ncols:
        piv = None
        for i in range(rank, nr):
            if M[i][col]:
                piv = i
                break
        if piv is None:
            col += 1
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], p - 2, p)
        M[rank] = [(x * inv) % p for x in M[rank]]
        for i in range(nr):
            if i != rank and M[i][col]:
                c = M[i][col]
                M[i] = [(a - c * b) % p for a, b in zip(M[i], M[rank])]
        rank += 1
        col += 1
    return rank


def hom_to_z2(g, rels):
    """basis of {phi in F_2^g : phi(r) = 0 for r in rels} (rels: words as lists of +-(i+1))."""
    rows = []
    for wd in rels:
        r = 0
        for x in wd:
            r ^= 1 << (abs(x) - 1)
        rows.append(r)
    # row-reduce over F_2 (bitmasks), then read off the null space
    piv = {}
    for r in rows:
        for c, pr in piv.items():
            if r >> c & 1:
                r ^= pr
        if r:
            c = r.bit_length() - 1
            for c2 in list(piv):
                if piv[c2] >> c & 1:
                    piv[c2] ^= r
            piv[c] = r
    free = [c for c in range(g) if c not in piv]
    basis = []
    for fc in free:
        v = 1 << fc
        for c, pr in piv.items():
            if pr >> fc & 1:
                v |= 1 << c
        basis.append(v)
    return basis


def kernel_relation_matrix(g, rels, phi):
    """Reidemeister-Schreier relation matrix of the abelianisation of ker phi (index 2), columns x_{i,c}."""
    t = (phi & -phi).bit_length() - 1  # a generator with phi = 1; transversal {1, x_t}
    ncols = 2 * g  # Schreier generator x_{i,c} -> column 2 i + c
    rows = []
    for wd in rels:
        for c0 in (0, 1):
            row = [0] * ncols
            c = c0
            for x in wd:
                i = abs(x) - 1
                ph = phi >> i & 1
                if x > 0:
                    row[2 * i + c] += 1
                    c ^= ph
                else:
                    c ^= ph
                    row[2 * i + c] -= 1
            assert c == c0
            rows.append(row)
    tr = [0] * ncols
    tr[2 * t] = 1  # x_{t,0} = 1 * x_t * (x_t)^{-1} = 1
    rows.append(tr)
    return rows, ncols


def h1_kernel_dim(g, rels, phi, p):
    """dim_F_p H_1(ker phi) for the index-2 subgroup ker phi of <x_1..x_g | rels>, phi a bitmask (phi != 0)."""
    rows, ncols = kernel_relation_matrix(g, rels, phi)
    return ncols - rank_mod(rows, ncols, p)


def h1_kernel_int(g, rels, phi):
    """H_1(ker phi; Z) as (rank, sorted torsion invariants)."""
    rows, ncols = kernel_relation_matrix(g, rels, phi)
    d = snf_diag(rows)
    r = len([x for x in d if x != 0])
    return ncols - r, tuple(sorted(abs(x) for x in d if abs(x) not in (0, 1)))


INTEGRAL = False


def analyse(code, primes):
    V, pa, pe = decode(code)
    fcs = faces(V, pa, pe)
    twl = [int(t) for _, t in fcs]
    k = sum(twl)
    tree, nv = spanning_tree(V, pa)
    assert nv == V
    g, words = face_words(V, pa, fcs, tree)
    rels = [w + w if t else w for w, t in zip(words, twl)]
    basis = hom_to_z2(g, [w for w, t in zip(words, twl) if not t])
    assert len(basis) == k, (len(basis), k)  # Hom(Gamma, Z/2) = F_2^k
    twisted_words = [w for w, t in zip(words, twl) if t]
    out = {}
    for p in primes:
        total = 1
        hsum = Counter()
        for m in range(1, 1 << k):
            phi = 0
            for b in range(k):
                if m >> b & 1:
                    phi ^= basis[b]
            J = sum(sum(phi >> (abs(x) - 1) & 1 for x in w) % 2 for w in twisted_words)
            d = h1_kernel_dim(g, rels, phi, p)
            assert J >= 1 and d >= J - 1, (J, d)  # Proposition 5.2: h_J = d - (J - 1) >= 0
            hsum[d - (J - 1)] += 1
            total += p * p ** d
        out[p] = (total, dict(hsum))
    if INTEGRAL:
        # for Gamma = (Z/2)^{*k}: H_1(ker phi) = Z^{|J|-1} + (Z/2)^{2(k-|J|)}; any deviation certifies NOT FREE
        dev = []
        for m in range(1, 1 << k):
            phi = 0
            for b in range(k):
                if m >> b & 1:
                    phi ^= basis[b]
            J = sum(sum(phi >> (abs(x) - 1) & 1 for x in w) % 2 for w in twisted_words)
            got = h1_kernel_int(g, rels, phi)
            if got != (J - 1, (2,) * (2 * (k - J))):
                dev.append((J, got))
        out["int"] = dev
    return k, V, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--maxtw", type=int, default=4)
    ap.add_argument("--primes", default="3,5")
    ap.add_argument("--check", default=None)
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--integral", action="store_true",
                    help="also H_1(ker phi; Z) for all phi != 0 against the free values (NOT FREE certificates)")
    a = ap.parse_args()
    global INTEGRAL
    INTEGRAL = a.integral
    primes = [int(x) for x in a.primes.split(",")]
    chk = None
    if a.check:
        chk = [ln.split() for ln in open(a.check) if ln.strip() and ln.split()[0].lstrip("-").isdigit()]
        chk = [list(map(int, r)) for r in chk if len(r) == 7]
    stats = Counter()
    hist = Counter()
    n = 0
    ci = 0
    for ln in open(a.inp):
        parts = ln.split()
        if len(parts) < 4:
            continue
        tw = int(parts[0])
        if tw > a.maxtw:
            continue
        code = " ".join(parts[2:])
        k, V, out = analyse(code, primes)
        assert k == tw
        free = all(all(h == 0 for h in out[p][1]) for p in primes)
        hist[(k, free)] += 1
        if a.integral:
            stats["integral: NOT FREE certified" if out["int"] else "integral: consistent with free"] += 1
            if out["int"] and a.verbose:
                print("  line %d: tw %d V %d: double covers deviating from free (|J|, H_1): %s"
                      % (n + 1, k, V, out["int"][:3]))
        if chk is not None:
            r = chk[ci]
            ci += 1
            assert r[0] == tw and r[1] == V, (r, tw, V)
            if 3 in out:
                stats["S3 compared"] += 1
                stats["S3 agree" if out[3][0] == r[2] else "S3 DISAGREE"] += 1
            if 5 in out and r[3] >= 0:
                cap5 = 6 ** tw
                pred = out[5][0] if out[5][0] <= cap5 else cap5 + 1
                stats["D5 compared"] += 1
                stats["D5 agree" if pred == r[3] else "D5 DISAGREE"] += 1
        n += 1
        if n >= a.limit:
            break
    print("%s: %d classes (tw <= %d), primes %s" % (os.path.basename(a.inp), n, a.maxtw, primes))
    print("  (tw, all h_J = 0 for these primes) -> count:", dict(sorted(hist.items())))
    print("  checks:", dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
