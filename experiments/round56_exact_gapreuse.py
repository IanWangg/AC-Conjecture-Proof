#!/usr/bin/env python3
"""Round 56, track exact (research/round-56-exact.md 1.1, 3.3): reuse known permutation actions of G_W (SEP lines of
round56_exact_lowidx.g / round48_exact_permsep.cpp) on further words of the same relator.  usage: TRIPLES SEPFILE... ; prints a SEP
line (same format, checked by round48_exact_sepcheck.py) for each triple W u v separated by a known action of G_W, NOREUSE on stderr."""
import sys
def perm_of(word, X, Y):
    k = len(X); Xi = [0] * k; Yi = [0] * k
    for i in range(k): Xi[X[i]] = i; Yi[Y[i]] = i
    g = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}; p = list(range(k))
    for c in word:
        q = g[c]; p = [q[p[i]] for i in range(k)]
    return p
def ct(p):
    seen = [False] * len(p); t = []
    for i in range(len(p)):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            t.append(l)
    return sorted(t)
reps = {}
for fn in sys.argv[2:]:
    for l in open(fn):
        f = l.split()
        if not f or f[0] != 'SEP': continue
        ix = f.index('X'); iy = f.index('Y')
        X = [int(a) for a in f[ix + 1:iy]]; Y = [int(a) for a in f[iy + 1:]]
        reps.setdefault(f[2], []).append((X, Y))
for l in open(sys.argv[1]):
    W, u, v = l.split()
    for X, Y in reps.get(W, []):
        if ct(perm_of(u, X, Y)) != ct(perm_of(v, X, Y)):
            print('SEP W', W, 'u', u, 'v', v, 'k', len(X), 'X', *X, 'Y', *Y); break
    else: print('NOREUSE', W, u, v, file=sys.stderr)
