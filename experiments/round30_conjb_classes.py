#!/usr/bin/env python3
"""Round 30, track conjb: class lists for the escape calibration, from the Round 27 census
(results/round27_newcand_enum24.jsonl, one line per Aut-class with a finite merged group).

One component per merge root E<root>; representative = the member with frame_to_root = I of smallest canonical
length; SOURCE = its example pair, REF = the merged (certified) group in that frame, L = canonical length.
Output lines: NAME SOURCE REF L TYPES STATUS  (STATUS: triv | nontriv:<GAP index or -1 = undecided>).

Usage: python3 round30_conjb_classes.py ENUM24.jsonl OUTDIR
writes OUTDIR/classes_{o12nt,o4nt,o2nt,o4triv,o2triv,o12triv}.txt
"""
import collections
import json
import os
import sys


def tstr(t):
    return '+'.join('T(%d,%d)' % (min(a), max(a)) for a in t)


def main():
    rows = [json.loads(l) for l in open(sys.argv[1])]
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    comp = collections.defaultdict(list)
    for r in rows:
        comp[r['merge_root']].append(r)
    files = collections.defaultdict(list)
    for root, mem in sorted(comp.items()):
        cand = [r for r in mem if r['frame_to_root'] == [[1, 0], [0, 1]]]
        r = min(cand, key=lambda r: r['length'])
        ref = ';'.join('%d,%d,%d,%d' % (m[0][0], m[0][1], m[1][0], m[1][1]) for m in r['merged_group'])
        order = r['merged_group_order']
        triv = r['trivial_group']
        status = 'triv' if triv else 'nontriv:%s' % r['cosets_trivial_subgroup']
        types = '|'.join(sorted(set(tstr(x['types']) for x in mem)))
        key = 'o%d%s' % (order, 'triv' if triv else 'nt')
        files[key].append('E%d %s %s %d %s %s' % (root, ','.join(r['example']), ref, r['length'], types, status))
    for k, v in files.items():
        with open(os.path.join(out, 'classes_%s.txt' % k), 'w') as f:
            f.write('\n'.join(v) + '\n')
        print(k, len(v))


if __name__ == '__main__':
    main()
