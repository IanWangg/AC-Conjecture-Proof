#!/usr/bin/env python3
"""Round 55, track exact: turn TILE lines of round55_exact_tgen (the T_3-tileable words of each pair) into the SURV queue of the
Lemma 1L' program (round55_exact_nfgeq.py test FILE 3 TMAX), pairs with fewest words first, words by length; words that already
have a verdict (NF-DEAD / NF-OPEN / NF-NA in the given verdict files) are skipped, so the queue is resumable.
usage: round55_exact_surv.py OUT TILEFILE... [--done NFOUT...]
"""
import sys, collections
a = sys.argv[1:]; out = a[0]; tiles = []; done_f = []; cur = tiles
for x in a[1:]:
    if x == '--done': cur = done_f; continue
    cur.append(x)
done = set()
for fn in done_f:
    for ln in open(fn):
        f = ln.split()
        if len(f) >= 7 and f[0].startswith('NF-') and f[0] != 'NF-TIMEOUT': done.add((f[2], f[4], f[6]))
pairs = collections.OrderedDict()
for fn in tiles:
    for ln in open(fn):
        f = ln.split()
        if not f or f[0] != 'TILE' or 'words' not in f: continue
        W = f[2]; u = f[f.index('u') + 1]; ws = f[f.index('words') + 2:]
        pairs[(W, u)] = [w for w in ws if (W, u, w) not in done]
order = sorted(pairs, key=lambda p: (len(pairs[p]), p))
n = 0
with open(out, 'w') as o:
    for p in order:
        for w in sorted(pairs[p], key=lambda w: (len(w), w)): o.write('SURV W %s u %s v %s\n' % (p[0], p[1], w)); n += 1
print('pairs', len(pairs), 'queued words', n, 'already done', len(done))
