#!/usr/bin/env python3
"""Round 38, track coverage: input lines for the cap-stability scan of undirected frozen balls (research/round-38-coverage.md section 3).
For the components (C lines: class W, minimal word s) of a closure signature file, writes lines "W s L0 CAP [budget]" for
`round38_coverage_open --symbfs --famballs2 FILE`, which compares the partners of length <= L0 in the undirected balls of caps L0 and CAP.
Modes:  c16  : only classes W with C'(1/6) (longest piece m with 6m < |W|), CAP = max(L0, |s|) + 4m - 1 (the exact cap of Theorem 1);
        c16r : the same classes, CAP = max(L0, |s|) + E(W), E(W) = max(2m, 10m - |W|, 16m - 2|W|) (Theorem 1');
        all D: every component, CAP = L0 + D.
Also prints (stderr) the number of components and classes per longest piece.
Usage: python3 round38_coverage_symscan.py SIG L0 MODE [D] [BUDGET] > LINES"""
import sys
from collections import Counter
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def max_piece(w):
    R = set()
    for v in (w, inv(w)):
        for i in range(len(v)): R.add(v[i:] + v[:i])
    R = sorted(R); best = 0
    for a, b in zip(R, R[1:]):
        k = 0
        while k < len(w) and a[k] == b[k]: k += 1
        best = max(best, k)
    return best
sig, L0, mode = sys.argv[1], int(sys.argv[2]), sys.argv[3]
D = int(sys.argv[4]) if mode == 'all' else 0
B = sys.argv[5] if len(sys.argv) > 5 else '3000000'
mp = {}; cnt = Counter(); ccl = Counter(); n = 0
for ln in open(sig):
    if not ln.startswith('C '): continue
    f = ln.split(); W, s = f[2], f[3]
    if W not in mp: mp[W] = max_piece(W); ccl[(mp[W], 6 * mp[W] < len(W))] += 1
    m = mp[W]; c16 = 6 * m < len(W) and not any(len(W) % d == 0 and W == W[d:] + W[:d] for d in range(1, len(W))); cnt[(m, c16)] += 1   # C'(1/6), not a proper power
    if mode == 'c16':   # Theorem 1: cap max(|s|, L0) + 4m - 1 (a start word longer than L0 needs the larger cap)
        if c16: print(W, s, L0, max(L0, len(s)) + 4 * m - 1, B); n += 1
    elif mode == 'c16r':   # Theorem 1': cap max(|s|, L0) + E(W), E(W) = max(2m, 10m - |W|, 16m - 2|W|) <= 4m - 1
        if c16: print(W, s, L0, max(L0, len(s)) + max(2 * m, 10 * m - len(W), 16 * m - 2 * len(W)), B); n += 1
    else:
        print(W, s, L0, L0 + D, B); n += 1
print(f'# lines {n}; components by (longest piece, C\'(1/6)): {sorted(cnt.items())}; classes: {sorted(ccl.items())}', file=sys.stderr)
