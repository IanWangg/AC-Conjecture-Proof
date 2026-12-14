#!/usr/bin/env python3
"""Round 38 twinf: (K_adj) separations for one word W.  Base partners t (Theorem T base key) and non-base-key T(2,.) words
t' (|det(ab t', ab W)| = 1, |t'| <= ELL) of W itself.  For each pair (t', t), search SL(2,p) representations of G_W
(a over conjugacy-class representatives, b over SL(2,p), W(a,b) = I) with tr t'(a,b) != tr t(a,b); then t' is conjugate to
neither t nor t^-1 in G_W.  Output: MAT lines in the format of round36_coord_sepcheck.py."""
import sys, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import *
W = sys.argv[1]; ELL = int(sys.argv[2]); PRIMES = [int(z) for z in sys.argv[3].split(',')]
TL = {7: torus_list(7, ELL), 5: torus_list(5, ELL)}
other = []
base = [(P, t) for P, t, F, n in partners(W, TL, other)]
cands = sorted(set((P, ccanon(t)) for P, t, k, n in other))
print('# W', W, 'base partners', base, 'candidates', len(cands), flush=True)
def sl2(p):
    return [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a*d - b*c) % p == 1]
def mul(x, y, p):
    return ((x[0]*y[0] + x[1]*y[2]) % p, (x[0]*y[1] + x[1]*y[3]) % p, (x[2]*y[0] + x[3]*y[2]) % p, (x[2]*y[1] + x[3]*y[3]) % p)
def inv(x, p):
    return (x[3] % p, (-x[1]) % p, (-x[2]) % p, x[0] % p)
def ev(w, A, B, p):
    d = {'x': A, 'X': inv(A, p), 'y': B, 'Y': inv(B, p)}
    r = (1, 0, 0, 1)
    for ch in w: r = mul(r, d[ch], p)
    return r
sols = []
for p in PRIMES:
    G = sl2(p)
    # a up to conjugacy: one representative per (trace) class is not enough in general; use all a with a fixed set of reps
    reps = {}
    for g in G:
        tr = (g[0] + g[3]) % p
        reps.setdefault((tr, g[1] == 0 and g[2] == 0, g[1] % p == 0), g)
    for a in reps.values():
        for b in G:
            if ev(W, a, b, p) == (1, 0, 0, 1):
                sols.append((p, a, b))
print('# SL(2,p) solutions used:', len(sols), flush=True)
lines = []; unsep = []
for P, tc in cands:
    for Pb, t in base:
        found = None
        for p, a, b in sols:
            u = ev(tc, a, b, p); v = ev(t, a, b, p)
            if (u[0] + u[3]) % p != (v[0] + v[3]) % p:
                found = (p, a, b); break
        if found:
            p, a, b = found
            lines.append('MAT kadj %s %s %s S %d %s %s' % (W, tc, t, p, ','.join(map(str, a)), ','.join(map(str, b))))
        else:
            unsep.append((tc, t))
for l in lines: print(l)
print('# separated pairs:', len(lines), ' unseparated pairs:', len(unsep))
for u in unsep[:20]: print('# UNSEP', *u)
