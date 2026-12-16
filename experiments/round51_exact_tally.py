#!/usr/bin/env python3
"""Round 51, track exact: per-candidate levels and per-pair verdicts after the bead check and Lemma 1L' (research/round-51-exact.md).

usage: python3 round51_exact_tally.py R50FILE OLFILE BEADFILE [OLLOOSE]
  R50FILE  = a Round 50 result with the ring-check lines (RING-DEAD / RING-OPEN ... used {...}), the singular-test lines
             (W .. u .. v .. sing True|False) and PAIR lines with line counts: results/round50_exact_ring455.txt (V20b bwl 27),
             results/round50_exact_b25lam5.txt.gz / b26lam5.txt.gz (lambda3 = 5 pipeline), results/round50_exact_others.txt
  OLFILE   = output of round51_exact_onelayer.py test (OL-DEAD / OL-OPEN per candidate; aligned fold escape)
  BEADFILE = output of round51_exact_bead.py test (BEAD-DEAD / BEAD-OPEN per candidate: singular tilings only, level A for beads)
  OLLOOSE  = optional: the same onelayer run with OL_FOLD=loose (Round 50's escape), for comparison
Candidate levels (Round 50's ring levels for the non-singular tilings, as round50_exact_ringtally.py):
  A   = non-singular tilings dead at Round 50 level A or B (edge / cost + Col / arc lemma / ring lemma), and no singular tiling or every
        singular tiling dead at bead level A (BEAD-DEAD: per-bead budget, corner Col, bead arc lemma);
  1L  = otherwise, every tiling (non-singular and singular) dead in round51_exact_onelayer.py (levels A + Lemma 1L' + Lemma S0 with
        the aligned fold escapes);
  OPEN = otherwise.
Pair verdicts: CERT-A (every candidate A), CERT-1L (every candidate A or 1L, some 1L), OPEN.  Only pairs that Round 50 left at
CERT-C or OPEN (or whose candidates are listed in OLFILE) change; Round 50's CERT-A / CERT-B / CERT-T3 / EXACT1 / U3SITE stay."""
import sys, gzip, ast, collections


def opn(fn):
    return gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)


def read_verdicts(fn, tag):
    out = {}
    if not fn: return out
    for ln in open(fn):
        f = ln.split()
        if not f or not f[0].startswith(tag): continue
        out[(f[2], f[4], f[6])] = f[0]
    return out


r50, olf, beadf = sys.argv[1:4]
loosef = sys.argv[4] if len(sys.argv) > 4 else None
LA = {'edge', 'cost', 'arc'}; LB = LA | {'ringI', 'ringII'}
lev50 = {}; sing = {}; pair_lines = {}; pair_v50 = {}
for ln in opn(r50):
    f = ln.split()
    if not f: continue
    if f[0] in ('RING-DEAD', 'RING-OPEN') or (len(f) > 1 and f[1] in ('RING-DEAD', 'RING-OPEN')):
        g = f if f[0].startswith('RING') else f[1:]
        W, u, v = g[2], g[4], g[6]
        if g is not f: sing[(W, u, v)] = (f[0] == 'OPEN-SINGULAR')        # ring455 format: level prefix, OPEN-SINGULAR = bead tiling
        used = ast.literal_eval(ln[ln.index(' used ') + 6:].strip()); keys = set(k for k, c in used.items() if c)
        lev50[(W, u, v)] = 'OPEN' if g[0] != 'RING-DEAD' else ('A' if keys <= LA else 'B' if keys <= LB else 'C')
    elif f[0] == 'W' and 'sing' in f:
        sing[(f[1], f[3], f[5])] = (f[f.index('sing') + 1] == 'True')
    elif f[0] == 'PAIR' and f[1] not in ('W',) and 'lines' in f:      # verdict lines only (T_3-tally 'PAIR W ..' lines skipped)
        W = f[f.index('W') + 1]; u = f[f.index('u') + 1]
        pair_lines[(W, u)] = int(f[f.index('lines') + 1]); pair_v50[(W, u)] = f[1]
ol = read_verdicts(olf, 'OL-'); bead = read_verdicts(beadf, 'BEAD-'); loose = read_verdicts(loosef, 'OL-')
lev = {}; why = collections.Counter()
for c, L50 in lev50.items():
    s = sing.get(c)
    if L50 in ('A', 'B') and (s is False or bead.get(c) == 'BEAD-DEAD'):
        lev[c] = 'A'; why['A (R50 A/B' + (', bead-A)' if s else ')')] += 1
    elif ol.get(c) == 'OL-DEAD':
        lev[c] = '1L'; why['1L (R50 %s%s)' % (L50, '+sing' if s else '' if s is False else '+singuntested')] += 1
    elif c in ol:
        lev[c] = 'OPEN'; why['OPEN (R50 %s%s)' % (L50, '+sing' if s else '' if s is False else '+singuntested')] += 1
    else:
        lev[c] = 'OPEN' if (L50 not in ('A', 'B') or s is not False) else 'A'
        why['%s (not in OLFILE, R50 %s, sing %s)' % (lev[c], L50, s)] += 1
bypair = collections.defaultdict(list)
for (W, u, v), L in lev.items(): bypair[(W, u)].append(((W, u, v), L))
rank = {'A': 0, '1L': 1, 'OPEN': 2}
rows = []; tot = collections.Counter(); totl = collections.Counter(); change = collections.Counter()
for p in sorted(pair_v50):
    v50 = pair_v50[p]
    if p in bypair and v50 not in ('CERT-T3', 'EXACT1', 'U3SITE'):
        m = max((L for _, L in bypair[p]), key=lambda x: rank[x])
        vd = {'A': 'CERT-A', '1L': 'CERT-1L', 'OPEN': 'OPEN'}[m]
        if v50 in ('CERT-A', 'CERT-B') and vd != 'CERT-A': vd = v50          # Round 50's level A / B verdicts stand
    else: vd = v50
    tot[vd] += 1; totl[vd] += pair_lines[p]; change['%s -> %s' % (v50, vd)] += 1
    rows.append((vd, p, v50))
print('# Round 51 exact tally: %s ; OL %s ; bead %s%s' % (r50, olf, beadf, (' ; loose ' + loosef) if loosef else ''))
print('# candidates: %s' % dict(sorted(collections.Counter(lev.values()).items())))
for k, c in sorted(why.items()): print('#   %-45s %d' % (k, c))
print('# pairs: %s' % dict(sorted(tot.items())))
print('# lines: %s' % dict(sorted(totl.items())))
print('# Round 50 -> Round 51: %s' % dict(sorted(change.items())))
if loose:
    lc = collections.Counter((ol.get(c, '-'), loose.get(c, '-')) for c in ol)
    print('# aligned vs loose fold escape (candidates in OLFILE): %s' % dict(sorted(lc.items())))
for vd, p, v50 in rows:
    cands = bypair.get(p, [])
    if vd in ('OPEN', 'CERT-1L') or v50 in ('OPEN', 'CERT-C'):
        print('PAIR %s W %s u %s lines %d R50 %s candidates %d %s' % (vd, p[0], p[1], pair_lines[p], v50, len(cands),
              ' '.join('%s:%s' % (c[2], L) for c, L in sorted(cands) if L != 'A')))
