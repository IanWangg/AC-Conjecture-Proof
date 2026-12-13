#!/usr/bin/env python3
"""Round 33 (levels): classify the exact Reidemeister-Schreier words of the single-letter side-B pairs of
results/round31_levels_sideB_pairs.txt.gz (syllable-length distribution per orbit) and list the 5-syllable words of
"conjugation" shape a_j^-1 a_i^k a_j a_l^e a_i^-k (cyclically, up to inversion; |e| = 1).
The L22_2 level-4 witness has j = 2, i = 0, k = 2, l = 1, e = -1 (research/round-33-levels.md, section 5); hits with
l = bottom or top index are S1 recursions instead.  Usage: python3 -B experiments/round33_levels_rsshape.py
"""
import gzip, sys, collections
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round31_levels_rsrec import rewrite, cyc_reduce
fn = '/home/user/ac-conjecture-proof/results/round31_levels_sideB_pairs.txt.gz'
sec = None; seen=set(); hits=[]; stats=collections.Counter()
for line in gzip.open(fn, 'rt'):
    if line.startswith('##'):
        sec = line.split()[1]; continue
    if line.startswith('#') or not line.strip(): continue
    W, c = line.split()[:2]
    if len(c) != 1 or (sec, W, c) in seen: continue
    seen.add((sec, W, c))
    try:
        t, g, syl = rewrite(W, c)
    except ValueError:
        continue
    S = cyc_reduce(syl)
    stats[(sec, len(S))] += 1
    n = len(S)
    if n == 5:
        for rot in range(n):
            T = S[rot:] + S[:rot]
            for U in (T, [(i, -e) for i, e in reversed(T)]):
                (j1, e1), (i1, k1), (j2, e2), (l, e), (i2, k2) = U
                if j1 == j2 and e1 == -1 and e2 == 1 and i1 == i2 and k1 == -k2 and abs(e) == 1:
                    hits.append((sec, W, c, U))
print('syllable-length distribution (orbit, n): count')
for k in sorted(stats): print(k, stats[k])
print('conjugation-law hits:')
for h in sorted(set((a, b, c2, tuple(d)) for a, b, c2, d in hits)): print(h)

from round30_levels_deriv import inv
print('\nPart 2: all (W, c), W a rotation of R^{+-1}, c a letter (no side-B restriction); conjugation-law words whose')
print('expressed letter has an index strictly between the extreme indices (the section 5 pattern needs indices i, i+1, i+2):')
towers = {'L20_5':'XXYYxyyxYXXyxYYXyxxy','L22_2':'XXXYYxxyyxYXYXXyyxxYxy','L22_3':'XXXYYxyXyxxxYXXYXyxxxy',
          'L22_4':'XYXYXyyxxxYXyXXYYxyxxy','L22_5':'XYYxyxxyXXYYXyyxxxYXXy','L24_53':'XXYxyXyxYxyXYYXyxyXYxyxY',
          'L24_6':'xyxYXXXyyxxxYXYxyyXXXYYx','L24_14':'xyyXYxxxyXXYYXyyxxxYXXXY'}
for name, R in towers.items():
    hits = []; n5 = 0
    for base in (R, inv(R)):
        for k in range(len(base)):
            W = base[k:] + base[:k]
            for c in 'xXyY':
                try:
                    t, g, syl = rewrite(W, c)
                except ValueError:
                    continue
                S = cyc_reduce(syl)
                if len(S) != 5: continue
                n5 += 1
                mx = max(i for i, e in S); mn = min(i for i, e in S)
                for rot in range(5):
                    T = S[rot:] + S[:rot]
                    for U in (T, [(i, -e) for i, e in reversed(T)]):
                        (j1, e1), (i1, k1), (j2, e2), (l, e), (i2, k2) = U
                        if j1 == j2 and e1 == -1 and e2 == 1 and i1 == i2 and k1 == -k2 and abs(e) == 1 and l not in (mn, mx):
                            hits.append((W, c, tuple(U)))
    print(name, 'single-letter (W,c) with 5-syllable RS word:', n5, '; middle-pattern conjugation-law hits:', len(set(hits)))
    for h in sorted(set(hits)): print('   ', h)
