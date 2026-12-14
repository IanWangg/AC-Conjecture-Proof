#!/usr/bin/env python3
# Round 36, track peak (see research/round-36-peak.md, section 4.4).
# (a) W-determinacy: do all components (families) with the same frozen class W carry the SAME left D-coset frame?
# (b) torus partners: is every short partner (WL(minw) <= 9) Aut-equivalent to x^5y^2 or x^7y^2?
# Usage: python3 experiments/round36_peak_wdet.py <sig file of round35_closure_open.cpp>
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import wmin, level, ccanon, mmul, minv, pnorm
REF = "-2,-1,3,1;-2,-1,3,2;-1,-1,0,1;-1,-1,3,2;-1,0,0,-1;-1,0,3,1;1,0,-3,-1;1,0,0,1;1,1,-3,-2;1,1,0,-1;2,1,-3,-2;2,1,-3,-1"
D = set(pnorm(tuple(int(t) for t in e.split(','))) for e in REF.split(';'))
fn = sys.argv[1]
byW = collections.defaultdict(list); minws = []
for line in open(fn):
    if line.startswith('C '):
        p = line.split()
        F = tuple(int(t) for t in p[p.index('coset') + 1].split(','))
        byW[p[2]].append(F); minws.append(p[3])
multi = 0; bad = []
for W, Fs in byW.items():
    if len(Fs) > 1: multi += 1
    for F in Fs[1:]:
        if pnorm(mmul(F, minv(Fs[0]))) not in D: bad.append(W); break
print('classes', len(byW), 'with >= 2 families', multi, 'classes whose families carry two different D-cosets:', len(bad))
for W in bad[:10]: print('   ', W, byW[W])
T5 = set(level('xxxxxyy')[0]); T7 = set(level('xxxxxxxyy')[0])
cnt = collections.Counter(); cache = {}
for m in minws:
    if m in cache: cnt[cache[m]] += 1; continue
    w = wmin(m)[0]
    if len(w) > 9: r = 'long'
    else:
        k = ccanon(w); r = 'T(2,5)' if k in T5 else 'T(2,7)' if k in T7 else 'other WL<=9: ' + w
    cache[m] = r; cnt[r] += 1
print('shortest partners found in the families, by type:', dict(cnt))
