#!/usr/bin/env python3
"""round56_thick_relprod.py -- Round 56, track thick.  Written for this round (research/round-56-thick.md section 2).

Relator products for tight orbits (no primitive relator; Round 55 section 3.2 did this by hand for three census
orbits).  Replacing r_i by a cyclically reduced product r_i * g r_j^{+-1} g^-1 (j != i) keeps the normal closure of
the relators, so the presented group is the same, and any homomorphism found for the new presentation is one for the
original key (the certificate checker re-evaluates the ORIGINAL relators).  If the new relator is primitive
(Whitehead's algorithm: its minimal length under Aut(F_3) is 1, own implementation), the new presentation has a
two-generator form and round54_thick_tight.py --scan2 applies.

For each key: all products of a rotation of r_i with a rotation of r_j^{+-1} (i != j) whose cyclic reduction is
shorter than |r_i| + |r_j| - 2*CUT (default CUT = 1: at least one cancellation) and whose new relator is primitive.
Output lines: MODKEY<TAB>ORIGKEY<TAB>i<TAB>|new relator|  (at most MAXPER per key, shortest new relator first).
Usage: python3 -I -B round56_thick_relprod.py [--maxper N] [--cut C] < keys > modkeys.tsv
"""
import importlib.util
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dv', os.path.join(here, 'round56_thick_dmverify.py'))
dv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dv)
AUT = dv.whitehead_autos(['x', 'y', 'z'])


def primitive(w):
    w = dv.cyc_reduce(w)
    while len(w) > 1:
        best = None
        for m in AUT:
            u = dv.apply_auto(m, w)
            if len(u) < len(w) and (best is None or len(u) < len(best)):
                best = u
        if best is None:
            return False
        w = best
    return len(w) == 1


def rotations(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def main():
    maxper = 6
    cut = 1
    if '--maxper' in sys.argv:
        maxper = int(sys.argv[sys.argv.index('--maxper') + 1])
    if '--cut' in sys.argv:
        cut = int(sys.argv[sys.argv.index('--cut') + 1])
    for line in sys.stdin:
        key = line.split('\t')[0].strip()
        if not key:
            continue
        R = key.split(',')
        found = {}
        for i in range(3):
            for j in range(3):
                if i == j:
                    continue
                for s in (R[j], dv.inv_word(R[j])):
                    for rj in rotations(s):
                        for ri in rotations(R[i])[:1]:
                            w = dv.cyc_reduce(ri + rj)
                            if len(w) == 0 or len(w) > len(R[i]) + len(R[j]) - 2 * cut:
                                continue
                            if w in found.get(i, {}):
                                continue
                            found.setdefault(i, {})[w] = None
        cands = []
        for i, ws in found.items():
            for w in ws:
                cands.append((len(w), i, w))
        cands.sort()
        n = 0
        seen = set()
        for L, i, w in cands:
            canon = min(rotations(w) + rotations(dv.inv_word(w)))
            if (i, canon) in seen:
                continue
            seen.add((i, canon))
            if primitive(w):
                S = list(R)
                S[i] = w
                print('%s\t%s\t%d\t%d' % (','.join(S), key, i + 1, L))
                n += 1
                if n >= maxper:
                    break
        if n == 0:
            print('#NONE\t%s' % key)


if __name__ == '__main__':
    main()
