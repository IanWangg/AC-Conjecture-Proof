#!/usr/bin/env python3
"""Round 55 `stable` (research/round-55-stable.md, section 1): tabulate low-tw biased walks.

For every walk output file SPINE_cCAP_sSEED.lt (class-list lines "tw V code", one per recorded step, from Round 53's
walk53) the distinct classes are counted, by tw, and the distinct classes with tw <= 3 are written to
OUTDIR/low_SPINE_cCAP.lt (tw 2 and 3) and OUTDIR/tw01_SPINE_cCAP.lt (tw 0 and 1).

  python3 -I -B round55_stable_walktab.py OUTDIR FILE.lt ...
"""
import collections
import os
import re
import sys

outdir = sys.argv[1]
groups = collections.defaultdict(set)
for fn in sys.argv[2:]:
    m = re.match(r'(.+)_c(\d+)_s(\d+)\.lt$', os.path.basename(fn))
    if not m:
        continue
    key = (m.group(1), int(m.group(2)))
    for line in open(fn):
        if line.strip():
            groups[key].add(line.strip())
print('spine cap | distinct | tw0 tw1 tw2 tw3 tw>=4 | V range | V range of tw<=3 classes')
for key in sorted(groups):
    rows = [l.split(' ', 2) for l in groups[key]]
    cnt = collections.Counter(min(int(r[0]), 4) for r in rows)
    vs = [int(r[1]) for r in rows]
    lowv = [int(r[1]) for r in rows if int(r[0]) <= 3]
    print('%s %d | %d | %d %d %d %d %d | %d-%d | %s' % (key[0], key[1], len(rows), cnt[0], cnt[1], cnt[2], cnt[3], cnt[4],
          min(vs), max(vs), '%d-%d' % (min(lowv), max(lowv)) if lowv else '-'))
    with open(os.path.join(outdir, 'low_%s_c%d.lt' % key), 'w') as f:
        for l in sorted(groups[key]):
            if l.split()[0] in ('2', '3'):
                f.write(l + '\n')
    with open(os.path.join(outdir, 'tw01_%s_c%d.lt' % key), 'w') as f:
        for l in sorted(groups[key]):
            if l.split()[0] in ('0', '1'):
                f.write(l + '\n')
