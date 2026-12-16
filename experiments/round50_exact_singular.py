#!/usr/bin/env python3
"""Round 50, track exact: which of the 455 T_3 survivors have a SINGULAR (bead) T_3-tiling (these are not treated by the ring check),
and how many non-singular tilings each has.  The singular test is Round 49's Python filter (round49_exact_gapfilter.tiling) with one
extra line: a complete tiling is accepted only if a bead corner has been passed (state flag cs).  The non-singular count is the
enumerator of round50_exact_ring.py (independently re-checked by round50_exact_tilecheck.py).

usage: python3 round50_exact_singular.py [--singonly] SURVFILE > results/round50_exact_singular455.txt"""
import sys, os, types, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round47_exact_wordlib import Rel
import round50_exact_ring as RG

src = open(os.path.join(HERE, 'round49_exact_gapfilter.py')).read()
a = "            if nS != sigma: continue\n"
assert src.count(a) == 1
src = src.replace(a, a + "            if not cs: continue            # Round 50: singular (bead) tilings only\n")
GS = types.ModuleType('round49_exact_gapfilter_singonly')
GS.__dict__['__file__'] = os.path.join(HERE, 'round49_exact_gapfilter.py')
exec(compile(src, 'round49_exact_gapfilter_singonly', 'exec'), GS.__dict__)

SINGONLY = '--singonly' in sys.argv                # only the singular test (no tiling count)
stat = collections.Counter()
for ln in open([x for x in sys.argv[1:] if not x.startswith('--')][0]):
    if not ln.startswith('SURV'): continue
    f = ln.split(); W, u, v = f[2], f[4], f[6]
    R = Rel(W); T = GS.Rl(W, len(v) - 3 * (R.n - R.P[3]))
    sg = bool(GS.tiling(T, v, u, 3))
    if SINGONLY:
        print('W', W, 'u', u, 'v', v, 'sing', sg, flush=True); stat['singular' if sg else 'no-singular'] += 1; continue
    C = RG.Ctx(W, v, 3)
    ns = RG.enum_tilings(C, v, 3)
    shapes = collections.Counter((''.join(t[1] for t in tiles), ''.join('w' if e == RG.FREE else '3' for e in ed)) for j0, tiles, ed in ns)
    print('W', W, 'u', u, 'v', v, 'nonsing', len(ns), 'sing', sg, 'shapes', dict(shapes), flush=True)
    stat[('singular' if sg else 'no-singular', 'nonsing>0' if ns else 'nonsing=0')] += 1
print('# totals', dict(stat))
