#!/usr/bin/env python3
"""Round 34 `stable`: beyond homology of the branched orientation double cover P~ (lead for Q1).

For every class with tw(P) = 2 in an `mm --dump` code file: P~ is untwisted with H_1(P~; Z) = Z
(round34_stable_twist.py).  Take the generator phi of H^1(P~; Z) = Z and the n-fold cyclic covers P~_n
(vertices (v, k mod n), edge e shifts k by phi(e)); report H_1(P~_n; Z) (Smith normal form).  The torsion
is |prod_{zeta^n = 1, zeta != 1} Delta(zeta)| for the Alexander polynomial Delta of pi_1(P~) -> Z, i.e. a
first invariant of P~ (and of the homology solid torus M~(P)) beyond homology.  Histogram per component.

  python3 -B round34_stable_alex.py CODES [--n 2,3,4,5] [--limit N] [--tw 2]
"""
import argparse
import os
import sys
from collections import Counter
from fractions import Fraction
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round34_stable_twist import decode, faces, edge_even, cover, homology  # noqa: E402


def int_kernel_vector(R, g):
    """primitive integer vector spanning the right kernel of R (rank g-1 assumed) by Gauss over Q."""
    M = [[Fraction(x) for x in row] for row in R]
    piv = []
    r = 0
    for c in range(g):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(g) if c not in piv]
    assert len(free) == 1, (len(free), g)
    fc = free[0]
    v = [Fraction(0)] * g
    v[fc] = Fraction(1)
    for i, c in enumerate(piv):
        v[c] = -M[i][fc]
    den = 1
    for x in v:
        den = den * x.denominator // gcd(den, x.denominator)
    w = [int(x * den) for x in v]
    gg = 0
    for x in w:
        gg = gcd(gg, abs(x))
    return [x // gg for x in w]


def cyclic_cover(V, partner, perm, phi_half, n):
    P2 = [-1] * (4 * V * n)
    M2 = [None] * (4 * V * n)
    for k in range(n):
        for h in range(4 * V):
            v, sl = h // 4, h % 4
            h2 = partner[h]
            k2 = (k + phi_half[h]) % n
            P2[4 * (v + k * V) + sl] = 4 * (h2 // 4 + k2 * V) + h2 % 4
            M2[4 * (v + k * V) + sl] = list(perm[h])
    return n * V, P2, M2


def analyse(V, pa, pe, ns):
    fcs = faces(V, pa, pe)
    tw = sum(t for _, t in fcs)
    we = edge_even(V, pa, pe)
    V2, P2, M2 = cover(V, pa, pe, we)
    f2 = faces(V2, P2, M2)
    assert not any(t for _, t in f2)
    # spanning tree of the singular graph of P~
    edges = {}
    for h in range(4 * V2):
        if h < P2[h]:
            edges[h] = len(edges)
    parent = {0: None}
    st = [0]
    tree = set()
    while st:
        v = st.pop()
        for s in range(4):
            h = 4 * v + s
            u = P2[h] // 4
            if u not in parent:
                parent[u] = v
                tree.add(min(h, P2[h]))
                st.append(u)
    assert len(parent) == V2, "cover disconnected"
    gens = [h for h in edges if h not in tree]
    gidx = {h: i for i, h in enumerate(gens)}
    g = len(gens)
    R = []
    words = []
    for cyc, _ in f2:
        row = [0] * g
        wd = []
        for (cv, ci, co) in cyc:
            h = 4 * cv + co
            h2 = P2[h]
            if h < h2 and h in gidx:
                row[gidx[h]] += 1
                wd.append(gidx[h] + 1)
            elif h2 < h and h2 in gidx:
                row[gidx[h2]] -= 1
                wd.append(-(gidx[h2] + 1))
        R.append(row)
        words.append(wd)
    phi = int_kernel_vector(R, g)
    phi_half = [0] * (4 * V2)
    for h in range(4 * V2):
        h2 = P2[h]
        if h < h2 and h in gidx:
            phi_half[h] = phi[gidx[h]]
        elif h2 < h and h2 in gidx:
            phi_half[h] = -phi[gidx[h2]]
    out = []
    for n in ns:
        V3, P3, M3 = cyclic_cover(V2, P2, M2, phi_half, n)
        f3 = faces(V3, P3, M3)
        b0, b1, tors, b2 = homology(V3, P3, M3, f3)
        out.append((n, b0, b1, tors))
    return tw, out, (g, words)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("codes")
    ap.add_argument("--n", default="2,3,4,5")
    ap.add_argument("--limit", type=int, default=10 ** 9)
    ap.add_argument("--tw", type=int, default=2)
    ap.add_argument("--gap", default=None, help="write GAP presentations of pi_1(P~) for classes with trivial torsion")
    a = ap.parse_args()
    gapf = open(a.gap, "w") if a.gap else None
    if gapf:
        gapf.write("RES := [];;\n")
    ns = [int(x) for x in a.n.split(",")]
    hist = Counter()
    cnt = 0
    for ln in open(a.codes):
        if not ln.strip():
            continue
        V, pa, pe = decode(ln)
        if sum(t for _, t in faces(V, pa, pe)) != a.tw:
            continue
        tw, out, (g, words) = analyse(V, pa, pe, ns)
        hist[tuple((n, b0, b1, tors) for n, b0, b1, tors in out)] += 1
        if gapf and all(not x[3] for x in out):
            rel = ",".join("[" + ",".join(map(str, w)) + "]" for w in words if w)
            gapf.write("Add(RES, [%d, %d, [%s]]);;\n" % (cnt, g, rel))
        cnt += 1
        if cnt >= a.limit:
            break
    if gapf:
        gapf.close()
    print("%s: %d classes with tw = %d" % (os.path.basename(a.codes), cnt, a.tw))
    for k, c in sorted(hist.items(), key=lambda x: -x[1]):
        print("  %5d  %s" % (c, "  ".join("n=%d: b0=%d b1=%d tors=%s" % x for x in k)))


if __name__ == "__main__":
    main()
