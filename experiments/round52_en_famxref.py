#!/usr/bin/env python3
"""Round 52 en §2.3: cross-reference the OPEN candidates of round52_en_permsep.cpp with the end states of raised-cap
closures of the same n: a candidate (W, t) that is an end state 'E W|t' of class W in Cl(n, c) lies in Fam(W, [s]) (the
closure joined it to the node by AC moves inside the family).  Also tallies the separated candidates by degree.
usage: round52_en_famxref.py PERMSEP_OUT LABEL:SIG [LABEL:SIG ...]"""
import sys, os
from collections import Counter, defaultdict
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'round51_en_whitehead.py')).read().split("if __name__ == '__main__':")[0]
exec(src)
out = sys.argv[1]
ends = {}
for a in sys.argv[2:]:
    lab, sig = a.split(':', 1)
    d = defaultdict(set)
    for l in open(sig):
        if l.startswith('E '):
            W, t = l.split()[1].split('|'); d[W].add(canon(t))
    ends[lab] = d
tal = Counter(); openlist = []; W = None
for line in open(out):
    f = line.split()
    if not f: continue
    if not line.startswith(' '): W = f[0]; tal['classes'] += 1; continue
    t = f[0]; tal['candidates'] += 1
    if f[1] == 'sep': tal[f'separated by S_{f[2]}'] += 1; continue
    hit = [lab for lab in ends if t in ends[lab].get(W, ())]
    if hit: tal['open, end state of class W at raised cap (in the family): first ' + hit[0]] += 1
    else:
        tal[f'open, not met (length {len(t)})'] += 1; openlist.append((W, t))
for k, v in sorted(tal.items()): print(f'{k}: {v}')
print('# open and not met (first 40):')
for W, t in openlist[:40]: print(W, t)
