#!/usr/bin/env python3
"""Round 47 `stable` (research/round-47-stable.md, section 3): join the tw = V tables of round47_stable_twv.py with
Round 39's greedy residual (resid39: residual 0 certifies Gamma(P) = (Z/2)^{*V}) and with A5 counts (a5_40: a count
different from the free value 16^V certifies that Gamma(P) is not free).

  python3 -B round47_stable_twvjoin.py PREFIX [--a5 FILE --a5idx FILE] [--open OUT.lt]
PREFIX.tab / PREFIX.lt / PREFIX.res are read line by line (same order).  --a5 FILE holds a5_40 output for the rows whose
1-based indices are listed in --a5idx FILE.  --open writes the LT lines of the rows with no structure and residual
> 0 (and their indices to OUT.lt.idx), the candidates for the A5 test.
"""
import sys


def main():
    pre = sys.argv[1]
    tab = [l.split() for l in open(pre + '.tab')]
    lts = [l.rstrip('\n') for l in open(pre + '.lt')]
    res = [int(l.split()[2]) for l in open(pre + '.res')]
    assert len(tab) == len(lts) == len(res)
    V = int(tab[0][1][2:])
    a5 = {}
    if '--a5' in sys.argv:
        idx = [int(x) for x in open(sys.argv[sys.argv.index('--a5idx') + 1]).read().split()]
        cnts = [l for l in open(sys.argv[sys.argv.index('--a5') + 1]) if 'count=' in l]
        assert len(idx) == len(cnts), (len(idx), len(cnts))
        for i, l in zip(idx, cnts):
            d = dict(kv.split('=') for kv in l.split()[2:])
            a5[i] = (int(d['count']), int(d['free_count']))
    free_val = 16 ** V
    tally = {}
    openrows = []
    for i, (t, r) in enumerate(zip(tab, res), 1):
        f = dict(kv.split('=', 1) for kv in t[2:])
        struct = 'S' if f['lp'] == 'FEAS' else '-'
        kind = ('tree2' if f['tree2'] == 'Y' else 'cov2' if f['cov2'] == 'Y' else 'frac' if struct == 'S' else 'none')
        if r == 0:
            fr = 'FREE'
        elif i in a5:
            c, fc = a5[i]
            assert fc == free_val
            fr = 'NONFREE_A5' if c != fc else 'A5_FREEVALUE'
        else:
            fr = 'resid>0'
        if struct == 'S' and fr == 'FREE':
            print('CONTRADICTION with Corollary A-prime:', t[0])
        if struct == '-' and r > 0:
            openrows.append(i)
        tally[(kind, fr)] = tally.get((kind, fr), 0) + 1
    print(f'# V={V}: {len(tab)} rows; (structure kind, freeness) tallies:')
    for k in sorted(tally):
        print(f'#   {k[0]:6s} {k[1]:13s} {tally[k]}')
    if '--open' in sys.argv:
        out = sys.argv[sys.argv.index('--open') + 1]
        with open(out, 'w') as fh:
            for i in openrows:
                fh.write(lts[i - 1] + '\n')
        with open(out + '.idx', 'w') as fh:
            fh.write(' '.join(map(str, openrows)) + '\n')
        print(f'# {len(openrows)} rows without a structure and residual > 0 written to {out}')


if __name__ == '__main__':
    main()
