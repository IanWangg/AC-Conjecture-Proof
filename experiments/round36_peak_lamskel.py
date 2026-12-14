#!/usr/bin/env python3
# Round 36, track peak (see research/round-36-peak.md).
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import round36_peak_bott as B
from round36_peak_wh import wmin, pairmin
fn = sys.argv[1]; peakfile = sys.argv[2] if len(sys.argv) > 2 else None
C, N = B.load(fn)
cls_lam = {}   # class W -> min lambda of a skeleton state (W, t) over its components
hist = collections.Counter()
for k, d in C.items():
    if B.torus_P(d['W']): continue
    t = d['minw']
    if len(wmin(t)[0]) > 9: continue
    lam = pairmin(d['W'], t)[0]
    W = d['W']
    if W not in cls_lam or lam < cls_lam[W]: cls_lam[W] = lam
for W, lam in cls_lam.items(): hist[(len(W), lam - len(W))] += 1
print('classes adjacent to the skeleton:', len(cls_lam))
byw = collections.defaultdict(collections.Counter)
for (w, e), v in hist.items(): byw[w][e] += v
for w in sorted(byw): print('  WL %d: lambda(W,t) - WL(W) histogram %s' % (w, dict(sorted(byw[w].items()))))
if peakfile:
    print('R35 peak classes (new low classes):')
    for line in open(peakfile):
        p = line.split()
        if len(p) > 2 and p[1] == p[1] and p[0].isdigit() and 'min' in line:
            W = p[1]
            print('  ', p[0], W, 'peak WL on chain', p[p.index('chain') - 1], 'lambda of its skeleton state', cls_lam.get(W))
