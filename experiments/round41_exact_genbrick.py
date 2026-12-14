#!/usr/bin/env python3
# Round 41, track exact (research/round-41-exact.md §1.3): synthetic brick-wall validation lines.  usage: round41_exact_genbrick.py SIG N SEED MAXCAP
# synthetic brick-wall test pairs: inner layers I_1..I_k (k = 1, 2) built exhaustively/randomly, M = middle curve, v = inner boundary,
# u in GL(M) (outer layer); output lines "W u CAP BUDGET L" (L = max(|u|,|v|), CAP = L + Estar) and the expected partner v
import sys, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, cyc_reduce, winv, canon
random.seed(int(sys.argv[3])); sig = sys.argv[1]; nwant = int(sys.argv[2]); maxcap = int(sys.argv[4])
Ws = []; seen = set()
for ln in open(sig):
    if ln.startswith('C '):
        W = ln.split()[2]
        if W not in seen: seen.add(W); Ws.append(W)
random.shuffle(Ws)
def inner_bricks(R, k):
    """random consistent chains of k inner bricks I_j = g h t c^-1 t'^-1 (pieces g, h, t), closed cyclically; yields (M, v)"""
    n, m = R.n, R.m
    lo, hi = n - R.P4, n // 2
    opts = []
    for r in R.R:
        for lg in range(1, m + 1):
            for lh in range(1, m + 1):
                for lt in range(1, m + 1):
                    for lt0 in range(1, m + 1):
                        lc = n - lg - lh - lt - lt0
                        if lc < lo or lc > hi: continue
                        g, h, t = r[:lg], r[lg:lg + lh], r[lg + lh:lg + lh + lt]
                        t0 = winv(r[n - lt0:])
                        if not all(p in R.pieces for p in (g, h, t, t0)): continue
                        c = winv(r[lg + lh + lt:lg + lh + lt + lc])
                        opts.append((t0, g, h, t, c))
    by_t0 = {}
    for o in opts: by_t0.setdefault(o[0], []).append(o)
    res = []
    if k == 1:
        for o in opts:
            if o[0] == o[3]: res.append((o[1] + o[2], o[4]))
    else:
        for o in opts:
            for o2 in by_t0.get(o[3], []):
                if o2[3] == o[0]: res.append((o[1] + o[2] + o2[1] + o2[2], o[4] + o2[4]))
    return res
out = 0
for W in Ws:
    R = Rel(W)
    if R.pp or not R.p3: continue
    n = R.n
    for k in (1, 2):
        cands = inner_bricks(R, k)
        random.shuffle(cands)
        for M, v in cands[:30]:
            M = cyc_reduce(M); v = cyc_reduce(v)
            if not M or not v or not R.is_dehn_reduced(v): continue
            us = R.GL(M, topmax=R.P2, botmin=max(1, n - R.P4), botmax=n // 2, topmin=2)
            us = [u for u in us if u and R.is_dehn_reduced(u) and canon(u) != canon(v)]
            if not us: continue
            u = random.choice(us)
            L = max(len(u), len(v)); cap = L + R.estar
            if cap > maxcap: continue
            print(W, u, cap, 3000000, L, '#expect', canon(v), 'k', k)
            out += 1
            break
        if out >= nwant: break
    if out >= nwant: break
print('# generated', out, file=sys.stderr)
