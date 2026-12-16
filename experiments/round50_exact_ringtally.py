#!/usr/bin/env python3
"""Round 50, track exact: per-candidate levels and per-pair verdicts of the ring / arc check.

usage: python3 round50_exact_ringtally.py RINGOUT SINGFILE R49TALLY.gz > results/round50_exact_ring455.txt
  RINGOUT  = output of round50_exact_ring.py test (one RING-DEAD / RING-OPEN line per candidate, with 'used' reasons)
  SINGFILE = lines 'W .. u .. v .. sing True|False' (does v have a singular (bead) T_3-tiling: round49_exact_gapfilter with only
             bead tilings accepted)
  R49TALLY = results/round49_exact_s3_lam36_tally.txt.gz (lines per pair)
levels: DEAD-A = every non-singular tiling killed by edge / cost (column-side lemma) / arc lemma; DEAD-B = also Ring Lemma I / II;
DEAD-C = also the one-layer sector / two-layer DP (report section 1.6); OPEN = a non-singular tiling survives; OPEN-SINGULAR = v
has a singular (bead) T_3-tiling (not treated)."""
import sys, ast, gzip, collections

ringout, singfile, tallyf = sys.argv[1:4]
sing = {}
for ln in open(singfile):
    f = ln.split()
    if not f or f[0] != 'W': continue
    sing[(f[1], f[3], f[5])] = (f[f.index('sing') + 1] == 'True')
lines = {}
for ln in gzip.open(tallyf, 'rt'):
    if ln.startswith('PAIR'):
        f = ln.split(); lines[(f[2], f[6])] = (int(f[f.index('lines') + 1]), f[-1])
LA = {'edge', 'cost', 'arc'}; LB = LA | {'ringI', 'ringII'}
per = {}; out = []
for ln in open(ringout):
    f = ln.split(); W, u, v = f[2], f[4], f[6]
    used = ast.literal_eval(ln[ln.index(' used ') + 6:].strip())
    keys = set(k for k, c in used.items() if c)
    if sing[(W, u, v)]: L = 'OPEN-SINGULAR'
    elif f[0] != 'RING-DEAD': L = 'OPEN'
    elif keys <= LA: L = 'DEAD-A'
    elif keys <= LB: L = 'DEAD-B'
    else: L = 'DEAD-C'
    per[(W, u, v)] = L
    out.append('%s %s' % (L, ln.strip()))
pairs = collections.defaultdict(list)
for (W, u, v), L in per.items(): pairs[(W, u)].append(L)
rank = {'DEAD-A': 0, 'DEAD-B': 1, 'DEAD-C': 2, 'OPEN': 3, 'OPEN-SINGULAR': 3}
verdict = {}
for p, Ls in pairs.items():
    m = max(Ls, key=lambda x: rank[x])
    verdict[p] = 'OPEN' if rank[m] == 3 else {'DEAD-A': 'CERT-A', 'DEAD-B': 'CERT-B', 'DEAD-C': 'CERT-C'}[m]
cc = collections.Counter(per.values())
pc = collections.Counter(verdict.values()); pl = collections.Counter()
for p, vd in verdict.items(): pl[vd] += lines[p][0]
assert all(lines[p][1] == 'OPEN' for p in pairs) and len(pairs) == sum(1 for x in lines.values() if x[1] == 'OPEN')
print('# Round 50 exact: ring / arc check (experiments/round50_exact_ring.py test) on the 455 T_3 survivors of Round 49')
print('# (results/round49_exact_s3_lam36_survivors.txt: V20b bwl 27, L = 27, sigma_max = 3, lambda3 in {3, 6}; 175 open pairs, 594 lines).')
print('# Candidate levels: DEAD-A = every non-singular T_3 tiling (every explicit edge choice) killed by the edge model / the cost with')
print('# the column-side lemma / the arc lemma; DEAD-B = also Ring Lemma Case I or II; DEAD-C = also the one-layer sector DP (section 1.6);')
print('# OPEN = some non-singular tiling survives; OPEN-SINGULAR = v also has a singular (bead) T_3 tiling, which the ring check does not treat.')
print('# Pair verdict = worst candidate: CERT-A / CERT-B / CERT-C (all candidates dead at that level or better), OPEN otherwise.')
print('# candidates: %s' % dict(sorted(cc.items())))
print('# pairs: %s ; lines: %s' % (dict(sorted(pc.items())), dict(sorted(pl.items()))))
for x in out: print(x)
print('# per pair: PAIR verdict W u lines candidate-levels')
for p in sorted(pairs):
    print('PAIR %s W %s u %s lines %d %s' % (verdict[p], p[0], p[1], lines[p][0], ' '.join(sorted(pairs[p]))))
