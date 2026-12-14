#!/usr/bin/env python3
"""Round 39 kadj: (K_adj) test pairs over WHOLE minimal level sets.
For each class (a Whitehead-minimal word), every word w of its minimal Whitehead level set, every T(2,5)/T(2,7) word t' with
|t'| <= ELL and |det(ab t', ab w)| = 1 whose Theorem-T key (R30) is not a base key, and every base partner t of w (base key),
print one line  PAIR w t' t P' P  (P', P = torus types).  (K_adj) for w asks t' !~ t^{+-1} in G_w = <x, y | w>.
Usage: python3 round39_kadj_pairs.py ELL words.txt > pairs.txt
Reuses round38_twinf_partners (torus lists, keys, Theorem T) unchanged."""
import sys, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import *
ELL = int(sys.argv[1]); words = open(sys.argv[2]).read().split()
TL = {7: torus_list(7, ELL), 5: torus_list(5, ELL)}
tot = collections.Counter()
for m in words:
    m1 = wmin(m)[0]
    seen, edges = level(m1)
    cls_c = set(); cls_p = 0
    for k, (w, M) in sorted(seen.items()):
        other = []
        base = [(P, t) for P, t, F, n in partners(w, TL, other)]
        cands = sorted(set((P, ccanon(t)) for P, t, key, n in other))
        tot['level words'] += 1
        if not base: tot['level words without base partner'] += 1; continue
        for P2, tc in cands:
            cls_c.add((w, tc))
            for P, t in base:
                print('PAIR', w, tc, ccanon(t), P2, P); cls_p += 1
    tot['classes'] += 1; tot['candidates (w, t\')'] += len(cls_c); tot['pairs'] += cls_p
    print('# CLASS', m, 'level words', len(seen), 'candidates', len(cls_c), 'pairs', cls_p, flush=True)
print('#', dict(tot))
