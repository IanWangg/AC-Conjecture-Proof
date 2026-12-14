#!/usr/bin/env python3
"""Round 35, track scale: collect a minimal set of separation certificate lines that refutes every candidate of a
CAND file (or every half of a half list).  For each candidate the first separated half is chosen, preferring
permutation, then SL(2,p), then metabelian certificates (cheapest to check first); a half already chosen for another
candidate is reused.  Writes OUTPREFIX_perm.txt (round31_bridge2_check.py sep), OUTPREFIX_sl2.txt
(round32_conj_sl2check.py) and OUTPREFIX_meta.txt (round34_twisted_metacheck.py / .g); prints the counts.
Usage: round35_scale_collect.py cand|halves FILE OUTPREFIX SEPFILE...
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round32_bridge3_halves import read_cands, key
from round35_scale_status import isword

def main():
    mode, fn, outp = sys.argv[1:4]
    lines = {}
    rank = {'PERM': 0, 'SL2': 1, 'META': 2}
    for sf in sys.argv[4:]:
        for l in open(sf):
            f = l.split()
            if len(f) < 5 or f[0] not in ('SEP', 'METASEP'):
                continue
            ws = f[1:4]
            if not all(isword(w) for w in ws):
                continue
            kind = 'META' if f[0] == 'METASEP' else ('SL2' if f[4].startswith('p=') else 'PERM')
            k = key(tuple(ws))
            if k not in lines or rank[kind] < rank[lines[k][0]]:
                lines[k] = (kind, l.rstrip('\n'))
    chosen = {}
    units = []
    if mode == 'cand':
        for d in read_cands(fn):
            units.append([key(d['H1']), key(d['H2'])])
    else:
        for l in open(fn):
            ws = [s for s in l.split() if isword(s)]
            if len(ws) >= 3:
                units.append([key(tuple(ws[:3]))])
    nopen = 0
    for ks in units:
        if any(k in chosen for k in ks):
            continue
        av = [k for k in ks if k in lines]
        if not av:
            nopen += 1; continue
        k = min(av, key=lambda k: rank[lines[k][0]])
        chosen[k] = lines[k]
    cnt = {}
    outs = {kd: open('%s_%s.txt' % (outp, kd.lower()), 'w') for kd in rank}
    for k, (kind, l) in chosen.items():
        outs[kind].write(l + '\n'); cnt[kind] = cnt.get(kind, 0) + 1
    for o in outs.values():
        o.close()
    print('units %d: refuted %d, open %d; certificate lines %s' % (len(units), len(units) - nopen, nopen, cnt))

if __name__ == '__main__':
    main()
