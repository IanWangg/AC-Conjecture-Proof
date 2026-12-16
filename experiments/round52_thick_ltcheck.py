#!/usr/bin/env python3
"""round52_thick_ltcheck.py -- Round 52, track thick.  Written for this round.

Diagram-level check of Lemma T (research/round-52-thick.md section 3): reads a per-diagram list written by
`round52_thick_dm --dtest --list LIST` (lines "-<TAB>reading<TAB>witness<TAB>VERDICT<TAB>..."), decides for every
diagram whether its reading has a forced loop (some generator g with both exponents in a relator r_j and at most one
occurrence outside r_j), and counts the verdicts.  Lemma T predicts verdict WAVE for every forced-loop reading.
Usage: python3 -I -B round52_thick_ltcheck.py LIST
"""
import sys
from collections import Counter


def forced(rels):
    for g in 'xyz':
        G = g.upper()
        for j, r in enumerate(rels):
            if g in r and G in r:
                out = sum(q.count(g) + q.count(G) for i, q in enumerate(rels) if i != j)
                if out <= 1:
                    return True
    return False


def main():
    c = Counter()
    bad = []
    for line in open(sys.argv[1]):
        f = line.rstrip('\n').split('\t')
        if len(f) < 4:
            continue
        fl = forced(f[1].split(','))
        c[(fl, f[3])] += 1
        if fl and f[3] != 'WAVE':
            bad.append(line.strip()[:200])
    for k, v in sorted(c.items()):
        print('forced_loop=%s verdict=%s: %d' % (k[0], k[1], v))
    print('violations (forced loop but no wave): %d' % len(bad))
    for b in bad[:5]:
        print(b)


if __name__ == '__main__':
    main()
