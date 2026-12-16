#!/usr/bin/env python3
"""Round 50, track exact: the shape of R49's three non-exact F3 bwl 21 lines, u = x^a y (x^b y)^3 t (a > b >= 3, |t| <= 6, t not
starting with x^b y), up to rotation, inversion and the 8 signed permutations of {x, y}.  Scans split files (lines 'W s count' of
R49's round49_exact_split.py) and prints every match; --loose: a != b, b >= 2.

usage: python3 round50_exact_shape.py [--loose] SPLITFILE ..."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import inv

LOOSE = '--loose' in sys.argv
MAPS = []
for a, b in (('x', 'y'), ('y', 'x')):
    for A in (a, a.upper()):
        for B in (b, b.upper()):
            MAPS.append({'x': A, 'X': A.swapcase(), 'y': B, 'Y': B.swapcase()})
PAT = re.compile(r'^(x+)y(x+)y\2y\2y(.*)$')


def shape(u):
    for w0 in (u, inv(u)):
        for m in MAPS:
            w = ''.join(m[c] for c in w0)
            for p in range(len(w)):
                mm = PAT.match(w[p:] + w[:p])
                if not mm: continue
                a, b, t = len(mm.group(1)), len(mm.group(2)), mm.group(3)
                ok = (a != b and b >= 2) if LOOSE else (a > b and b >= 3)
                if ok and len(t) <= 6 and not t.startswith('x' * b + 'y'): return (a, b, len(t))
    return None


if __name__ == '__main__':
    tot = 0; hits = 0
    for fn in [x for x in sys.argv[1:] if not x.startswith('--')]:
        for ln in open(fn):
            f = ln.split()
            if len(f) < 2: continue
            tot += 1
            s = shape(f[1])
            if s: hits += 1; print('SHAPE', os.path.basename(fn), 'W', f[0], 's', f[1], 'a b |t|', *s)
    print('# lines scanned', tot, 'matches', hits, 'loose' if LOOSE else 'strict')
