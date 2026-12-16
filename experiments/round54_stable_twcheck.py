#!/usr/bin/env python3
"""Round 54 `stable` (research/round-54-stable.md, section 3.4): independent recomputation of tw (and V, chi = 1)
for every class of class-list files written by walk53, with Round 34's Python face tracer (round34_stable_twist.py:
decode, analyse), which shares no code with the C++ engine mm35.

  python3 -B round54_stable_twcheck.py LT [LT ...]
"""
import os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round34_stable_twist import decode, analyse
for fn in sys.argv[1:]:
    bad = 0; n = 0; tws = collections.Counter()
    for l in open(fn):
        p = l.split()
        if not p: continue
        code = []
        for t in p[2:]:
            if not t.lstrip('-').isdigit(): break
            code.append(t)
        V, partner, perm = decode(' '.join(code))
        a = analyse(V, partner, perm)
        n += 1; tws[a['tw']] += 1
        if a['tw'] != int(p[0]) or a['V'] != int(p[1]) or a['F'] != a['V'] + 1: bad += 1
    print('%s: %d classes, %d mismatches (tw, V or chi), recomputed tw histogram %s' % (fn.split('/')[-1], n, bad, dict(sorted(tws.items()))))
