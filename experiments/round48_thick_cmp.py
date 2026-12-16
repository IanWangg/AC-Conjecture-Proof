#!/usr/bin/env python3
"""Round 48 (track thick): compare the orbit tables of round48_thick_g3w --enum (OUT.orbits.tsv) and of the
independent genus-generic round48_thick_g4w -DGG=3 --enum (OUT.orbits.tsv): same orbit keys and, per orbit, the same
minimal length, number of level-set members, pi-descent flag, number of embeddings, of wave-free embeddings, of
members with a waved embedding, and the same set of wave types (g3w mask bits 1=(4,1), 2=(2,3), 4=(3,2); g4w mask
bit n' = a wave of type (n', 5 - n')).
Usage: python3 -I -B round48_thick_cmp.py G3W.orbits.tsv G4W.orbits.tsv
"""
import json
import sys


def load_g3w(fn):
    d = {}
    for line in open(fn):
        if line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        m = int(f[12])
        types = tuple(sorted(t for t, b in ((4, 1), (2, 2), (3, 4)) if m & b))
        d[f[0]] = (int(f[1]), int(f[2]), int(f[4]), int(f[8]), int(f[9]), int(f[13]), types)
    return d


def load_g4w(fn):
    d = {}
    for line in open(fn):
        if line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        m = int(f[8])
        types = tuple(sorted(n for n in (2, 3, 4) if m & (1 << n)))
        d[f[0]] = (int(f[1]), int(f[2]), 1 if int(f[3]) else 0, int(f[4]), int(f[5]), int(f[9]), types)
    return d


def main():
    a, b = load_g3w(sys.argv[1]), load_g4w(sys.argv[2])
    a = {k: (v[0], v[1], 1 if v[2] else 0) + v[3:] for k, v in a.items()}
    only_a = [k for k in a if k not in b]
    only_b = [k for k in b if k not in a]
    diff = [k for k in a if k in b and a[k] != b[k]]
    wfo_a = sorted(k for k, v in a.items() if v[5] == 0)
    wfo_b = sorted(k for k, v in b.items() if v[5] == 0)
    print(json.dumps({'orbits_g3w': len(a), 'orbits_g4w': len(b), 'only_g3w': len(only_a), 'only_g4w': len(only_b),
                      'differing_rows': len(diff), 'wave_free_only_g3w': len(wfo_a), 'wave_free_only_g4w': len(wfo_b),
                      'wave_free_only_sets_equal': wfo_a == wfo_b,
                      'examples': {'only_g3w': only_a[:3], 'only_g4w': only_b[:3],
                                   'diff': [(k, a[k], b[k]) for k in diff[:3]]}}))


if __name__ == '__main__':
    main()
