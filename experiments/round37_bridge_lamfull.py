#!/usr/bin/env python3
"""Round 37, track bridge: exact pair length lambda(T, w) = min over Aut F2 of |sigma T| + |sigma w| (cyclic lengths) for exact-slice
states, by descent over the complete set of Whitehead automorphisms of F2 up to inner ones (x -> x y^{+-1}, x -> y^{-+1} x y^{+-1},
the same with x, y exchanged, and the length-preserving letter permutations/inversions).  By Gersten's peak reduction for tuples
of cyclic words a local minimum of this descent is a global minimum, so the value is exact (round36_peak_wh.pairmin uses only
the first four moves and gives an upper bound).
Usage: python3 round37_bridge_lamfull.py SLICEDUMP T WLMAX"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import cred, apply, WH
FULL = WH + [('Yxy', 'y'), ('yxY', 'y'), ('x', 'Xyx'), ('x', 'xyX')]
def lam(r, s):
    r = cred(r); s = cred(s)
    while True:
        best = None
        for g in FULL:
            r2 = cred(apply(g, r)); s2 = cred(apply(g, s))
            if len(r2) + len(s2) < len(r) + len(s) and (best is None or len(r2) + len(s2) < best[0]):
                best = (len(r2) + len(s2), r2, s2)
        if best is None: return len(r) + len(s)
        _, r, s = best
fn, T, WLMAX = sys.argv[1], sys.argv[2], int(sys.argv[3])
h = collections.Counter(); ex = collections.defaultdict(list)
for line in open(fn):
    w, tag = line.split()
    if tag == 'T' or int(tag) > WLMAX: continue
    e = lam(T, w) - int(tag); h[e] += 1
    if len(ex[e]) < 3: ex[e].append((int(tag), w))
print(fn, 'WL <=', WLMAX, 'exact lambda - WL:', dict(sorted(h.items())))
m = max(h); print('  examples with the largest excess', m, ':', ex[m])
