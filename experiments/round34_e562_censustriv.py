#!/usr/bin/env python3
"""Round 34, track e562: post-process a census file of experiments/round27_newcand_enum.py.

For every merged (frozen-move) class with a finite certified local group, list the torus types of its members,
mark T(2,.)-only classes (all types T(2,q), q >= 5, hence no consecutive T(p,p+1)), and re-test triviality of
the group of every T(2,.)-only class whose coset enumeration over the trivial subgroup did not finish (index -1),
by GAP coset enumerations over <x> and over <y> (index 1 over <x> means G = <x> is cyclic, hence G = G^ab = 1
since det = +-1).  Prints one line per T(2,.)-only class.

Usage: python3 round34_e562_censustriv.py ENUM.jsonl [--maxcosets N] [--minlen L]
"""
import json
import subprocess
import sys
from collections import defaultdict


def gw(w):
    return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w)


def gap_xy(pairs, maxcosets):
    lines = ['F := FreeGroup("a","b");; a := F.1;; b := F.2;;']
    for (r, s) in pairs:
        rr, ss = gw(r).replace('x', 'a').replace('y', 'b'), gw(s).replace('x', 'a').replace('y', 'b')
        lines.append('G := F/[%s, %s];;' % (rr, ss))
        for gen in ('1', '2'):
            lines.append('t := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), '
                         '[FreeGeneratorsOfFpGroup(G)[%s]] : max := %d, silent := true);;' % (gen, maxcosets))
            lines.append('if t = fail then Print("IDX%s -1\\n"); else Print("IDX%s ", Length(t[1]), "\\n"); fi;'
                         % (gen, gen))
    lines.append('QUIT;')
    out = subprocess.run(['gap', '-q', '-b', '-o', '2g'], input='\n'.join(lines) + '\n',
                         capture_output=True, text=True).stdout
    i1 = [int(l.split()[1]) for l in out.splitlines() if l.startswith('IDX1 ')]
    i2 = [int(l.split()[1]) for l in out.splitlines() if l.startswith('IDX2 ')]
    assert len(i1) == len(pairs) == len(i2), out[-1000:]
    return list(zip(i1, i2))


def main():
    fn = sys.argv[1]
    maxc = int(sys.argv[sys.argv.index('--maxcosets') + 1]) if '--maxcosets' in sys.argv else 2000000
    minlen = int(sys.argv[sys.argv.index('--minlen') + 1]) if '--minlen' in sys.argv else 0
    recs = [json.loads(l) for l in open(fn)]
    groups = defaultdict(list)
    for r in recs:
        groups[r['merge_root']].append(r)
    rows = []
    for root, mem in groups.items():
        types = set()
        for r in mem:
            for t in r['types']:
                types.add(tuple(sorted(t)))
        t2only = all(p == 2 and q >= 5 for (p, q) in types)
        if not t2only:
            continue
        rep = min(mem, key=lambda r: (r['length'], r['canon']))
        if rep['length'] < minlen:
            continue
        rows.append(dict(minlen=rep['length'], order=mem[0]['merged_group_order'], types=sorted(types),
                         idx=mem[0].get('cosets_trivial_subgroup'), canon=rep['canon'], example=rep['example'],
                         known=[r['known'] for r in mem if r['known']], naut=len(mem)))
    rows.sort(key=lambda d: (d['minlen'], d['canon']))
    todo = [d for d in rows if d['idx'] != 1]
    if todo:
        res = gap_xy([tuple(d['canon']) for d in todo], maxc)
        for d, (a, b) in zip(todo, res):
            d['idx_x'], d['idx_y'] = a, b
    for d in rows:
        if d['idx'] == 1:
            st = 'trivial (index 1 over 1)'
        elif d.get('idx_x') == 1 or d.get('idx_y') == 1:
            st = 'trivial (index 1 over <x> or <y>: %s/%s)' % (d['idx_x'], d['idx_y'])
        elif d['idx'] is not None and d['idx'] > 1:
            st = 'NONTRIVIAL (|G| = %d)' % d['idx']
        elif (d.get('idx_x') or 0) > 1 or (d.get('idx_y') or 0) > 1:
            # a completed coset enumeration over <x> (or <y>) with index k > 1 is a transitive action of degree k
            st = 'NONTRIVIAL (index over <x>, <y>: %s %s)' % (d['idx_x'], d['idx_y'])
        else:
            st = 'undecided (indices over 1, <x>, <y>: %s %s %s)' % (d['idx'], d.get('idx_x'), d.get('idx_y'))
        print('T2ONLY minlen %2d order %2d nAut %d types %s canon %s,%s known %s : %s'
              % (d['minlen'], d['order'], d['naut'], d['types'], d['canon'][0], d['canon'][1], d['known'], st))


if __name__ == '__main__':
    main()
