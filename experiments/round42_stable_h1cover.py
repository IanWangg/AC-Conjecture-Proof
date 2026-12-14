#!/usr/bin/env python3
"""Round 42 `stable` (research/round-42-stable.md, Theorem 2.1(1),(4)): homology of index-2 subgroups of Gamma(P).

For a contractible special polyhedron P with tw = k and an epimorphism phi: Gamma -> Z/2 (determined by
eps_i = phi(W_i) on the twisted roots; phi = 0 on the untwisted cell words), compare dim H_1(ker phi; F_p) with its
value for Gamma = (Z/2)^{*k}, where ker phi = (Z/2)^{*2(k-m)} * F_{m-1}, m = |eps|:
    p = 2: 2k - m - 1;   p odd or rational: m - 1.
Theorem 2.1 says the F_2 excess is always 0 (Smith theory).  Presentation of Gamma: round38_stable_freeproof.presentation,
Tietze eliminations as in round41_stable_alexander.py, Reidemeister-Schreier with transversal {1, s}.

  python3 -B round42_stable_h1cover.py orient FILE.lt[.gz]            # phi = w only, p = 2, 3, rational
  python3 -B round42_stable_h1cover.py all FILE.lt[.gz] [--max N]      # every phi, p = 2, 3, 5, 7, 11, 13
Lines "tw V code".
"""
import gzip
import itertools
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round41_stable_alexander as AL  # noqa: E402
from round38_stable_freeproof import presentation  # noqa: E402

BIGP = 1000003


def rank_mod(M, p):
    M = [[x % p for x in r] for r in M]
    rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if pr is None:
            continue
        M[rk], M[pr] = M[pr], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(x * inv) % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def solve_phi(gens, U, W, eps):
    idx = {x: i for i, x in enumerate(gens)}
    rows = []
    for u, rhs in [(u, 0) for u in U] + [(w, e) for w, e in zip(W, eps)]:
        r = [0] * len(gens)
        for y in u:
            r[idx[abs(y)]] ^= 1
        rows.append(r + [rhs])
    n = len(gens)
    piv = []
    rk = 0
    for c in range(n):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    for r in rows[rk:]:
        if r[-1]:
            return None
    sol = [0] * n
    for i, c in enumerate(piv):
        sol[c] = rows[i][-1]
    return {x: sol[idx[x]] for x in gens}


def kernel_matrix(gens, rels, phi):
    n, krels = AL.rs_kernel(gens, rels, phi)
    M = [[0] * n for _ in krels]
    for i, r in enumerate(krels):
        for y in r:
            M[i][abs(y) - 1] += 1 if y > 0 else -1
    return n, M


def main():
    mode, fn = sys.argv[1], sys.argv[2]
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 10 ** 9
    op = gzip.open if fn.endswith(".gz") else open
    stats = Counter()
    per_class = Counter()
    nlines = 0
    for li, ln in enumerate(op(fn, "rt")):
        if li >= mx:
            break
        p = ln.split()
        if len(p) < 4:
            continue
        nlines += 1
        k = int(p[0])
        g, unt, tw, tree = presentation(" ".join(p[2:]))
        assert len(tw) == k
        gens, U2, W2 = AL.tietze(g, [list(u) for u in unt], [list(x) for x in tw])
        rels = U2 + [AL.red(x + x) for x in W2]
        if mode == "orient":
            w, _ = AL.solve_w(gens, U2, W2)
            n, M = kernel_matrix(gens, rels, w)
            ex = tuple((n - rank_mod(M, q)) - (k - 1) for q in (2, 3, BIGP))
            stats[(int(p[1]), k) + ex] += 1
            continue
        ms = set()
        for eps in itertools.product((0, 1), repeat=k):
            m = sum(eps)
            if m == 0:
                continue
            phi = solve_phi(gens, U2, W2, eps)
            assert phi is not None
            n, M = kernel_matrix(gens, rels, phi)
            e2 = (n - rank_mod(M, 2)) - (2 * k - m - 1)
            odd = [q for q in (3, 5, 7, 11, 13) if (n - rank_mod(M, q)) - (m - 1) > 0]
            stats[(m, e2, min(odd) if odd else 0)] += 1
            if odd:
                ms.add(m)
        per_class[tuple(sorted(ms))] += 1
    print("%s: %d classes" % (fn, nlines))
    if mode == "orient":
        print("(V, k, excess over k-1 at p=2, p=3, rational): classes")
        for key in sorted(stats):
            print("  %s: %d" % (key, stats[key]))
        return
    print("(m, F2 excess, least odd prime p <= 13 with excess (0: none)): (class, phi) pairs")
    for key in sorted(stats):
        print("  %s: %d" % (key, stats[key]))
    print("per class: the set of m with an odd-prime excess (empty: no index-2 excess at p <= 13)")
    for key in sorted(per_class):
        print("  %s: %d" % (key, per_class[key]))


if __name__ == "__main__":
    main()
