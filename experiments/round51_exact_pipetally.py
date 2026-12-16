#!/usr/bin/env python3
"""Round 51, track exact: per-pair verdicts of the pipeline DR2^full + weak C3 (round48_exact_dr3 --full certify3) -> T_3
(round49_exact_tile test, tallied by round49_exact_tally.py) -> Lemma 1L' program (round51_exact_onelayer.py test, which runs the
edge / cost / arc levels itself) on one closure file (research/round-51-exact.md section 3).

usage: round51_exact_pipetally.py C3OUT T3TALLY OLOUT [MINCAPOUT]
verdicts: EXACT1 (DR2^full = {u}, no weak C3 candidate), CERT-T3 (no candidate has a T_3 tiling), CERT-A (every T_3-tileable candidate
dies at level A / B: edge, cost with Col, arc lemma, ring lemma I; bead tilings: per-bead budget, corner Col, bead arc lemma),
CERT-1L (every T_3-tileable candidate dies, some only by Lemma 1L' / S0), OPEN (some candidate keeps a tiling), T3-OPEN-NOT-RUN
(T_3 keeps a candidate and the Lemma 1L' program was not run, or not on all of them), U3SITE (u has a 3-site), NON-EXACT (a further DR2^full word <= L not joined at cap L), MULTI (a further DR2^full
word <= L besides u; exact iff that word is joined at cap L: MINCAPOUT lines 'MINCAP W .. u .. v .. mincap M')."""
import sys, os, ast, collections
c3, t3, olf = sys.argv[1:4]
mcf = sys.argv[4] if len(sys.argv) > 4 and os.path.exists(sys.argv[4]) else None     # missing mincap file: MULTI flags show '?'
st = {}; lines = {}; multi = {}; L = {}
for ln in open(c3):
    if not ln.startswith('CERT3'): continue
    f = ln.split(); W = f[2]; u = f[f.index('u') + 1]
    toks = [t for t in f if t in ('EXACT1', 'CAND3', 'U3SITE', 'SKIP-BUDGET', 'MULTI')]
    st[(W, u)] = toks[-1] if toks else f[-1]
    lines[(W, u)] = int(f[f.index('lines') + 1]); L[(W, u)] = int(f[f.index('L') + 1])
    if 'DR2<=L' in f and int(f[f.index('DR2<=L') + 1]) > 1:
        multi[(W, u)] = [t.split('[')[0] for t in f if '[' in t]
t3v = {}; t3n = {}
for ln in open(t3):
    if ln.startswith('PAIR'):
        f = ln.split(); t3v[(f[2], f[6])] = f[-1]; t3n[(f[2], f[6])] = int(f[f.index('tileable') + 1])
lev = {}
for ln in open(olf):
    f = ln.split()
    if not f or not f[0].startswith('OL-'): continue
    W, u, v = f[2], f[4], f[6]
    info = ast.literal_eval(ln[ln.index('{'):].strip())
    keys = set(info.get('stats', {}).keys())
    if f[0] == 'OL-DEAD': lev[(W, u, v)] = 'A' if keys <= {'arc', 'cost', 'ringI'} else '1L'
    else: lev[(W, u, v)] = 'OPEN'
mc = {}
if mcf:
    for ln in open(mcf):
        f = ln.split()
        if f and f[0] == 'MINCAP':
            m = f[f.index('mincap') + 1]
            mc[(f[2], f[4], f[6])] = int(m) if m.isdigit() else 10 ** 9
bypair = collections.defaultdict(list)
for (W, u, v), x in lev.items(): bypair[(W, u)].append(x)
rank = {'A': 0, '1L': 1, 'OPEN': 2}
out = collections.Counter(); outl = collections.Counter(); rows = []
for p, s in sorted(st.items()):
    if s == 'CAND3':
        if t3v.get(p) == 'CERTIFIED': vd = 'CERT-T3'
        elif 'OPEN' in bypair.get(p, []): vd = 'OPEN'
        elif len(bypair.get(p, [])) < t3n.get(p, 1): vd = 'T3-OPEN-NOT-RUN'      # Lemma 1L' program not (fully) run on its candidates
        else: vd = {'A': 'CERT-A', '1L': 'CERT-1L'}[max(bypair[p], key=lambda x: rank[x])]
    else: vd = s
    flag = ''
    if p in multi:
        ms = [mc.get((p[0], p[1], w)) for w in multi[p]]
        flag = ' MULTI mincap ' + ','.join(str(m) if m is not None and m < 10 ** 9 else ('>L' if m else '?') for m in ms)
        if any(m is None or m > L[p] for m in ms): flag += ' (sigma-3 part %s)' % vd; vd = 'NON-EXACT'   # a partner <= L not joined
        elif vd == 'MULTI': vd = 'EXACT-JOINED'                          # no weak C3 candidate, every further word joined at cap L
    out[vd] += 1; outl[vd] += lines[p]
    rows.append('PAIR %s W %s u %s lines %d%s' % (vd, p[0], p[1], lines[p], flag))
print('# Round 51 exact pipeline tally: %s ; %s ; %s%s' % (c3, t3, olf, (' ; ' + mcf) if mcf else ''))
print('# pairs %s' % dict(sorted(out.items())))
print('# lines %s' % dict(sorted(outl.items())))
print('# candidates (T_3-tileable) %s' % dict(sorted(collections.Counter(lev.values()).items())))
print('# MULTI pairs %d, of which not joined at cap L (NON-EXACT): %d' % (len(multi), sum(1 for r in rows if r.startswith('PAIR NON-EXACT'))))
for r in rows: print(r)
