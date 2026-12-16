#!/usr/bin/env python3
"""Round 54 `stable` (research/round-54-stable.md, section 3.3): tabulate the GAP output of round54_stable_gq.py.

  python3 -B round54_stable_gqtab.py DIR
DIR holds gq_sample.lt, gq_sample.tags (spine per line), gq_sample.out (classes 1-14, one GAP process) and pc/gq_I.out
(classes 15-60, one GAP process per class, "GQT" lines).  Prints per class #epimorphisms / #with proper H_Sigma image
for A5, S5, PSL(2,7), PSL(2,8), PSL(2,11), A6 ("-" = not finished in the time limit), then a summary per spine.
"""
import re, sys, glob, collections
S = sys.argv[1].rstrip('/') + '/'
tags = [l.strip() for l in open(S + 'gq_sample.tags')]
meta = [l.split()[:2] for l in open(S + 'gq_sample.lt')]
res = {}  # i -> {group: (nepi, nprop, ords)}
def parse_entries(text):
    out = []
    for m in re.finditer(r'\[\s*"([A-Za-z0-9*!]+)",\s*(\d+),\s*(-?\d+),\s*(-?\d+),\s*\[([^\]]*)\]\s*\]', text):
        name = m.group(1); ords = [int(x) for x in m.group(5).replace('\n', ' ').split(',') if x.strip()]
        out.append((name, int(m.group(3)), int(m.group(4)), ords))
    return out
# classes 1..14 from the first run (GQ lines, possibly wrapped)
txt = open(S + 'gq_sample.out').read()
for blk in re.split(r'(?=GQ \d+ )', txt):
    m = re.match(r'GQ (\d+) ', blk)
    if not m: continue
    i = int(m.group(1)); res[i] = {}
    for e in parse_entries(blk): res[i][re.sub(r'[*!].*$', '', e[0])] = e
for f in glob.glob(S + 'pc/gq_*.out'):
    txt = open(f).read()
    for blk in re.split(r'(?=GQT \d+ )', txt):
        m = re.match(r'GQT (\d+) ', blk)
        if not m: continue
        i = int(m.group(1)); res.setdefault(i, {})
        for e in parse_entries(blk.split('GQ ')[0]):
            base = re.sub(r'[*!].*$', '', e[0]); res[i][base] = e
G = ['A5', 'S5', 'L27', 'L28', 'L211', 'A6']
by = collections.OrderedDict()
for i in range(1, len(tags) + 1):
    by.setdefault(tags[i - 1], []).append(i)
print('per class: i spine tw V | group: #epis/#proper (entry name if a variant presentation was used; - = not finished)')
for sp, idx in by.items():
    for i in idx:
        r = res.get(i, {})
        cells = []
        for g in G:
            if g in r:
                e = r[g]; cells.append('%s %d/%d%s' % (g, e[1], e[2], '' if e[0] == g else ' (' + e[0] + ')'))
            else:
                cells.append('%s -' % g)
        print('%2d %-10s tw=%s V=%s | %s' % (i, sp, meta[i - 1][0], meta[i - 1][1], ', '.join(cells)))
print()
print('summary per spine: classes done per group; classes with an epimorphism; classes with an epimorphism with proper H_Sigma image (= in Q_G); min/max #epis')
for sp, idx in by.items():
    parts = []
    for g in G:
        done = [res[i][g] for i in idx if i in res and g in res[i] and res[i][g][1] >= 0]
        nq = sum(1 for e in done if e[2] > 0); ne = sum(1 for e in done if e[1] > 0)
        rng = (min(e[1] for e in done), max(e[1] for e in done)) if done else ('-', '-')
        parts.append('%s %d done, %d epi, %d in Q, #epis %s..%s' % (g, len(done), ne, nq, rng[0], rng[1]))
    print('%-10s | %s' % (sp, '; '.join(parts)))
