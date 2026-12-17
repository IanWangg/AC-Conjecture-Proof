#!/usr/bin/env python3
"""Round 55 `stable` (research/round-55-stable.md, section 1): tabulate the output of local55
(experiments/round55_stable_local.cpp) for lists of classes of one twisted count t (normally t = 2), and check it
against the Lean lemmas of lean/ACResearch/Round55/StableDrop.lean (Round 36 Proposition 2.1 bookkeeping):

  * T, Tinv keep tw = t;
  * every N and every Ninv result has tw of the other parity (twN_mod_two; Ninv_from_two for t = 2);
  * every L result has tw t or t + 2 (twL_cases), every Linv result tw t - 2 or t (Linv_from_two for t = 2);
  * N reaches tw 1 exactly at the drop vertices (twN_eq_one_iff): #(N moves with result tw 1) = 3 * ndrop
    (the engine has three N moves at each vertex, and by Proposition 2.1 the flipped cells depend on v only).

Usage: python3 -I -B round55_stable_localtab.py LABEL=FILE [LABEL=FILE ...]
"""
import re
import sys
from collections import Counter


def parse(line):
    head, twl, nd, moves, mins = [x.strip() for x in line.split('|')]
    tw, V = map(int, head.split())
    m = re.match(r'twlen=\[([0-9,]*)\] tb=(\d+)', twl)
    lens = [int(x) for x in m.group(1).split(',') if x]
    tb = int(m.group(2))
    ndrop = int(nd.split('=')[1])
    kinds = {}
    for km in re.finditer(r'(\w+):(\d+)\[([^\]]*)\]', moves):
        hist = {}
        for e in km.group(3).split(','):
            if e:
                a, b = e.split('->')
                hist[int(a)] = int(b)
        kinds[km.group(1)] = (int(km.group(2)), hist)
    mn = dict(re.findall(r'(min\d)=(-?\d+)', mins))
    return tw, V, lens, tb, ndrop, kinds, {k: int(v) for k, v in mn.items()}


def main():
    for arg in sys.argv[1:]:
        label, path = arg.split('=', 1)
        n = 0
        tbc, minc, min2c, Vc = Counter(), Counter(), Counter(), Counter()
        withdrop, dropkind = 0, Counter()
        bad = Counter()
        for line in open(path):
            if not line.strip():
                continue
            tw, V, lens, tb, ndrop, kinds, mn = parse(line)
            n += 1
            Vc[V] += 1
            tbc[tb] += 1
            minc[mn.get('min1')] += 1
            if 'min2' in mn:
                min2c[mn['min2']] += 1
            if n == 1:
                t0 = tw
            if tw != t0:
                bad['mixed tw'] += 1
            if len(lens) != tw:
                bad['twlen count'] += 1
            if ndrop > 0:
                withdrop += 1
            low = False
            for k, (cnt, hist) in kinds.items():
                if sum(hist.values()) != cnt:
                    bad['hist sum ' + k] += 1
                for t in hist:
                    if k in ('T', 'Tinv') and t != tw:
                        bad['T changes tw'] += 1
                    if k in ('N', 'Ninv') and t % 2 == tw % 2:
                        bad[k + ' keeps parity'] += 1
                    if k == 'L' and t not in (tw, tw + 2):
                        bad['L result not in {t,t+2}'] += 1
                    if k == 'Linv' and t not in (tw - 2, tw):
                        bad['Linv result not in {t-2,t}'] += 1
                if any(t <= 1 for t in hist):
                    dropkind[k] += 1
                    low = True
            if kinds.get('N', (0, {}))[1].get(1, 0) != 3 * ndrop:
                bad['N->1 != 3*ndrop'] += 1
            if low != (mn.get('min1', 9) <= 1):
                bad['min1 inconsistent'] += 1
        print(f'{label}: {n} tw-{t0} classes, V {min(Vc)}..{max(Vc)}')
        print(f'  twisted bigons per class: {dict(sorted(tbc.items()))}')
        print(f'  classes with a drop vertex (N to tw 1): {withdrop}')
        print(f'  min1 (least tw after one move, all six kinds, no cap): {dict(sorted(minc.items()))}')
        if min2c:
            print(f'  min2 (least tw within two moves): {dict(sorted(min2c.items()))}')
        print(f'  classes with a one-move drop to tw <= 1, by kind: {dict(sorted(dropkind.items()))}')
        print(f'  checks against the Lean lemmas (Prop. 2.1 bookkeeping): '
              f'{"all passed" if not bad else dict(bad)}')


if __name__ == '__main__':
    main()
