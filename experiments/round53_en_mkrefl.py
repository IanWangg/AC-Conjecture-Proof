#!/usr/bin/env python3
# Round 53 en (research/round-53-en.md §1.4, §3): candrefl input for the OPEN lines of a pslsep/permsep output.
# usage: python3 round53_en_mkrefl.py OPENFILE SIGNATURE > refl.in ; candrefl < refl.in   (candrefl = experiments/round52_en_candrefl.cpp)
# emit candrefl input 'W t F1;F2;...' for the OPEN lines of a pslsep output, frames from signature C lines (coset field)
import sys
from collections import defaultdict
psl, sig = sys.argv[1], sys.argv[2]
fr = defaultdict(list)
for l in open(sig):
    if l.startswith('C '):
        f = l.split(); c = f[f.index('coset') + 1]
        if c not in fr[f[2]]: fr[f[2]].append(c)
W = None
for l in open(psl):
    f = l.split()
    if not l.startswith(' '): W = f[0]; continue
    if f[1] == 'OPEN': print(W, f[0], ';'.join(fr[W]))
