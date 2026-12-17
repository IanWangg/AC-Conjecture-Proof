#!/usr/bin/env python3
"""Round 55 `stable` (research/round-55-stable.md, sections 3.3-3.4): every class of a class list has an A5 witness
line in a BCERT file (the lines themselves are checked by Round 48's round48_stable_bcheck.py).  Round 54's
round54_stable_certcover.py asks for A5 and S5 lines; this asks for A5 only.

  python3 -I -B round55_stable_a5cover.py LT CERT
"""
import sys
lt, cert = sys.argv[1], sys.argv[2]
codes = []
for l in open(lt):
    p = l.split()
    if not p:
        continue
    c = []
    for t in p[2:]:
        if not t.lstrip('-').isdigit():
            break
        c.append(t)
    codes.append(' '.join(c))
have = set()
for l in open(cert):
    if not l.startswith('BCERT'):
        continue
    kind = l.split()[1]
    if 'A5' in kind:
        have.add(l.split('code=', 1)[1].strip())
miss = [c for c in codes if c not in have]
print('%s: %d classes (%d distinct), %d with an A5 certificate line, %d missing' %
      (lt, len(codes), len(set(codes)), len(codes) - len(miss), len(miss)))
