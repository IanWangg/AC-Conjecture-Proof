#!/usr/bin/env python3
"""Round 38 twinf: frozen-family BFS in G_W.  Explore cyclic words v ~ start^{+-1} in G_W (W frozen) by relator-piece
substitutions: a rotation of v starting with a prefix A of a rotation R = AB of W^{+-1} becomes B^-1 (rest).  Length cap L.
Stops when a target word (up to rotation/inversion) is met; prints the path (each step is an exact substitution)."""
import sys, time, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import cred, inv, ccanon
W, start, L, BUDGET = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
targets = {ccanon(t): t for t in sys.argv[5].split(',')}
rots = lambda w: [w[i:] + w[:i] for i in range(len(w))]
RW = rots(W) + rots(inv(W))
n = len(W)
pref = collections.defaultdict(list)   # prefix -> replacement (inverse of the rest)
for R in RW:
    for k in range(1, n):
        pref[R[:k]].append(inv(R[k:]))
s0 = ccanon(start); par = {s0: None}; fr = [s0]; t0 = time.time(); hit = None
while fr and hit is None and len(par) < BUDGET:
    nf = []
    for v in fr:
        lv = len(v)
        kmin = max(1, (lv + n - L + 1) // 2)
        for vr in rots(v) + rots(inv(v)):
            for k in range(kmin, min(n, lv + 1)):
                for rep in pref.get(vr[:k], ()):
                    w2 = cred(rep + vr[k:])
                    if not w2 or len(w2) > L: continue
                    c = ccanon(w2)
                    if c in par: continue
                    par[c] = v; nf.append(c)
                    if c in targets: hit = c; break
                if hit: break
            if hit: break
        if hit: break
    fr = nf
    print('# level done: states %d frontier %d %.0fs' % (len(par), len(fr), time.time() - t0), flush=True)
if hit:
    path = []; c = hit
    while c is not None: path.append(c); c = par[c]
    print('HIT', targets[hit], 'path length', len(path) - 1)
    for p in reversed(path): print('  ', p)
else:
    print('no target reached; states', len(par), 'complete' if not fr else 'budget/cap hit')
