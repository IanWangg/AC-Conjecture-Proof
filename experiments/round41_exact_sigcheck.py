#!/usr/bin/env python3
# Round 41, track exact (research/round-41-exact.md §3): streaming check of a (possibly large) V20b closure signature: every T(2,.) end state (E line)
# has its reflection in D = <REF, -I> (|D| = 12, REF of experiments/round39_undirected_run.sh for v20b); counts; classes of an older signature
# contained in this one.  usage: round41_exact_sigcheck.py NEWSIG OLDSIG
import sys
from collections import Counter
REF = "1,3,0,-1;-1,0,1,1;-1,0,0,-1"
gens = [tuple(map(int, g.split(','))) for g in REF.split(';')] + [(-1, 0, 0, -1)]
def mul(a, b): return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
D = {(1, 0, 0, 1)}
while True:
    new = {mul(a, g) for a in D for g in gens} | D
    if new == D: break
    D = new
assert len(D) == 12, len(D)
sig, old = sys.argv[1], sys.argv[2]
cnt = Counter(); types = Counter(); cls = set(); refl = Counter()
for ln in open(sig):
    t = ln[:2]
    if t == 'E ':
        f = ln.split(); m = tuple(map(int, f[3].split(','))); cnt['E lines'] += 1; types[f[2]] += 1; refl[f[3]] += 1
        if m not in D: cnt['OUTSIDE D'] += 1; print('OUTSIDE', ln.strip())
    elif t == 'C ':
        f = ln.split(); cnt['C lines'] += 1; cls.add(f[2])
    elif t == 'N ':
        cnt['N lines'] += 1
cnt['classes with a component'] = len(cls)
oc = set()
for ln in open(old):
    if ln[:2] == 'C ': oc.add(ln.split()[2])
cnt['old classes'] = len(oc); cnt['old classes not in new'] = len(oc - cls)
print('#', dict(cnt)); print('# end-state types', dict(types)); print('# reflections', dict(refl))
