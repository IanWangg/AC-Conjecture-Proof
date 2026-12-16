#!/usr/bin/env python3
"""Round 46, track en (research/round-46-en.md, section 4.2): second check of the exact f0 slice: the undirected frozen balls B(R_n; W_E; C') at caps C' = L, L+2, ..., L+2K
(experiments/round44_en_bball.cpp, frozen-move BFS, independent of the key enumeration): their words of length <= L must lie in
the slice (cap-L ball + slice_n<n>_C<L>.txt), and every slice word they reach is a frozen-move partner of R_n by an explicit
path.  usage: n K BBALL"""
import sys, subprocess, time
n, K, bball = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
L = 2 * n + 22
WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
extra = set(open('slice_n%d_C%d.txt' % (n, L)).read().split())
B = None
for X in range(0, 2 * K + 1, 2):
    t0 = time.time()
    ws = subprocess.run([bball, '--words'], input='%s %s %d\n' % (Rn, WE, L + X), capture_output=True, text=True).stdout.split()[4:]
    sh = {w for w in ws if len(w) <= L}
    if B is None: B = sh
    out = sh - B - extra
    print('n=%d cap %d: ball %d words; words of length <= L: %d; outside the slice: %d; extra slice words reached: %d of %d (%.0fs)'
          % (n, L + X, len(ws), len(sh), len(out), len((sh - B) & extra), len(extra), time.time() - t0), flush=True)
