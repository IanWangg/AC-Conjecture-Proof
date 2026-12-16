#!/usr/bin/env python3
"""Round 54 `stable` (research/round-54-stable.md, section 3.2): every class of a class list has an A5 and an S5
witness line in a BCERT file (the lines themselves are checked by Round 48's round48_stable_bcheck.py).

  python3 -B round54_stable_certcover.py LT CERT
"""
import sys
lt, cert = sys.argv[1], sys.argv[2]
codes = []
for l in open(lt):
    p = l.split()
    c = []
    for t in p[2:]:
        if not t.lstrip('-').isdigit():
            break
        c.append(t)
    codes.append(' '.join(c))
have = {}
for l in open(cert):
    if not l.startswith('BCERT'):
        continue
    kind = l.split()[1]
    code = l.split('code=', 1)[1].strip()
    grp = 'A5' if 'A5' in kind else 'S5'
    have.setdefault(code, set()).add(grp)
miss = [c for c in codes if have.get(c, set()) != {'A5', 'S5'}]
print('%s: %d classes, %d with A5 and S5 certificate lines, %d missing' % (lt, len(codes), len(codes) - len(miss), len(miss)))
