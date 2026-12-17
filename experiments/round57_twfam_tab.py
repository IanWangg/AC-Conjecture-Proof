#!/usr/bin/env python3
"""Round 57 twfam: tables from the .tab files of experiments/round57_twfam_escal.c.
For every run: members, members with a pair not separated by SL(2, p <= PMAX) ("SL(2)-late"), survivors of the whole
escalation, and the first family (in the fixed escalation order: SL(2, p) by increasing p, then the permutation groups in
the order of the run) that separates each pair.  For runs with --permall also the rate at which each family separates each
pair over all members (independence test).
usage: python3 experiments/round57_twfam_tab.py TABFILE... [--ids NAME:i,j,...] [--rates]"""
import sys
from collections import Counter, defaultdict


def parse(fn):
    rows = []
    for ln in open(fn):
        t = ln.split()
        if not t or t[0] != 'MEM':
            continue
        i, L = int(t[1]), int(t[2])
        k = t.index('SL2')
        j = k + 1
        sl = []
        while j < len(t) and t[j] not in ('|', 'SEP', 'SURVIVOR'):
            sl.append(t[j]); j += 1
        groups = []
        if j < len(t) and t[j] == '|':
            j += 1
            while t[j] not in ('SEP', 'SURVIVOR'):
                groups.append((t[j], int(t[j + 1]), t[j + 2])); j += 3
        rows.append(dict(i=i, L=L, sl=sl, groups=groups, status=t[j]))
    return rows


def first_family(r, k):
    if r['sl'][k] != 'none':
        return 'SL2(' + r['sl'][k][:-1] + ')' + r['sl'][k][-1]
    for (g, nh, bits) in r['groups']:
        if bits[k] == '1':
            return g
    return 'none'


def main():
    a = sys.argv[1:]
    files = [x for x in a if x.endswith('.tab')]
    ids = {}
    if '--ids' in a:
        for spec in a[a.index('--ids') + 1].split(';'):
            nm, l = spec.split(':')
            ids[nm] = set(int(z) for z in l.split(','))
    tot = Counter()
    for fn in files:
        rows = parse(fn)
        name = fn.split('/')[-1][:-4]
        npair = len(rows[0]['sl']) if rows else 0
        late = [r for r in rows if 'none' in r['sl']]
        surv = [r for r in rows if r['status'] == 'SURVIVOR']
        tot['members'] += len(rows); tot['late'] += len(late); tot['surv'] += len(surv)
        print(f'== {name}: {len(rows)} members (|w| {min(r["L"] for r in rows)}-{max(r["L"] for r in rows)}), '
              f'{len(late)} SL(2)-late, {len(surv)} survivors')
        ff = Counter()
        for r in late:
            ff[tuple(first_family(r, k) for k in range(npair))] += 1
        for r in late:
            print(f'   late #{r["i"]} |w| = {r["L"]}: SL2 {" ".join(r["sl"])}; first family per pair: '
                  f'{", ".join(first_family(r, k) for k in range(npair))}')
        if name in ids:
            for r in rows:
                if r['i'] in ids[name]:
                    print(f'   member #{r["i"]} |w| = {r["L"]}: SL2 {" ".join(r["sl"])}; first family per pair: '
                          f'{", ".join(first_family(r, k) for k in range(npair))}; separating groups per pair: ' +
                          '; '.join(','.join(g for (g, nh, b) in r['groups'] if b[k] == '1') or '-' for k in range(npair)))
        if '--rates' in a and rows and rows[0]['groups']:
            gn = [g for (g, _, _) in rows[0]['groups']]
            rate = defaultdict(lambda: [0] * npair)
            homs = Counter()
            for r in rows:
                for (g, nh, bits) in r['groups']:
                    homs[g] += nh > 0
                    for k in range(npair):
                        rate[g][k] += bits[k] == '1'
            print('   rates (members with a hom / pair separated, per pair):')
            print('   ' + '  '.join(f'{g}:{homs[g]}/{"/".join(str(x) for x in rate[g])}' for g in gn))
            # independence of SL(2)-late-ness and group separation: first SL(2) prime of the last pair
            def lastp(r):
                v = [int(s[:-1]) if s != 'none' else 99 for s in r['sl']]
                return max(v)
            bins = [(3, 5), (7, 13), (17, 29), (31, 61), (99, 99)]
            for g in ('S7', 'S8', 'PSL33', 'PSU33', 'PSp43', 'PSL35'):
                if g not in gn:
                    continue
                cells = []
                for lo, hi in bins:
                    sub = [r for r in rows if lo <= lastp(r) <= hi]
                    sep = sum(1 for r in sub if all(c == '1' for c in {gg: b for (gg, nh, b) in r['groups']}[g]))
                    cells.append(f'{sep}/{len(sub)}')
                print(f'   {g}: all pairs separated, by last SL(2) prime bin {bins}: {" ".join(cells)}')
    print(f'TOTAL: {tot["members"]} members, {tot["late"]} SL(2)-late, {tot["surv"]} survivors')


if __name__ == '__main__':
    main()
