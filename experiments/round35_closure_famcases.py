#!/usr/bin/env python3
"""Round 35, track closure: collect the FAMOPEN lines of round35_closure_open.cpp (--famtest ... --famshow N) and write a
GAP case file for experiments/round33_e977_quotsep.g.  A FAMOPEN line
    FAMOPEN W <W> s1 <s1> tau <seq> -> <tau(s1)> s2 <s2> g <g> ...
asks whether tau(s1) ~ s2^{+-1} in G_W = <x,y | W> (Lemma D: then (W,s2) and tau(W,s1) lie in one frozen family and
g = F2 mu(tau) F1^-1 would be an element of S^(U) outside D).  A separation of tau(s1) from s2^{+-1} by an epimorphism of G_W
onto a finite group proves that this (component pair, tau) gives no coincidence.
Duplicates (W, u, v up to cyclic permutation and inversion of each word) are removed.
Usage: python3 round35_closure_famcases.py OUT.g FILE [FILE ...]"""
import sys

def inv(w): return w[::-1].swapcase()

def canon(w):
    c = []
    for v in (w, inv(w)):
        c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c) if c else ''

out, files = sys.argv[1], sys.argv[2:]
seen, cases, nlines = set(), [], 0
for fn in files:
    for line in open(fn):
        if not line.startswith('FAMOPEN'):
            continue
        nlines += 1
        p = line.split()
        W, u, v = p[2], p[8], p[10]
        key = (canon(W), canon(u), canon(v))
        key2 = (canon(W), canon(v), canon(u))
        if key in seen or key2 in seen:
            continue
        seen.add(key)
        cases.append((fn.split('/')[-1].replace('.txt', '') + '_%d' % len(cases), W, u, v))
with open(out, 'w') as f:
    f.write('CASES := [\n' + ',\n'.join('  ["%s", "%s", "%s", "%s"]' % c for c in cases) + '\n];;\n')
print('FAMOPEN lines', nlines, 'distinct cases', len(cases))
