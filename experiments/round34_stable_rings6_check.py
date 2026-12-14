#!/usr/bin/env python3
"""Round 34 `stable`: independent Python re-count of multiplicity-free commutative self-dual fusion rings
(second check of round34_stable_rings6.cpp).  Different code path: backtracking over the triads in
lexicographic order, each associativity equation (a,b,c,d) checked as soon as all its entries are decided;
non-degeneracy (N_a N_b != 0) and canonical form with Round 32's round32_stable_rings.canon_T / associative.

  python3 -B round34_stable_rings6_check.py R
"""
import itertools
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round32_stable_rings import canon_T, ring_N, associative  # noqa: E402


def main():
    r = int(sys.argv[1])
    T = list(itertools.combinations_with_replacement(range(1, r), 3))
    tidx = {t: i for i, t in enumerate(T)}

    def ent(a, b, c):                      # ('c', value) or ('t', triad index)
        s = tuple(sorted((a, b, c)))
        if s[0] == 0:
            return ('c', 1 if s[1] == s[2] else 0)
        return ('t', tidx[s])
    buckets = [[] for _ in T]
    for a, b, c, d in itertools.product(range(r), repeat=4):
        L = [(ent(a, b, e), ent(e, c, d)) for e in range(r)]
        R = [(ent(b, c, e), ent(a, e, d)) for e in range(r)]
        idx = [x[1] for pr in L + R for x in pr if x[0] == 't']
        if not idx:
            continue
        buckets[max(idx)].append((L, R))
    x = [0] * len(T)

    def val(e):
        return e[1] if e[0] == 'c' else x[e[1]]
    found = set()
    nodes = 0
    t0 = time.time()

    def rec(k):
        nonlocal nodes
        if k == len(T):
            Tset = [T[i] for i in range(len(T)) if x[i]]
            N = ring_N(r, Tset)
            if not all(any(N[a][b][c] for c in range(r)) for a in range(r) for b in range(r)):
                return
            assert associative(N, r)
            found.add(canon_T(r, Tset))
            return
        for v in (0, 1):
            x[k] = v
            nodes += 1
            ok = True
            for L, R in buckets[k]:
                if sum(val(p) * val(q) for p, q in L) != sum(val(p) * val(q) for p, q in R):
                    ok = False
                    break
            if ok:
                rec(k + 1)
        x[k] = 0
    rec(0)
    print("rank %d: %d rings (nodes %d, %.1fs)" % (r, len(found), nodes, time.time() - t0))
    for t in sorted(found):
        print(" ".join("".join(map(str, tr)) for tr in t))


if __name__ == "__main__":
    main()
