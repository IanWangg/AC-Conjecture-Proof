#!/usr/bin/env python3
"""Independent check of the open42g --mincap joins with Round 36's round36_peak_frozen.connect (bidirectional BFS on cyclic words
under the elementary moves s -> cred(rot(s) rot(W^e)), |s'| <= cap).  Input: MINCAP lines.  For each joined word: distance at
cap = mincap (a -1 would prove nothing).  Usage: round51_exact_joincheck.py MINCAPFILE ..."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])          # experiments/ holds round36_peak_frozen.py
from round36_peak_frozen import connect
for fn in sys.argv[1:]:
    for ln in open(fn):
        f = ln.split()
        if not f or f[0] != 'MINCAP': continue
        W, u, v, m = f[2], f[4], f[6], f[f.index('mincap') + 1]
        if not m.isdigit(): print('SKIP (not joined by open42g)', W, u, v, m, flush=True); continue
        d = connect(W, u, v, int(m), budget=400000)
        print('JOIN' if d >= 0 else 'NOTFOUND', 'W', W, 'u', u, 'v', v, 'cap', m, 'dist', d, flush=True)
