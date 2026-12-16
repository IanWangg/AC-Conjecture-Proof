#!/usr/bin/env python3
"""Round 52 en §3.3: skeleton counts of closure class sets across n.  The skeleton of a frozen class word W (C lines of a
signature, field 2) is its cyclic run sequence with every x/X-run of length >= T replaced by a marker (y/Y-runs and short
x-runs kept), canonical up to rotation and inversion.  For signature files of Cl(n, c), Cl(n+1, c), ... the script reports the
number of skeletons, how many have the same number of classes in every file, and the varying ones (first 12).
usage: round52_en_skelcount.py T SIG [SIG ...]"""
import sys, re
from collections import Counter
def runs_cyclic(w):
    k = 0
    while k < len(w) and w[k] == w[-1]: k += 1
    if k == len(w): return [(w[0], len(w))]
    v = w[k:] + w[:k]
    return [(m.group()[0], len(m.group())) for m in re.finditer(r'x+|X+|y+|Y+', v)]
sw = {'x':'X','X':'x','y':'Y','Y':'y'}
def skel(w, T):
    r = runs_cyclic(w)
    key = [(c, l if (c in 'yY' or l < T) else 0) for c, l in r]
    ki = [(sw[c], l) for c, l in reversed(key)]
    best = None
    for k in (key, ki):
        for i in range(len(k)):
            t = tuple(k[i:] + k[:i])
            if best is None or t < best: best = t
    return best
T = int(sys.argv[1])
cnts = []
for fn in sys.argv[2:]:
    C = Counter()
    for l in open(fn):
        if l.startswith('C '): C[skel(l.split()[2], T)] += 1
    cnts.append(C)
keys = set().union(*cnts)
const = sum(1 for k in keys if len({c[k] for c in cnts}) == 1)
print(f'T={T}: skeletons {len(keys)}; per-file skeleton counts {[len(c) for c in cnts]}; skeletons with the same class count in all files {const}')
var = [k for k in keys if len({c[k] for c in cnts}) > 1]
for k in sorted(var, key=lambda k: [c[k] for c in cnts])[:12]:
    print('  ', ''.join(c * l if l else c + '*' for c, l in k), [c[k] for c in cnts])
