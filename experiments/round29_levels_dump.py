#!/usr/bin/env python3
"""Round 29 (levels): text dump of an exhausted qbfs component, and the v-list for the generalized flip search.

Usage: python3 -B experiments/round29_levels_dump.py QUEUE.bin CAP OUT_PAIRS [OUT_VLIST LV]
  OUT_PAIRS : one line "A B" per stored orbit (as decoded by round27_cokernel_coord_census.read_queue)
  OUT_VLIST : every coordinate of length <= LV, under the 8 signed letter permutations, one cyclic
              class (least rotation of w or w^-1) per line -- the possible second coordinates v of a
              pair (b, v) that can be found in the component by experiments/round29_levels_gflip.cpp.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue, SYMS  # noqa: E402

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def cclass(w):
    wi = inv(w)
    return min([w[i:] + w[:i] for i in range(len(w))] + [wi[i:] + wi[:i] for i in range(len(wi))])


def main():
    q, cap, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    vl = None
    if len(sys.argv) > 5:
        vl, LV = sys.argv[4], int(sys.argv[5])
    vs = set()
    n = 0
    with open(outp, 'w') as f:
        for A, B in read_queue(q, cap):
            f.write('%s %s\n' % (A, B))
            n += 1
            if vl:
                for w in (A, B):
                    if len(w) <= LV:
                        for m in SYMS:
                            vs.add(cclass(''.join(m[c] for c in w)))
    print('pairs', n)
    if vl:
        with open(vl, 'w') as f:
            for w in sorted(vs, key=lambda t: (len(t), t)):
                f.write(w + '\n')
        print('v-list', len(vs), 'words of length <=', LV)


if __name__ == '__main__':
    main()
