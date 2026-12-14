#!/usr/bin/env python3
"""Round 34, track openend: collect the HUBOPEN lines (W s t R ...) of round34_openend_open.cpp outputs, remove
duplicates (W, s, t up to cyclic permutation and inversion), and write a GAP case file for
experiments/round33_e977_quotsep.g ("is s conjugate to t^{+-1} in G_W?": CASES := [[name, W, s, t], ...]).
Usage: python3 round34_openend_hubcases.py OUT.g FILE [FILE ...]"""
import sys

def inv(w): return w[::-1].swapcase()

def canon(w):
    c = []
    for v in (w, inv(w)):
        c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c)

out, files = sys.argv[1], sys.argv[2:]
seen, cases = set(), []
for fn in files:
    for line in open(fn):
        if not line.startswith('HUBOPEN'):
            continue
        p = line.split()
        W, s, t = p[1], p[2], p[3]
        key = (canon(W), canon(s), canon(t))
        if key in seen:
            continue
        seen.add(key)
        cases.append((fn.split('/')[-1].replace('.txt', '') + '_%d' % len(cases), W, s, t))
with open(out, 'w') as f:
    f.write('CASES := [\n' + ',\n'.join('  ["%s", "%s", "%s", "%s"]' % c for c in cases) + '\n];;\n')
print('%d distinct HUBOPEN cases written to %s' % (len(cases), out))
