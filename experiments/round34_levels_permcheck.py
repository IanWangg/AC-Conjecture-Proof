#!/usr/bin/env python3
"""Round 34 (levels): independent check of a permutation quotient of a flip cokernel M_m(W, c) = <x,y | W c, c^m>.
Evaluates W c and c^m on explicit permutations (cycle notation, points 1..n), checks that both are the identity,
that c is not, and computes the order of the generated group by closure.
Usage: python3 -B round34_levels_permcheck.py W c m N "PERM_X" "PERM_Y"
"""
import sys, re

def parse(s, n):
    p = list(range(n + 1))
    for cyc in re.findall(r'\(([^)]*)\)', s):
        pts = [int(v) for v in cyc.replace(' ', '').split(',') if v]
        for i, a in enumerate(pts):
            p[a] = pts[(i + 1) % len(pts)]
    return tuple(p)

def mul(p, q):          # first p then q (GAP convention: i^(pq) = (i^p)^q)
    return tuple(q[p[i]] for i in range(len(p)))

def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)

def ev(w, gx, gy):
    m = {'x': gx, 'X': inv(gx), 'y': gy, 'Y': inv(gy)}
    r = tuple(range(len(gx)))
    for ch in w:
        r = mul(r, m[ch])
    return r

def main():
    W, c, m, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    gx, gy = parse(sys.argv[5], n), parse(sys.argv[6], n)
    idp = tuple(range(n + 1))
    r1, r2, cc = ev(W + c, gx, gy), ev(c * m, gx, gy), ev(c, gx, gy)
    G = {idp}; frontier = [idp]
    while frontier:
        nf = []
        for g in frontier:
            for h in (gx, gy):
                k = mul(g, h)
                if k not in G:
                    G.add(k); nf.append(k)
        frontier = nf
    print('W c trivial:', r1 == idp, '| c^m trivial:', r2 == idp, '| c nontrivial:', cc != idp, '| group order:', len(G))

main()
