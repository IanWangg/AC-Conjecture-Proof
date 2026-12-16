#!/usr/bin/env python3
"""Round 52 en §2.4: cross-tabulate the S8 run (round52_en_permsep.cpp with degree 8 on the candidates left open by S5-S7)
with the reflections of round52_en_candrefl.cpp ('W t P p inD k outD m R ...'): which open candidates are decisive
(hidden reflection outside D for every component frame) and which of them S8 separated.
usage: round52_en_opentally.py S8_OUT CANDREFL_OUT"""
import sys, gzip
from collections import Counter
op = lambda fn: gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)
s8 = {}; W = None
for line in op(sys.argv[1]):
    f = line.split()
    if not f or line.startswith('#'): continue
    if not line.startswith(' '): W = f[0]; continue
    s8[(W, f[0])] = f[1]
refl = {}
for line in op(sys.argv[2]):
    f = line.split()
    if f[2] == 'NOT-T(2,P)': continue
    refl[(f[0], f[1])] = 'R outside D' if (int(f[7]) > 0 and int(f[5]) == 0) else ('R in D' if int(f[7]) == 0 else 'mixed')
c = Counter((('separated by S8' if v == 'sep' else 'open after S8'), refl.get(k, '?')) for k, v in s8.items())
print('pairs processed by S8:', len(s8), 'of', len(refl))
for k, v in sorted(c.items()): print(' ', k, v)
lens = Counter(len(k[1]) for k, v in s8.items() if v == 'OPEN' and refl.get(k) == 'R outside D')
print('decisive pairs open after S8 by |t|:', sorted(lens.items()))
