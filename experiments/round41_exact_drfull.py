#!/usr/bin/env python3
# Round 41, track exact (research/round-41-exact.md §1.5): full Dehn-reduced partner sets of the pairs of a ballwords input file;
# writes "W u0 v CMAX BUDGET" lines (u0 = a shortest Dehn-reduced partner) for open41 --mincap.  usage: round41_exact_drfull.py INPUT MINCAPFILE
# full (length-unrestricted) Dehn-reduced partner sets of the P3 pairs of a certify input; mincap lines for the nontrivial ones
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, canon
from collections import Counter
inp, mc = sys.argv[1], open(sys.argv[2], 'w')
cache = {}; cnt = Counter()
for ln in open(inp):
    f = ln.split()
    if not f or f[0].startswith('#'): continue
    W, s = f[0], f[1]
    if W not in cache:
        if len(cache) > 3000: cache.clear()
        cache[W] = Rel(W)
    R = cache[W]
    if R.pp or not R.p3: continue
    u, shapes, nM = R.DR(s, None)
    k = len(shapes); cnt['pairs'] += 1; cnt['|DR| = %d' % min(k, 4)] += 1
    if k > 1:
        vs = sorted(shapes, key=lambda v: (len(v), v)); u0 = vs[0]
        cnt['shortest DR word unique' if len(vs[1]) > len(u0) else 'several shortest DR words'] += 1
        for v in vs[1:]:
            mc.write('%s %s %s %d 3000000\n' % (W, u0, v, max(len(u0), len(v)) + R.estar))
        print('DRFULL', W, s, k, ' '.join('%s:%s' % (v, '+'.join(sorted(shapes[v]))) for v in vs))
print('#', dict(cnt))
