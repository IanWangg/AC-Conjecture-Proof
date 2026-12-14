#!/usr/bin/env python3
"""Round 42, track exact: Proposition E0 certificates without balls (research/round-42-exact.md §1.5).
For every distinct P3 pair (W, s) (W P3, not a proper power; s = the component's minimal word, |s| <= 60) the full (length-unrestricted)
set DR(s) of Dehn-reduced partners is enumerated by round41_exact_dr.Rel.DR (Theorem DR (b), proved under P3).  If |DR(s)| = 1, every
partner t of s lies in the undirected ball of cap max(|s|, |t|) of s (Proposition E0), so the closure's component of s (which contains
the cap-L ball of s, |s| <= L) is the exact set of partners of length <= L, for every L.  Pairs with |DR(s)| >= 2 are written as
"W u0 v CMAX BUDGET" lines (u0 a shortest Dehn-reduced partner) for `open42 --mincap`, which gives the joining cap K (exact for L >= K).
Progress lines every 10,000 pairs (cumulative counts), so a chunk stopped by its time limit still reports what it certified.
usage: round42_exact_drcert.py PAIRS MINCAPFILE   (PAIRS: lines "W s")"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel
from collections import Counter
inp, mc = sys.argv[1], open(sys.argv[2], 'w')
cnt = Counter()
for ln in open(inp):
    f = ln.split()
    if len(f) < 2 or f[0].startswith('#'): continue
    W, s = f[0], f[1]
    R = Rel(W)
    if R.pp or not R.p3: cnt['not P3 / proper power'] += 1; continue
    u, shapes, nM = R.DR(s, None)
    k = len(shapes); cnt['pairs'] += 1; cnt['|DR| = %d' % min(k, 4)] += 1
    if any('brick' in sh for v in shapes for sh in shapes[v]): cnt['brick-wall partner'] += 1
    if k > 1:
        vs = sorted(shapes, key=lambda v: (len(v), v)); u0 = vs[0]
        for v in vs[1:]:
            mc.write('%s %s %s %d 3000000\n' % (W, u0, v, max(len(u0), len(v)) + R.estar))
        mc.flush()
        print('DRFULL', W, s, k, ' '.join('%s:%s' % (v, '+'.join(sorted(shapes[v]))) for v in vs))
    if cnt['pairs'] % 10000 == 0: print('# progress', dict(cnt)); sys.stdout.flush()
print('# drcert:', dict(cnt))
