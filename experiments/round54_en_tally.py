#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §1): tally of one slice of the five-stage family test (round54_en_pipe.sh):
stage files fam/TAG.s0.psl (PSL(2, p), p <= 37), .s1.perm (S5-S7), .s2.psl (PSL 41..73), .s3.perm (S8), .s4.psl (PSL 79..139),
hidden reflections of every pair open after stage 0 in fam/TAG.s0.refl.out (round52_en_candrefl output 'W t P p inD k outD m R ...').
usage: python3 round54_en_tally.py DIR TAG"""
import sys, os
from collections import Counter
D, T = sys.argv[1], sys.argv[2]
def parse(fn):
    out = {}; W = None
    if not os.path.exists(fn): return out
    for l in open(fn):
        f = l.split()
        if not f or l.startswith('#'): continue
        if not l.startswith(' '): W = f[0]; continue
        out[(W, f[0])] = (f[1], f[2] if len(f) > 2 else None)
    return out
refl = {}
fn = os.path.join(D, f'{T}.s0.refl.out')
if os.path.exists(fn):
    for l in open(fn):
        r = l.split()
        if r[2] == 'NOT-T(2,P)': refl[(r[0], r[1])] = ('notT2P', '?'); continue
        refl[(r[0], r[1])] = ('dec' if r[7] != '0' and r[5] == '0' else ('inD' if r[7] == '0' else 'mixed'), r[3])
st = [parse(os.path.join(D, f'{T}.{x}')) for x in ('s0.psl', 's1.perm', 's2.psl', 's3.perm', 's4.psl')]
names = ['PSL p<=37', 'S5-S7', 'PSL 41-73', 'S8', 'PSL 79-139']
cur = list(st[0].keys()); print(f'{T}: candidates {len(cur)}')
least = Counter()
for i, (S, nm) in enumerate(zip(st, names)):
    sep = [k for k in cur if k in S and S[k][0] != 'OPEN']
    for k in sep:
        if S[k][0] in ('psl', 'pslc') and refl.get(k, ('?',))[0] == 'dec': least['p' + S[k][1]] += 1
        elif S[k][0] == 'sep' and refl.get(k, ('?',))[0] == 'dec': least['S' + S[k][1]] += 1
    cur = [k for k in cur if not (k in S and S[k][0] != 'OPEN')]
    dec = sum(1 for k in cur if refl.get(k, ('?',))[0] == 'dec')
    print(f'  {nm}: separated {len(sep)}, open {len(cur)} (decisive {dec}, R in D {sum(1 for k in cur if refl.get(k, ("?",))[0] == "inD")})')
print('  decisive pairs open after stage 0:', sum(1 for v in refl.values() if v[0] == 'dec'), 'by P', sorted(Counter(v[1] for v in refl.values() if v[0] == 'dec').items()))
print('  separating stage of the decisive pairs (after stage 0):', sorted(least.items(), key=lambda kv: (kv[0][0], int(kv[0][1:]))))
for k in cur: print('  FINAL OPEN', k[0], k[1], refl.get(k))
