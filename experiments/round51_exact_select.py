#!/usr/bin/env python3
"""Round 51, track exact: select the candidates that Round 50 did not certify at level A / B (research/round-51-exact.md §2.8).

usage: python3 round51_exact_select.py R50FILE > SURVFILE
  R50FILE = a Round 50 result containing the ring-check lines (RING-DEAD / RING-OPEN ... used {...}, optionally prefixed by the level
            as in results/round50_exact_ring455.txt) and the singular-test lines (W .. u .. v .. sing True|False):
            results/round50_exact_ring455.txt, results/round50_exact_b25lam5.txt.gz, results/round50_exact_b26lam5.txt.gz,
            results/round50_exact_others.txt
Output: 'SURV W .. u .. v .. TAG' for every candidate whose Round 50 ring level is C or OPEN, or which has a bead tiling (sing True),
or whose singular test was not run (Round 50 ran it only in pairs whose candidates all died); TAG = level (+SING / +NOSINGTEST).
Levels as round50_exact_ringtally.py: A = edge / cost / arc, B = also ring I / II, C = also the sector / two-layer DP."""
import sys, gzip, ast

fn = sys.argv[1]
f_ = gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)
LA = {'edge', 'cost', 'arc'}; LB = LA | {'ringI', 'ringII'}
ring = {}; sing = {}; order = []
for ln in f_:
    f = ln.split()
    if not f: continue
    if f[0] in ('RING-DEAD', 'RING-OPEN') or (len(f) > 1 and f[1] in ('RING-DEAD', 'RING-OPEN')):
        g = f if f[0].startswith('RING') else f[1:]
        W, u, v = g[2], g[4], g[6]
        used = ast.literal_eval(ln[ln.index(' used ') + 6:].strip()); keys = set(k for k, c in used.items() if c)
        ring[(W, u, v)] = 'OPEN' if g[0] != 'RING-DEAD' else ('DEAD-A' if keys <= LA else 'DEAD-B' if keys <= LB else 'DEAD-C')
        if g is not f: sing[(W, u, v)] = (f[0] == 'OPEN-SINGULAR')
        order.append((W, u, v))
    elif f[0] == 'W' and 'sing' in f:
        sing[(f[1], f[3], f[5])] = (f[f.index('sing') + 1] == 'True')
for c in order:
    L = ring[c]; s = sing.get(c)
    if L in ('OPEN', 'DEAD-C') or s is None or s:
        tag = L if s is False else (L + '+SING' if s else L + '+NOSINGTEST')
        print('SURV W %s u %s v %s %s' % (c[0], c[1], c[2], tag))
