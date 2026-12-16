#!/usr/bin/env python3
"""Round 46, track en (research/round-46-en.md, section 4.4): f1 (W_E frozen, partner R_n): words of length <= L in the undirected frozen balls at caps L, L+2, ..., L+2k (cap-limited
growth; no exact slice for f1). usage: n K BBALL OUTWORDS"""
import sys, subprocess, time
n, K, bball, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
L = 2 * n + 22
WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
base = None; allshort = set()
for X in range(0, 2 * K + 1, 2):
    t0 = time.time()
    ws = subprocess.run([bball, '--words'], input='%s %s %d\n' % (WE, Rn, L + X), capture_output=True, text=True).stdout.split()[4:]
    sh = {w for w in ws if len(w) <= L}
    if base is None: base = sh
    allshort |= sh
    print('n=%d cap %d: ball %d words, of length <= L: %d (new vs cap L: %d) %.1fs' % (n, L + X, len(ws), len(sh), len(sh - base), time.time() - t0), flush=True)
open(out, 'w').write('\n'.join(sorted(allshort - base)) + '\n')
