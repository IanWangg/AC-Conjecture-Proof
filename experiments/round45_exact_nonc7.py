#!/usr/bin/env python3
"""Round 45, track exact (research/round-45-exact.md section 3): the closure lines whose class is not C(7) (P6 >= n), by C(k).
Usage: python3 experiments/round45_exact_nonc7.py PKFILE LINESFILE OUT   (OUT: distinct pairs "W s C(k)"; prints line/pair counts)."""
import sys
from collections import Counter
pkf, linesf, out = sys.argv[1], sys.argv[2], sys.argv[3]
typ = {}
for ln in open(pkf):
    f = ln.split()
    d = {f[i]: f[i+1] for i in range(2, len(f)-1, 2)}
    n = int(d['n']); P = [0] + [int(d['m'])] + [int(d['P%d' % k]) for k in range(2, 8)]
    if int(d['pp']): t = 'pp'
    elif P[6] < n: t = 'C7'
    else:
        k = max(j for j in range(2, 8) if P[j-1] < n) if P[1] < n else 1
        t = 'C(%d)' % k
    if t not in ('C7',): typ[f[1]] = t
cnt = Counter(); seen = set(); dist = Counter()
with open(out, 'w') as fo:
    for ln in open(linesf):
        W, s = ln.split()
        t = typ.get(W)
        if t is None: continue
        cnt[t] += 1
        if (W, s) in seen: continue
        seen.add((W, s)); dist[t] += 1
        fo.write('%s %s %s\n' % (W, s, t))
print('lines', dict(cnt), 'total', sum(cnt.values()))
print('distinct', dict(dist), 'total', sum(dist.values()))
