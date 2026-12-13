#!/usr/bin/env python3
"""Round 32, track mech2: type-set heuristic on the length-25..28 census.

Reads the output of experiments/round27_newcand_enum.py (--lmin 25 --ltot 28, GAP index test) and groups the
Aut-classes into merged (frozen-move) classes.  For every trivial-group merged class it reports the torus types
of all member families, whether a consecutive type T(p,p+1) occurs, and whether the merged local group
(hidden reflections + state stabilisers, frames composed along frozen moves) is already infinite
(merged_group_order == 0 in the enumeration's convention = an escape is certified by local data).
Usage: python3 round32_mech2_census_filter.py ENUM.jsonl [classes_out.json]
"""
import sys, json
from collections import defaultdict
recs = [json.loads(l) for l in open(sys.argv[1])]
groups = defaultdict(list)
for r in recs:
    groups[r['merge_root']].append(r)
rows = []
for root, mem in groups.items():
    triv = mem[0]['trivial_group']
    if not triv: continue
    types = set()
    for r in mem:
        for t in r['types']:
            types.add(tuple(sorted(t)))
    minlen = min(r['length'] for r in mem)
    cons = any(q == p + 1 for (p, q) in types)
    t2only = all(p == 2 and q >= 5 for (p, q) in types)
    rep = min(mem, key=lambda r: (r['length'], r['canon']))
    rows.append(dict(root=root, minlen=minlen, types=sorted(types), consecutive=cons, t2only_ge5=t2only,
                     merged_order=mem[0]['merged_group_order'], n_aut=len(mem), rep=rep['canon'],
                     example=rep['example'], known=[r['known'] for r in mem if r['known']]))
rows.sort(key=lambda d: (d['minlen'], d['rep']))
def cat(d):
    if d['consecutive']: return 'consecutive'
    if d['t2only_ge5']: return 'T2only>=5'
    return 'other(no consecutive)'
from collections import Counter
cnt = Counter((cat(d), 'escape(local)' if d['merged_order'] == 0 else 'finite-so-far(%d)' % d['merged_order']) for d in rows)
print('trivial-group merged classes:', len(rows))
for k in sorted(cnt): print('  ', k, cnt[k])
print()
for d in rows:
    print(f"{cat(d):22s} minlen {d['minlen']:2d} order {d['merged_order']:2d} nAut {d['n_aut']:2d} types {d['types']} rep {d['rep']} known {d['known']}")
if len(sys.argv) > 2:
    json.dump(rows, open(sys.argv[2], 'w'))
