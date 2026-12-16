#!/usr/bin/env python3
"""Round 45, track exact (research/round-45-exact.md section 2.4): census of the C(7) \\ P3 closure lines by sigma_max = floor(L/(n - P3)).
Usage: python3 experiments/round45_exact_census.py PKFILE LINESFILE L   (PKFILE = round44_exact_pk output "PK W n .. m .. P2 .. ..";
LINESFILE = closure component lines "W s"). Categories: ge = 2P2 >= n; ltK = 2P2 < n and sigma_max = K (lt2 and below: Theorem S range)."""
import sys
from collections import Counter
# census: C(7)\P3 lines with 2P2 < n by sigma_max = floor(L/(n-P3)), per closure
pkf, linesf, L = sys.argv[1], sys.argv[2], int(sys.argv[3])
cat = {}
for ln in open(pkf):
    f = ln.split(); d = dict(zip(f[2::2], map(int, f[3::2])))
    n = d['n']
    if d['pp'] or 2 * d['P3'] < n or d['P6'] >= n: continue
    if 2 * d['P2'] >= n: cat[f[1]] = 'ge'; continue
    cat[f[1]] = 'lt%d' % (L // (n - d['P3']))
cl = Counter(); cp = Counter(); seen = set(); tot = 0
for ln in open(linesf):
    tot += 1
    W, s = ln.split()
    c = cat.get(W)
    if c is None: continue
    cl[c] += 1
    if (W, s) not in seen: seen.add((W, s)); cp[c] += 1
print('lines', tot, 'C7-P3 by sigma_max (lines):', dict(sorted(cl.items())), 'pairs:', dict(sorted(cp.items())))
