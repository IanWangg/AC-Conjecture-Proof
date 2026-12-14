#!/usr/bin/env python3
"""Round 36, track torus: split the FAMOPEN cases of a run into cases already decided in Round 35
(results/round35_closure_famsep.txt: case keys (W, u, v) up to cyclic permutation and inversion of each word, and the
order of u, v) and new cases.  Writes a GAP case file (format of experiments/round35_closure_famcases.py) with the new
cases only.  Usage: python3 round36_torus_famnew.py R35FAMSEP OUT.g RUN.txt [RUN.txt ...]
Prints, for every old case, the Round 35 section in which its FAMOPEN line occurs."""
import sys

def inv(w): return w[::-1].swapcase()
def canon(w):
    c = []
    for v in (w, inv(w)):
        c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c) if c else ''
def key(W, u, v):
    a, b = canon(u), canon(v)
    return (canon(W),) + tuple(sorted((a, b)))

r35, out, runs = sys.argv[1], sys.argv[2], sys.argv[3:]
old, sect = {}, ''
for line in open(r35):
    if line.startswith('## '):
        sect = line.strip()
    if line.startswith('FAMOPEN') and len(line.split()) >= 11 and line.split()[1] == 'W':
        p = line.split()
        old.setdefault(key(p[2], p[8], p[10]), sect)
seen, new, nold, nlines = set(), [], 0, 0
oldsect = {}
for fn in runs:
    for line in open(fn):
        if not line.startswith('FAMOPEN'):
            continue
        nlines += 1
        p = line.split()
        k = key(p[2], p[8], p[10])
        if k in seen:
            continue
        seen.add(k)
        if k in old:
            nold += 1; oldsect[old[k]] = oldsect.get(old[k], 0) + 1
        else:
            new.append((fn.split('/')[-1].replace('.txt', '') + '_%d' % len(new), p[2], p[8], p[10]))
with open(out, 'w') as f:
    f.write('CASES := [\n' + ',\n'.join('  ["%s", "%s", "%s", "%s"]' % c for c in new) + '\n];;\n')
print('FAMOPEN lines', nlines, 'distinct cases', len(seen), 'already in Round 35', nold, 'new', len(new))
for s, c in sorted(oldsect.items()):
    print('   old cases from', s, ':', c)
