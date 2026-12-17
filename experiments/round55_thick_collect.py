#!/usr/bin/env python3
"""round55_thick_collect.py -- Round 55, track thick.  Written for this round.

Collects the QUOT lines (key<TAB>QUOT PSL(2,q) (...) IMG Px ; Py ; Pz) of round54_thick_tight.py --scan2 and
round54_thick_pslsearch.py outputs into the JSON format of experiments/round48_thick_permcheck.py.  The first
certificate found for a key wins (files in the order given).  Keys must belong to the KEYS file (one per line).

Usage: python3 -I -B round55_thick_collect.py KEYS OUT.json DESCRIPTION FILE [FILE ...]
Prints: number of keys, number certified, the keys without a certificate.
"""
import json
import sys


def main():
    keys = [l.split('\t')[0].strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
    ks = set(keys)
    out, desc = sys.argv[2], sys.argv[3]
    orb = {}
    for fn in sys.argv[4:]:
        for l in open(fn):
            if '\t' not in l or l.startswith('#'):
                continue
            k, r = l.rstrip('\n').split('\t', 1)
            if k in ks and r.startswith('QUOT') and ' IMG ' in r and k not in orb:
                orb[k] = {'method': 'QUOT', 'detail': r[5:]}
    json.dump({'description': desc, 'orbits': orb}, open(out, 'w'))
    print('keys %d certified %d' % (len(keys), len(orb)))
    for k in keys:
        if k not in orb:
            print('OPEN\t' + k)


if __name__ == '__main__':
    main()
