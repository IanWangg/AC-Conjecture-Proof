#!/usr/bin/env python3
"""Round 40 `stable`: cell lengths of special polyhedra in an lt file ("tw V code"), e.g. the all-twisted census
classes (research/round-40-stable.md, Section 2.3): number of classes with a cell of length 1 (a monogon; in an
all-twisted class it is a twisted monogon), shortest cell by V, most common length vectors.

  python3 -B round40_stable_cellstats.py LTFILE
"""
import os
import sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_stable_freecheck import decode

hist = Counter(); mono = 0; n = 0; lens = Counter()
for line in open(sys.argv[1]):
    t = line.split()
    P = decode(' '.join(t[2:]))
    fs = P.faces()
    L = sorted(len(f) for f in fs)
    n += 1
    if L[0] == 1: mono += 1
    hist[(int(t[1]), L[0])] += 1
    lens[tuple(L)] += 1
print("classes", n, "with a monogon", mono)
print("by (V, shortest cell):", sorted(hist.items()))
print("most common length vectors:", lens.most_common(8))
