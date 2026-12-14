#!/usr/bin/env python3
"""Round 37, track bridge: per-class minimal exact pair-length excess lambda(T, w) - WL(w) over the non-torus words w of an exact-slice
dump (full Whitehead descent as in round37_bridge_lamfull.py; classes = canonical Whitehead-minimal representatives).
Usage: python3 round37_bridge_clsexcess.py SLICEDUMP T WLMAX"""
import sys, collections
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round36_peak_wh import cred, apply, WH, wmin, level, ccanon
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
_c = {}
def canon(s):
    m1, phi1 = wmin(s); k1 = ccanon(m1)
    if k1 not in _c: seen, edges = level(m1); _c[k1] = min(seen)
    return _c[k1]
fn, T, WLMAX = sys.argv[1], sys.argv[2], int(sys.argv[3])
best = {}
for line in open(fn):
    w, tag = line.split()
    if tag == 'T' or int(tag) > WLMAX: continue
    e = lam(T, w) - int(tag); m = canon(w)
    best[m] = min(best.get(m, 99), e)
h = collections.Counter(best.values())
print(fn, 'classes', len(best), 'per-class minimal exact excess:', dict(sorted(h.items())))
print('classes whose minimal excess is the largest:', [m for m, e in best.items() if e == max(h)][:5])
