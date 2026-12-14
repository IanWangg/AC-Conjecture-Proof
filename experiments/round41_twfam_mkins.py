#!/usr/bin/env python3
"""Round 41 twfam: insertable elements of [N1, N2] (contained in N1 cap N2) for the shortener: the cyclically reduced
commutators [T^{e1}, g t^{e2} g^-1] for all reduced g with |g| <= LG.
usage: python3 experiments/round41_twfam_mkins.py T t LG > ins.txt"""
import sys, itertools
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv
T, t, LG = sys.argv[1], sys.argv[2], int(sys.argv[3])
gs = ['']
fr = ['']
for L in range(LG):
    nf = []
    for g in fr:
        for c in 'xXyY':
            h = red(g + c)
            if len(h) == len(g) + 1: nf.append(h)
    fr = nf; gs += nf
out = set()
for g in gs:
    for e1 in (1, -1):
        for e2 in (1, -1):
            A = T if e1 == 1 else inv(T)
            B = red(g + (t if e2 == 1 else inv(t)) + inv(g))
            c = cred(A + B + inv(A) + inv(B))
            if c: out.add(c)
for c in sorted(out): print(c)
