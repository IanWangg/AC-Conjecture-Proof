#!/usr/bin/env python3
"""Round 47, track en (research/round-47-en.md, section 1.5): check the output of experiments/round47_en_f0slice.cpp, run for
n = 9..130 at C = L = 2n + 22, against the affine formulas
  slice(n) = 19,274 + 1,004 (n - 9); by number of splits k = 0, 1, 2, 3: 222, 4,700 + 88 (n - 9), 11,792 + 676 (n - 9),
  2,560 + 240 (n - 9); no word with k >= 4;
  residue sequences kept by the c''-pruned split enumeration: level 0..4: 1, 176 + 22 (n - 9), 3,627 + 346 (n - 9),
  3,006 + 368 (n - 9), 80 + 10 (n - 9); level 5: none ("levels processed 5"); level-4 min c'' = C;
  min c'' at levels 1, 2, 3: 2n + 14, 2n + 17, 2n + 20; the letter swap iota maps the slice onto itself.
usage: python3 -B round47_en_affine.py BATCHOUT     (BATCHOUT: "== n=<n>" blocks of f0slice output)
"""
import re
import sys


def main():
    txt = open(sys.argv[1]).read()
    blocks = re.split(r'^== n=(\d+)\n', txt, flags=re.M)[1:]
    bad, ns = [], []
    for i in range(0, len(blocks), 2):
        n, b = int(blocks[i]), blocks[i + 1]
        m = n - 9; C = 2 * n + 22
        ns.append(n)
        exp_seq = [1, 176 + 22 * m, 3627 + 346 * m, 3006 + 368 * m, 80 + 10 * m]
        exp_new = [222, 4700 + 88 * m, 11792 + 676 * m, 2560 + 240 * m, 0]
        exp_minc = [16, 2 * n + 14, 2 * n + 17, 2 * n + 20, C]
        lev = re.findall(r'^level (\d+): residue sequences (\d+), min c\'\' (-?\d+), new words (\d+)', b, flags=re.M)
        got_seq = [int(x[1]) for x in lev]; got_minc = [int(x[2]) for x in lev]; got_new = [int(x[3]) for x in lev]
        tot = re.search(r'^slice n=\d+ C=(\d+): (\d+) words .*levels processed (\d+)', b, flags=re.M)
        io = re.search(r'^iota-image inside the slice: (\d+) of (\d+)', b, flags=re.M)
        ok = (got_seq == exp_seq and got_new == exp_new and got_minc == exp_minc and tot is not None
              and int(tot.group(1)) == C and int(tot.group(2)) == 19274 + 1004 * m and int(tot.group(3)) == 5
              and io is not None and io.group(1) == io.group(2) == tot.group(2))
        if not ok: bad.append(n)
    print('n checked: %d (%d..%d), all formulas hold: %s, failures: %s' % (len(ns), min(ns), max(ns), not bad, bad))


if __name__ == '__main__':
    main()
