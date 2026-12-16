#!/usr/bin/env python3
"""Round 50, track exact: per-pair verdicts of the pipeline DR2^full + weak C3 (round48_exact_dr3 --full certify3) -> T_3
(round49_exact_tile test, tallied by round49_exact_tally.py) -> ring check (round50_exact_ring.py) -> singular test
(round50_exact_singular.py --singonly) on one closure file.

usage: round50_exact_pipetally.py C3OUT T3TALLY RINGOUT SINGOUT
verdicts: EXACT1 (DR2^full = {u} and no weak C3 candidate), CERT-T3 (no candidate has a T_3 tiling), CERT-A / CERT-B / CERT-C (every
T_3-tileable candidate dies in the ring check at that level and has no singular tiling), OPEN, U3SITE, other statuses as given.
A pair whose DR2^full has a further word <= L (field DR2<=L > 1) is reported with its verdict and the flag MULTI (that word must be
joined separately: mincap)."""
import sys, ast, collections
c3, t3, ringf, singf = sys.argv[1:5]
st = {}; lines = {}; multi = set()
for ln in open(c3):
    if not ln.startswith('CERT3'): continue
    f = ln.split(); W = f[2]; u = f[f.index('u') + 1]
    st[(W, u)] = [t for t in f if t in ('EXACT1', 'CAND3', 'U3SITE', 'SKIP-BUDGET', 'MULTI')][-1] if any(t in ('EXACT1', 'CAND3', 'U3SITE', 'SKIP-BUDGET', 'MULTI') for t in f) else f[-1]
    lines[(W, u)] = int(f[f.index('lines') + 1])
    if 'DR2<=L' in f and int(f[f.index('DR2<=L') + 1]) > 1: multi.add((W, u))
t3v = {}
for ln in open(t3):
    if ln.startswith('PAIR'):
        f = ln.split(); t3v[(f[2], f[6])] = f[-1]
LA = {'edge', 'cost', 'arc'}; LB = LA | {'ringI', 'ringII'}
lev = {}
for ln in open(ringf):
    f = ln.split(); W, u, v = f[2], f[4], f[6]
    used = ast.literal_eval(ln[ln.index(' used ') + 6:].strip()); keys = set(k for k, c in used.items() if c)
    lev[(W, u, v)] = 'OPEN' if f[0] != 'RING-DEAD' else ('A' if keys <= LA else 'B' if keys <= LB else 'C')
sing = {}
for ln in open(singf):
    f = ln.split()
    if f and f[0] == 'W': sing[(f[1], f[3], f[5])] = (f[f.index('sing') + 1] == 'True')
bypair = collections.defaultdict(list)
for (W, u, v), L in lev.items():
    if L != 'OPEN':
        if (W, u, v) not in sing: L = 'OPEN'          # singular test not run
        elif sing[(W, u, v)]: L = 'OPEN'               # singular (bead) tiling: not treated
    bypair[(W, u)].append(L)
rank = {'A': 0, 'B': 1, 'C': 2, 'OPEN': 3}
out = collections.Counter(); outl = collections.Counter(); rows = []
for p, s in st.items():
    if s == 'CAND3':
        if t3v.get(p) == 'CERTIFIED': vd = 'CERT-T3'
        else:
            Ls = bypair.get(p, ['OPEN'])
            m = max(Ls, key=lambda x: rank[x]); vd = 'OPEN' if m == 'OPEN' else 'CERT-' + m
    else: vd = s
    out[vd] += 1; outl[vd] += lines[p]
    rows.append('PAIR %s W %s u %s lines %d%s' % (vd, p[0], p[1], lines[p], ' MULTI' if p in multi else ''))
print('# pairs %s' % dict(sorted(out.items())))
print('# lines %s' % dict(sorted(outl.items())))
print('# MULTI pairs (a further DR2^full word <= L): %d' % len(multi))
for r in sorted(rows): print(r)
