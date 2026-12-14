#!/usr/bin/env python3
# Round 35 levels: histogram of vertex-law types of the width-1 u^ among the distinct width-(1,2) cases.
# Usage: python3 -B experiments/round35_levels_vtypes.py W12  (W12 = the case list in results/round35_levels_widthscan.txt, lines "tower uhat Rhat")
import sys, collections, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round35_levels_rootscan import syllables
def parse(s):
    out = []
    for t in s.split('.'):
        inv = t.endswith("'")
        h = int(t[1:-1] if inv else t[1:])
        out.append((h, -1 if inv else 1))
    return out
cnt = collections.Counter()
for line in open(sys.argv[1]):
    tw, uh, Rh = line.split()
    S = syllables(parse(uh))
    sig = None
    if len(S) == 4:
        for rev in (False, True):
            T0 = [((1-h) if rev else h, e) for h, e in S]
            for r in range(4):
                T = T0[r:] + T0[:r]
                if [h for h, _ in T] == [1, 0, 1, 0] and T[0][1] == -T[2][1]:
                    s1, k, l = T[0][1], T[1][1], T[3][1]
                    sig = 'BS(%d,%d)|conj^%d' % (min(abs(k), abs(l)), max(abs(k), abs(l)), abs(s1))
                    break
            if sig: break
        if not sig: sig = '4-syll other'
    else:
        sig = '%d-syll' % len(S)
    grp = 'L20_5/L24_53' if tw in ('L20_5', 'L24_53') else 'other six'
    cnt[(tw, sig)] += 1
towers = ['L20_5','L24_53','L22_2','L22_3','L22_4','L22_5','L24_6','L24_14']
sigs = sorted(set(s for _, s in cnt))
print('vertex-law types of width-1 u^ among distinct width-(1,2) cases:')
print('type'.ljust(22), ' '.join(t.rjust(7) for t in towers))
for s in sigs:
    print(s.ljust(22), ' '.join(str(cnt[(t, s)]).rjust(7) for t in towers))
