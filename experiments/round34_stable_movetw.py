#!/usr/bin/env python3
"""Round 34 `stable`: how the moves T, N, L (King's L~) and their inverses change the number of twisted 2-cells.

Samples polyhedra from `mm search ... --dump` code files (round33_stable_mm.cpp), writes them in slot encoding,
lists all neighbours with `mm neigh`, and histograms tw(neighbour) - tw(polyhedron) per move kind.

  python3 -B round34_stable_movetw.py --mm ./mm --dir DIR --codes b3cap4.codes:40,c4cap10.codes:25 \
          [--spines spines.txt --names C4] [--seed 1]
(DIR holds the code files and receives sample.txt.)
"""
import argparse
import os
import random
import subprocess
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round34_stable_twist import decode, faces, read_slots  # noqa: E402

KINDS = ('T', 'Tinv', 'N', 'Ninv', 'L', 'Linv')


def tw_of(V, pa, pe):
    return sum(t for _, t in faces(V, pa, pe))


def write(fn, items):
    with open(fn, 'w') as f:
        for nm, (V, pa, pe) in items:
            f.write("%s %d\n" % (nm, V))
            for h in range(4 * V):
                f.write("%d %s\n" % (pa[h], " ".join(str(x) for x in pe[h])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mm', required=True)
    ap.add_argument('--dir', required=True)
    ap.add_argument('--codes', required=True, help='FILE:K,... (K random codes from each file)')
    ap.add_argument('--spines', default=None)
    ap.add_argument('--names', default='')
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    random.seed(a.seed)
    items = []
    for spec in a.codes.split(','):
        fn, k = spec.split(':')
        L = [x for x in open(os.path.join(a.dir, fn)).read().split('\n') if x.strip()]
        for j, ln in enumerate(random.sample(L, int(k))):
            items.append(('%s_%d' % (fn[:2], j), decode(ln)))
    if a.spines:
        sl = read_slots(a.spines)
        for nm in [x for x in a.names.split(',') if x]:
            items.append((nm, sl[nm]))
    sample = os.path.join(a.dir, 'sample.txt')
    write(sample, items)
    stats = defaultdict(Counter)
    for nm, (V, pa, pe) in items:
        t0 = tw_of(V, pa, pe)
        out = subprocess.run([a.mm, 'neigh', sample, nm], capture_output=True, text=True).stdout.split('\n')
        kind = None
        for ln in out:
            p = ln.split()
            if not p:
                continue
            if p[0] in KINDS:
                kind = p[0]
                continue
            V2, pa2, pe2 = decode(ln)
            stats[kind][tw_of(V2, pa2, pe2) - t0] += 1
    print("polyhedra sampled: %d" % len(items))
    for k in KINDS:
        print(k, dict(sorted(stats[k].items())))


if __name__ == '__main__':
    main()
