#!/usr/bin/env python3
"""Round 46 `stable` (research/round-46-stable.md, section 2): summary of a census run of round46_stable_census.cpp.

Reads CENSUSDIR/skelV.txt and CENSUSDIR/vV_sK.txt for every skeleton K; checks that every file is complete (END line)
and that the per-file class lines agree with the END counters; prints the totals (classes with chi = 1, acyclic,
without a pi-corner system), the (monogons, bigons) profile of the acyclic classes, and writes the acyclic classes
(one canonical code per line, with skeleton number and profile) to OUT if given.

  python3 -B round46_stable_censussum.py CENSUSDIR V [OUT]
"""
import sys


def main():
    cdir, V = sys.argv[1], int(sys.argv[2])
    outfn = sys.argv[3] if len(sys.argv) > 3 else None
    skel = [l.strip() for l in open(f'{cdir}/skel{V}.txt') if l.strip()]
    tot = dict(classes=0, acyclic=0, nopc=0, acyclic_nopc=0, nodes=0, leaves=0)
    prof = {}
    profall = {}
    maxshort = (0, None)
    incomplete = []
    out = open(outfn, 'w') if outfn else None
    for k in range(1, len(skel) + 1):
        fn = f'{cdir}/v{V}_s{k}.txt'
        try:
            lines = open(fn).read().split('\n')
        except FileNotFoundError:
            incomplete.append(k)
            continue
        end = [l for l in lines if l.startswith('END')]
        if not end:
            incomplete.append(k)
            continue
        e = dict(x.split('=') for x in end[0].split()[1:])
        ncl = nac = nnp = nanp = 0
        for l in lines:
            if not l.startswith('C '):
                continue
            f = l.split()
            acyc, pc, mono, bi = int(f[1]), int(f[2]), int(f[3]), int(f[4])
            ncl += 1
            nac += acyc
            nnp += 1 - pc
            nanp += acyc * (1 - pc)
            profall[(mono, bi)] = profall.get((mono, bi), 0) + 1
            if acyc:
                prof[(mono, bi)] = prof.get((mono, bi), 0) + 1
                if mono + bi > maxshort[0]:
                    maxshort = (mono + bi, (k, mono, bi, f[5]))
                if out:
                    out.write('%d %d %d %s %s\n' % (k, mono, bi, f[5], f[6]))
        assert (ncl, nac, nnp, nanp) == (int(e['classes']), int(e['acyclic']), int(e['nopc']), int(e['acyclic_nopc'])), k
        for key in tot:
            tot[key] += int(e[key])
    print('# V=%d: %d skeleta, %d complete, incomplete: %s' % (V, len(skel), len(skel) - len(incomplete),
                                                             incomplete[:20]))
    print('# all-twisted classes with chi = 1: %d; acyclic: %d; without a pi-corner system: %d (acyclic: %d)'
          % (tot['classes'], tot['acyclic'], tot['nopc'], tot['acyclic_nopc']))
    print('# search nodes %d, leaves %d' % (tot['nodes'], tot['leaves']))
    print('# (monogons, bigons) profile of the acyclic classes:')
    for key in sorted(prof):
        print('  %d/%d: %d' % (key[0], key[1], prof[key]))
    print('# (monogons, bigons) profile of all chi = 1 classes:')
    for key in sorted(profall):
        print('  %d/%d: %d' % (key[0], key[1], profall[key]))
    print('# most short cells among acyclic classes: %s' % (maxshort,))


if __name__ == '__main__':
    main()
