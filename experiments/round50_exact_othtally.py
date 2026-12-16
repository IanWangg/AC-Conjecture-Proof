#!/usr/bin/env python3
"""Round 50, track exact: the ring check on Round 49's remaining sigma_max = 3 candidates of V22 bwl 24 (L = 28) and E562 bwl 32 (L = 32).

usage: round50_exact_othtally.py extract SPLITDIR > SURVFILE
         the T_3-tileable candidates that Round 49 left unseparated (UNSEP lines of certificates/round49_exact_sep_k8.txt and
         certificates/round49_exact_sep_k8_e562.txt) whose W belongs to a v22_b24_s3_* / e562_b32_s3_* split file (R49's split);
       round50_exact_othtally.py tally SURVFILE RINGOUT SINGOUT
         per-pair verdicts (line counts and closures from R49's T_3 tallies in results/round49_exact_q3.txt / q3b.txt):
         CERT-A / B / C = every unseparated candidate of the pair dies in round50_exact_ring.py at that level and has no singular
         (bead) T_3 tiling (round50_exact_singular.py --singonly); OPEN otherwise.  The other candidates of these pairs were removed
         by Round 49 (T_3, or a checked S_k separation)."""
import sys, os, ast, collections
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
mode = sys.argv[1]
if mode == 'extract':
    sd = sys.argv[2]; own = {}
    for b in ['v22_b24_s3_lam1', 'v22_b24_s3_lam4', 'e562_b32_s3_lam2', 'e562_b32_s3_lam5']:
        for ln in open(os.path.join(sd, b + '.txt')):
            f = ln.split()
            if f and not f[0].startswith('#'): own[f[0]] = b
    for fn in ['certificates/round49_exact_sep_k8.txt', 'certificates/round49_exact_sep_k8_e562.txt']:
        for ln in open(R + fn):
            f = ln.split()
            if f and f[0] == 'UNSEP' and f[2] in own: print('SURV W %s u %s v %s' % (f[2], f[4], f[6]))
    sys.exit(0)
survf, ringf, singf = sys.argv[2:5]
lines = {}; clos = {}
for fn in ['results/round49_exact_q3.txt', 'results/round49_exact_q3b.txt']:
    sec = None
    for ln in open(R + fn):
        if ln.startswith('## '): sec = ln.split()[1]; continue
        if ln.startswith('PAIR W'):
            f = ln.split(); p = (f[2], f[f.index('u') + 1]); lines[p] = int(f[f.index('lines') + 1]); clos[p] = sec
LA = {'edge', 'cost', 'arc'}; LB = LA | {'ringI', 'ringII'}
lev = {}
for ln in open(ringf):
    if not ln.startswith('RING'): continue
    f = ln.split(); used = ast.literal_eval(ln[ln.index(' used ') + 6:].strip()); keys = set(k for k, c in used.items() if c)
    lev[(f[2], f[4], f[6])] = 'OPEN' if f[0] != 'RING-DEAD' else ('A' if keys <= LA else 'B' if keys <= LB else 'C')
sing = {}
for ln in open(singf):
    f = ln.split()
    if f and f[0] == 'W': sing[(f[1], f[3], f[5])] = (f[f.index('sing') + 1] == 'True')
cands = [tuple(l.split()[2:7:2]) for l in open(survf) if l.startswith('SURV')]
bypair = collections.defaultdict(list); clev = collections.Counter(); nsing = 0
for c in cands:
    L = lev.get(c, 'OPEN'); clev[L] += 1
    if L != 'OPEN' and (c not in sing or sing[c]):
        nsing += (c in sing and sing[c]); L = 'OPEN'
    bypair[c[:2]].append(L)
rank = {'A': 0, 'B': 1, 'C': 2, 'OPEN': 3}
res = collections.Counter(); resl = collections.Counter(); rows = []
for p, Ls in bypair.items():
    m = max(Ls, key=lambda x: rank[x]); vd = 'OPEN' if m == 'OPEN' else 'CERT-' + m
    cl = clos.get(p, '?').rsplit('_', 2)[0]; res[(cl, vd)] += 1; resl[(cl, vd)] += lines.get(p, 0)
    rows.append('PAIR %s %s W %s u %s lines %d candidates %d' % (vd, clos.get(p, '?'), p[0], p[1], lines.get(p, 0), len(Ls)))
print('# candidates %d: ring levels %s; ring-dead but with a bead tiling: %d; singular test run on %d'
      % (len(cands), dict(sorted(clev.items())), nsing, len(sing)))
for k in sorted(res): print('# %s %s pairs %d lines %d' % (k[0], k[1], res[k], resl[k]))
for r in sorted(rows): print(r)
