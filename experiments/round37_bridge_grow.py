#!/usr/bin/env python3
"""Round 37, track bridge: families without a T(2,.) end state in a closure sig file (round36_torus_open --sig), with the WL
of their frozen word and of the components they were entered from (a WL-led bottleneck check for grown seed sets).
Usage: python3 round37_bridge_grow.py SIGFILE"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import wmin
C = {}; N = {}; E = collections.Counter()
for line in open(sys.argv[1]):
    p = line.split()
    if line.startswith('C '): C[int(p[1])] = p[2]
    elif line.startswith('N '):
        N[int(p[1])] = dict(W=p[6], comp=int(p[p.index('comp') + 1]), parent=int(p[p.index('parent') + 1]))
    elif line.startswith('E '): E[p[1].split('|')[0]] += 1
withE = {k for k, W in C.items() if E.get(W)}
wl = {k: len(wmin(W)[0]) for k, W in C.items()}
print('# components', len(C), ' with a T(2,.) end state', len(withE), ' without', len(C) - len(withE))
viol = 0
for k, W in sorted(C.items()):
    if k in withE: continue
    par = sorted({N[N[n]['parent']]['comp'] for n, d in N.items() if d['comp'] == k and d['parent'] >= 0})
    ok = any(q in withE and wl[q] <= wl[k] for q in par)
    viol += not ok
    print('NOTORUS comp', k, 'W', W, 'WL', wl[k], 'entered from', par, 'their WL', [wl[q] for q in par],
          'their torus end state', [q in withE for q in par], 'bottleneck <= own WL' if ok else 'CHECK')
print('# torus-free components not entered from a skeleton-adjacent component of WL <= own WL:', viol)
