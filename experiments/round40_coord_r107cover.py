#!/usr/bin/env python3
"""Round 40 (coordinator check): every tw <= 4 class of R107's Round 39 walk dump carries a line certificate.

usage: python3 -B experiments/round40_coord_r107cover.py WALK.lt[.gz] CERT1[.gz] [CERT2 ...]
WALK lines are 'tw V code...'; certificate lines are 'CERT kind ... code=<code>' (round37_stable_certcheck.py format).
This script only compares the sets of codes; run round37_stable_certcheck.py on each certificate file (after zcat)
to check the certificates themselves.
Example (Round 40):
  python3 -B experiments/round40_coord_r107cover.py results/round40_stable_r107_walk_tw4.lt.gz \
      certificates/round40_stable_r107_round39certs.txt.gz certificates/round40_stable_r107_battery.txt.gz \
      certificates/round40_stable_r107_idx5.txt.gz
"""
import gzip
import sys


def lines(path):
    f = gzip.open(path, 'rt') if path.endswith('.gz') else open(path)
    with f:
        for l in f:
            yield l


def main():
    walk = {' '.join(l.split()[2:]) for l in lines(sys.argv[1]) if l.split()}
    certs = set()
    for p in sys.argv[2:]:
        n = 0
        for l in lines(p):
            if l.startswith('CERT') and 'code=' in l:
                certs.add(l.split('code=', 1)[1].strip()); n += 1
        print(f'{p}: {n} certificate lines')
    miss = walk - certs
    print(f'walk classes {len(walk)}, with a certificate {len(walk & certs)}, missing {len(miss)}')
    print('ALL COVERED' if not miss else 'NOT COVERED')


if __name__ == '__main__':
    main()
