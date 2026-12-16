#!/usr/bin/env python3
"""Round 50 en §2.2, independent second check (experiments/round50_en_torusfam_check2.py) of round50_en_torusfam.py:
for every torus end state W|t of a closure signature and every signed letter permutation p bringing t to W_E^{+-1} (resp.
R_n^{+-1}) up to rotation, test p(W) with Round 48's f1 membership test (experiments/round48_en_f1test.py, Lemma 4.3), resp.
look p(W) up in Round 47's enumerated f0 slice (all f0 words of length <= L, up to rotation and inversion).
usage: round50_en_torusfam_check2.py SIGFILE n F0SLICE_FILE"""
import sys, os, importlib.util
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f1t', os.path.join(here, 'round48_en_f1test.py'))
f1t = importlib.util.module_from_spec(spec); spec.loader.exec_module(f1t)
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(s): return ''.join(INV[c] for c in reversed(s))
def key(w): return min(v[i:] + v[:i] for v in (w, inv(w)) for i in range(len(v)))
PERMS = ['xXyY', 'XxyY', 'xXYy', 'XxYy', 'yYxX', 'YyxX', 'yYXx', 'YyXx']
sig, n, f0f = sys.argv[1], int(sys.argv[2]), sys.argv[3]
L = 2 * n + 22
WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
kWE, kRn = key(WE), key(Rn)
test, _ = f1t.make_test(n)
f0 = set(key(l.split()[0]) for l in open(f0f) if l.strip())
c = Counter()
for l in open(sig):
    if not l.startswith('E '): continue
    W, t = l.split()[1].split('|')
    for p in PERMS:
        tr = str.maketrans('xXyY', p); kt = key(t.translate(tr)); Wp = W.translate(tr)
        if kt == kWE:
            c['T25 pairs'] += 1; c['T25 pass f1 test (R48 Lemma 4.3)'] += test(Wp)
        elif kt == kRn:
            c['T2P pairs'] += 1
            if len(Wp) > L: c['T2P longer than L (not checked)'] += 1
            else: c['T2P in the f0 slice (R47)'] += key(Wp) in f0
print(f'n={n}: f0 slice {len(f0)} words; ' + '; '.join(f'{k} {v}' for k, v in sorted(c.items())))
