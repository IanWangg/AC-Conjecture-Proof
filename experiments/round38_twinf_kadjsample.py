#!/usr/bin/env python3
"""Round 38 twinf: (K_adj) candidate census.  For each class (Whitehead-minimal word m), list the T(2,5)/T(2,7) words t'
with |t'| <= ELL and |det(ab t', ab w)| = 1 (w in the minimal level set of m) whose key (Theorem T) is NOT a base key.
(K_adj) asks that none of them lies in the W-frozen family of a base partner t, i.e. t' is not conjugate to t^{+-1} in G_m."""
import sys, random, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import *
ELL = int(sys.argv[1]); words = open(sys.argv[2]).read().split()
TL = {7: torus_list(7, ELL), 5: torus_list(5, ELL)}
tot = collections.Counter()
for m in words:
    m1 = wmin(m)[0]
    seen, edges = level(m1)
    base, oth = set(), set()
    for k, (w, M) in seen.items():
        other = []
        for P, t, F, n in partners(w, TL, other):
            base.add((P, ccanon(t)))
        for P, t, key, n in other:
            oth.add((P, ccanon(t), str(key)))
    tot['classes'] += 1; tot['base partners'] += len(base); tot['non-base-key candidates'] += len(oth)
    print('CLASS', m, len(m1), 'base', len(base), 'nonbase', len(oth), ' '.join('T%d:%s:%s' % (P, t, k) for P, t, k in sorted(oth)[:3]))
print('#', dict(tot))
