#!/usr/bin/env python3
"""Round 37, track exact: explicit frozen paths (AC certificates of membership) for the twist relations found by
round37_exact_infstab.py (research/round-37-exact.md §1.4 (c)).  For every SOLUTION line (i, j, k, sigma) with (i, j, k) != (i, i, 0)
it asks the closure program for a frozen path from phi_k(theta(s_i)) to theta(s_j)^sigma in the family of theta(W)
(bidirectional BFS, |words| <= max length + 6, budget 3,000,000).  A path is an explicit chain of frozen AC moves, independent of
the free-by-cyclic model; "not found" proves nothing.
Usage: python3 round37_exact_fpaths.py OPEN DECISION_OUTPUT   (OPEN = binary built from round37_exact_open.cpp)
"""
import subprocess, sys
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    o = []
    for ch in w:
        if o and o[-1] == INV[ch]: o.pop()
        else: o.append(ch)
    return ''.join(o)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def inv(w): return ''.join(INV[c] for c in reversed(w))
def phi(k, w):   # y -> y x^k
    return cred(''.join({'x': 'x', 'X': 'X', 'y': 'y' + ('x' * k if k >= 0 else 'X' * (-k)), 'Y': ('X' * k if k >= 0 else 'x' * (-k)) + 'Y'}[c] for c in w))
OPEN, fn = sys.argv[1], sys.argv[2]
cases = []
for line in open(fn):
    s = line.strip()
    if line.startswith('## class'): Wt = None; comps = []
    if s.startswith('W = ') and 'theta(W) = ' in s: Wt = s.split('theta(W) = ')[1].split()[0]
    if s.startswith('component '): comps.append(s.split('theta(s) = ')[1].split(',')[0])
    if s.startswith('SOLUTION'):
        f = s.split(); i, j = map(int, f[2].strip('()').split(','))
        k = int(s.split('o phi_')[1].split(':')[0]); sig = int(s.split('~ s')[1].split('^')[1].split(';')[0])
        if i == j and k == 0: continue
        cases.append((Wt, i, j, k, sig, phi(k, comps[i]), comps[j] if sig == 1 else inv(comps[j])))
for (W, i, j, k, sig, a, b) in cases:
    L = max(len(a), len(b)) + 6
    out = subprocess.run([OPEN, '--fconnect', f'{W},{a},{b},{L},3000000'], capture_output=True, text=True).stdout.strip()
    print(f'W {W} pair ({i},{j}) phi_{k}(theta s{i}) ~ theta s{j}^{sig}: ' + out[out.find(':') + 2:][:200])
