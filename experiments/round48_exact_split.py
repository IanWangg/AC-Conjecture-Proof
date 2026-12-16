#!/usr/bin/env python3
"""Round 48 exact: split the SKIP-SIGMA lines of Round 46's V20b bwl 27 certificate (results/round46_exact_full_v20b_b27.cert.gz)
into certify3 inputs "W s lines" by sigma = floor(L / (n - P3)) and lambda3 = L - 3(n - P3).
Usage: python3 round48_exact_split.py CERTGZ OUTDIR   ->   OUTDIR/s3_lam0.txt, OUTDIR/s3_lam36.txt, OUTDIR/s4.txt
"""
import sys, os, gzip, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import Rel
cert, out = sys.argv[1], sys.argv[2]
files = {k: open(os.path.join(out, k), 'w') for k in ('s3_lam0.txt', 's3_lam36.txt', 's4.txt')}
cache, cnt = {}, collections.Counter()
for ln in gzip.open(cert, 'rt'):
    if not (ln.startswith('CERT2') and 'SKIP-SIGMA' in ln):
        continue
    f = ln.split(); W, s, L = f[2], f[4], int(f[6]); nl = int(f[f.index('lines') + 1])
    if W not in cache:
        R = Rel(W); cache[W] = R.n - R.P[3]
    d = cache[W]; sig, lam = L // d, L - 3 * d
    key = 's3_lam0.txt' if (sig, lam) == (3, 0) else 's3_lam36.txt' if sig == 3 else 's4.txt'
    files[key].write(f'{W} {s} {nl}\n'); cnt[(key, 'pairs')] += 1; cnt[(key, 'lines')] += nl
for k, v in sorted(cnt.items()):
    print('#', *k, v)
