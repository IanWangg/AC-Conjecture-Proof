#!/usr/bin/env python3
"""Round 47, track en (research/round-47-en.md, section 3): the f0 slice words outside the torus ball B0(n).

Reads the full exact f0 slice of experiments/round47_en_f0slice.cpp (dump file: canonical cyclic words up to rotation and
inversion, one per line, C = L = 2n + 22), computes the undirected frozen ball B0(n) = B(R_n; W_E; L) with the Round 44 ball
program (experiments/round44_en_bball.cpp, "--words", same canonical form as Round 46's f0 slice script), checks B0(n) inside
the slice and writes the slice words outside B0(n) to OUT (the input format of experiments/round46_en_slclose.sh, which seeds
the closure Cl^K(n, 0) with Cl+(n, 0)'s seeds plus these words in frame I).
usage: python3 -B round47_en_missing.py n SLICEDUMP OUT BBALL
"""
import subprocess
import sys
from collections import Counter


def main():
    n, dump, out, bball = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    L = 2 * n + 22
    WE = 'xyXYYYXYYYXyxyyy'
    Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    S = set(open(dump).read().split())
    B = set(subprocess.run([bball, '--words'], input='%s %s %d\n' % (Rn, WE, L), capture_output=True,
                           text=True).stdout.split()[4:])
    M = S - B
    print('n=%d L=%d: slice %d words, ball B0 %d words, ball inside slice %s, slice minus ball %d, by length %s'
          % (n, L, len(S), len(B), B <= S, len(M), sorted(Counter(len(w) for w in M).items())))
    open(out, 'w').write('\n'.join(sorted(M)) + '\n')


if __name__ == '__main__':
    main()
