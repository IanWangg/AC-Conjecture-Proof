#!/usr/bin/env python3
"""Round 38, track census: classify the frozen classes of E(n) (n = 9, 10, 11) that the round-37 n-shift
(lengthen every run of length >= n-3, round37_census_eshift.shift with slack 3) fails to match in E(n+1).
Usage: python3 -B round38_census_r37miss.py DIR
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round37_census_eshift import autcanon, shift
import round38_census_eshift2 as E
d = sys.argv[1]  # directory with the round-37 en{n}_open.cls files
for n in (9, 10, 11):
    A = [l.split() for l in open('%s/en%d_open.cls' % (d, n)) if l.strip()]
    B = set(autcanon(l.split()[0]) for l in open('%s/en%d_open.cls' % (d, n + 1)) if l.strip())
    miss = [w for w, wl, dep, nd in A if autcanon(shift(w, n, 3)) not in B]
    kinds = {'torus': 0, 'n-4 x-run': 0, 'other': 0}
    for w in miss:
        xr = [L for ch, L in E.runs(w) if ch in 'xX']
        if len(E.runs(w)) == 2 and xr == [2 * n - 1]:
            kinds['torus'] += 1
        elif n - 4 in xr:
            kinds['n-4 x-run'] += 1
        else:
            kinds['other'] += 1; print('   other:', w, E.runs(w))
    print('n=%d: R37 rule (slack 3) unmatched %d: %s' % (n, len(miss), kinds))
