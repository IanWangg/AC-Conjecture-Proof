#!/usr/bin/env python3
# Round 41, track exact (research/round-41-exact.md §1.4): closure component sizes (C lines) against certified balls (CERT lines).
# usage: round41_exact_sizecmp.py SIG CERTOUT
# compare the closure's component sizes (C lines: size, full) with the certified cap-L balls (CERT lines)
import sys
from collections import Counter
cert = {}
for ln in open(sys.argv[2]):
    if ln.startswith('CERT '):
        f = ln.split(); W, s = f[2], f[4]
        st = f[-1] if f[-1] in ('EXACT',) else ('MISSING' if 'MISSING' in ln else '?')
        nb = int(f[f.index('ball') + 1]); cert[(W, s)] = (nb, 'EXACT' in ln.split())
cnt = Counter()
for ln in open(sys.argv[1]):
    if not ln.startswith('C '): continue
    f = ln.split(); W, s = f[2], f[3]; size = int(f[f.index('size') + 1]); full = f[f.index('full') + 1] == '1'
    if (W, s) not in cert: continue
    nb, ex = cert[(W, s)]
    cnt['P3 lines'] += 1
    if not ex: cnt['not certified'] += 1; continue
    if full: cnt['closure budget-full (component = part of the ball)'] += 1
    elif size == nb: cnt['exact: component = certified ball'] += 1
    elif size == nb + 1: cnt['exact: component = ball + start word'] += 1
    else: cnt['size differs %+d' % (size - nb)] += 1
print(dict(cnt))
