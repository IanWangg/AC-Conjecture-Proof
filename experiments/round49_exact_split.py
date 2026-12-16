#!/usr/bin/env python3
"""Round 49 exact: split the SKIP-SIGMA lines of a Round 46 certify output (results/round46_exact_full_*.cert.gz) into certify3
inputs "W s lines" by sigma = floor(L / (n - P3)) and lambda3 = L - 3(n - P3).
Usage: python3 round49_exact_split.py CERTGZ OUTDIR TAG  ->  OUTDIR/TAG_s3_lamK.txt (one file per lambda3) and OUTDIR/TAG_s4.txt ...
"""
import sys, os, gzip, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import Rel
cert, out, tag = sys.argv[1], sys.argv[2], sys.argv[3]
files, cache, cnt = {}, {}, collections.Counter()
for ln in gzip.open(cert, 'rt'):
    if not (ln.startswith('CERT2') and 'SKIP-SIGMA' in ln):
        continue
    f = ln.split(); W, s, L = f[2], f[4], int(f[6]); nl = int(f[f.index('lines') + 1])
    if W not in cache:
        R = Rel(W); cache[W] = R.n - R.P[3]
    d = cache[W]; sig, lam = L // d, L - 3 * d
    key = f'{tag}_s3_lam{lam}.txt' if sig == 3 else f'{tag}_s{sig}.txt'
    if key not in files: files[key] = open(os.path.join(out, key), 'w')
    files[key].write(f'{W} {s} {nl}\n'); cnt[(key, 'pairs')] += 1; cnt[(key, 'lines')] += nl
for k, v in sorted(cnt.items()):
    print('#', *k, v)
