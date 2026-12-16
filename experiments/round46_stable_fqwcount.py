#!/usr/bin/env python3
"""Round 46 `stable` (research/round-46-stable.md, section 2.2): per-skeleton comparison of the census of
round46_stable_census.cpp with Fagan-Qiu-Wang's tables (external data, CSV only, parsed here; run with python3 -I).

For complexity V, FQW's rows n.k.i with nontrivial_bundles = V + 1 are the all-twisted acyclic fake surfaces on their
1-skeleton k.  The census writes one file CENSUSDIR/vV_sK.txt per skeleton K (same numbering: decreasing D(A), checked
separately against data/one_skeleta.csv) with a final line "END ... acyclic=N ...".  The program prints, per skeleton,
both counts and the totals, and also checks that FQW's adjacency matrix list equals CENSUSDIR/skelV.txt.

  python3 -I -B round46_stable_fqwcount.py FQWREPO V CENSUSDIR
"""
import csv
import gzip
import io
import os
import sys


def rows_of(repo, comp):
    if comp <= 4:
        yield from csv.DictReader(open(f'{repo}/data/complexity_{comp}.csv'))
    elif comp == 5:
        yield from csv.DictReader(io.TextIOWrapper(gzip.open(f'{repo}/data/complexity_5.csv.gz'), 'utf-8'))
    else:
        d = f'{repo}/data/complexity_{comp}'
        for fn in sorted(os.listdir(d)):
            yield from csv.DictReader(io.TextIOWrapper(gzip.open(os.path.join(d, fn)), 'utf-8'))


def main():
    repo, V, cdir = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    fq = {}
    for row in csv.DictReader(open(f'{repo}/data/one_skeleta.csv')):
        if int(row['complexity']) == V:
            fq[int(row['skeleton'])] = row['adjacency_matrix']
    mine = [l.strip() for l in open(f'{cdir}/skel{V}.txt')]
    same = [fq[k + 1] for k in range(len(fq))] == mine
    print('# V=%d: FQW 1-skeleta %d, census 1-skeleta %d, identical lists: %s' % (V, len(fq), len(mine), same))
    cnt = {}
    contr = {}
    for row in rows_of(repo, V):
        n, k, _ = map(int, row['surface'].split('.'))
        assert n == V
        if int(row['nontrivial_bundles']) == V + 1:
            cnt[k] = cnt.get(k, 0) + 1
            if row['contractible'] == 'Y':
                contr[k] = contr.get(k, 0) + 1
    bad = 0
    tot_f = tot_m = 0
    for k in range(1, len(mine) + 1):
        fn = f'{cdir}/v{V}_s{k}.txt'
        m = None
        for l in open(fn):
            if l.startswith('END'):
                m = int(dict(x.split('=') for x in l.split()[1:])['acyclic'])
        f = cnt.get(k, 0)
        tot_f += f
        tot_m += m
        flag = '' if f == m else '  MISMATCH'
        bad += f != m
        print('skeleton %3d  %s  FQW all-twisted acyclic %6d (contractible %6d)  census acyclic %6d%s'
              % (k, mine[k - 1], f, contr.get(k, 0), m, flag))
    print('# total: FQW %d, census %d, skeleta with a mismatch: %d' % (tot_f, tot_m, bad))


if __name__ == '__main__':
    main()
