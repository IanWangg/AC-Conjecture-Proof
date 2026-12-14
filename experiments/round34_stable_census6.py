#!/usr/bin/env python3
"""Round 34 `stable`: dimension-0 functions of the rank-6 multiplicity-free commutative self-dual fusion rings.

Input: the ring list of round34_stable_rings6.cpp (one ring per line: non-unit triads as digit triples).
For each ring: det M (M = sum_a N_a^2; Round 32's criterion: a dimension-0 function mod p exists only if p | det M),
the exact mod-p search for every odd prime factor (Round 32's dims_mod_p: d_0 = 1, all d_a != 0, d a ring
homomorphism, sum d_a^2 = 0), the non-trivial Z/2-gradings, the Frobenius-Perron dimensions (numpy), and whether
the ring is a Deligne product of two smaller rings (a relabelling L = A x B with N = N_A (x) N_B).

  python3 -B round34_stable_census6.py RINGS.txt [--json OUT]
"""
import argparse
import itertools
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round32_stable_rings import ring_N, dims_mod_p, graded  # noqa: E402
from round32_stable_ringdet import det, factor  # noqa: E402


def parse(line):
    return [tuple(int(ch) for ch in t) for t in line.split()]


def fp_dims(N, r):
    """Frobenius-Perron dimensions: the Perron eigenvector of sum_a N_a (positive, normalised d_0 = 1)."""
    A = sum(np.array(N[a], dtype=float) for a in range(r))
    w, v = np.linalg.eig(A)
    k = int(np.argmax(w.real))
    vec = np.abs(v[:, k].real)
    return [float(x / vec[0]) for x in vec]


def is_product(N, r):
    """search for a factorisation r = m*n (m, n >= 2) as a product ring; returns (m, n) or None."""
    for m in range(2, r):
        if r % m:
            continue
        n = r // m
        if n < 2:
            continue
        # labels of the product: (i, j), unit (0, 0); try all bijections fixing 0 (r <= 6: 120 maps)
        pairs = [(i, j) for i in range(m) for j in range(n)]
        for perm in itertools.permutations(range(1, r)):
            mp = {0: (0, 0)}
            for k, x in enumerate(perm):
                mp[k + 1] = pairs[x]
            if None in mp.values():
                continue
            # factor rings: A on (i,0), B on (0,j)
            inv = {v: k for k, v in mp.items()}
            if any((i, 0) not in inv for i in range(m)) or any((0, j) not in inv for j in range(n)):
                continue
            ok = True
            for a in range(r):
                for b in range(r):
                    for c in range(r):
                        (ia, ja), (ib, jb), (ic, jc) = mp[a], mp[b], mp[c]
                        na = N[inv[(ia, 0)]][inv[(ib, 0)]][inv[(ic, 0)]]
                        nb = N[inv[(0, ja)]][inv[(0, jb)]][inv[(0, jc)]]
                        if N[a][b][c] != na * nb:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                return (m, n)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rings")
    ap.add_argument("--r", type=int, default=6)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    r = a.r
    out = []
    for k, line in enumerate(open(a.rings)):
        if not line.strip():
            continue
        T = parse(line)
        N = ring_N(r, T)
        M = [[sum(N[x][b][y] * N[x][y][c] for x in range(r) for y in range(r)) for c in range(r)] for b in range(r)]
        D = det(M)
        ps = sorted(set(factor(D)))
        hits = {}
        for p in ps:
            if p > 2:
                s = dims_mod_p(N, r, p)
                if s:
                    hits[p] = s
        gr = graded(r, T)
        fp = fp_dims(N, r)
        prod = is_product(N, r)
        rec = dict(idx=k, triads=["".join(map(str, t)) for t in T], detM=D, primes=ps, hits=hits,
                   graded=gr, fp=[round(x, 4) for x in fp], product=prod)
        out.append(rec)
        print("ring %2d  %s\n   det M = %d = %s   FP dims %s   graded %s   product %s"
              % (k, " ".join(rec["triads"]), D, "*".join(map(str, factor(D))) if D else "0",
                 rec["fp"], len(gr), prod))
        for p, s in hits.items():
            print("   p = %d: %d dimension-0 functions, e.g. %s" % (p, len(s), s[:4]))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
