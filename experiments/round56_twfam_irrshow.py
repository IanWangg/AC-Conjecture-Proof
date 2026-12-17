#!/usr/bin/env python3
"""Round 56 twfam: list the irreducible SL(2,p) points of G_w = <x, y | w> (one (A, B) per trace triple, as in
round55_twfam_sepfast.py; W(A, B) = I or -I and tr[A, B] != 2), with tr x, tr y, tr xy, tr[x, y], tr T, tr t, tr t2 and the
order of the image group <A, B> (breadth-first search in SL(2, p)).  tr x = tr y = 0 means binary dihedral image (Lemma M').
usage: python3 experiments/round56_twfam_irrshow.py WORDFILE T2 p1,p2,...   (word = last token of the first non-comment line)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from round55_twfam_sepfast import pairs, evalw_blocks, evalw_slow
W = None
for ln in open(sys.argv[1]):
    if ln.strip() and not ln.startswith('#'): W = ln.split()[-1]; break
t2 = sys.argv[2]
for p in [int(x) for x in sys.argv[3].split(',')]:
    A, B = pairs(p)
    M = evalw_blocks(W, A, B, p, k=6 if len(A) < 20000 else 5).T
    isI = (M[0] == 1) & (M[1] == 0) & (M[2] == 0) & (M[3] == 1)
    ismI = (M[0] == p - 1) & (M[1] == 0) & (M[2] == 0) & (M[3] == p - 1)
    idx = np.nonzero(isI | ismI)[0]
    def tr(wd):
        q = evalw_slow(wd, A[idx], B[idx], p).T
        return (q[0] + q[3]) % p
    trs = {wd: tr(wd) for wd in ['x', 'y', 'xy', 'xyXY', 'xxxxxyy', 'XYYYXyy', t2]}
    for k, i in enumerate(idx):
        if trs['xyXY'][k] == 2: continue
        # order of the image group (BFS in SL(2,p))
        a = tuple(int(v) for v in A[i]); b = tuple(int(v) for v in B[i])
        def mm(X, Y): return ((X[0]*Y[0]+X[1]*Y[2]) % p, (X[0]*Y[1]+X[1]*Y[3]) % p, (X[2]*Y[0]+X[3]*Y[2]) % p, (X[2]*Y[1]+X[3]*Y[3]) % p)
        seen = {(1, 0, 0, 1)}; fr = [(1, 0, 0, 1)]
        while fr:
            nf = []
            for X in fr:
                for g in (a, b):
                    Y = mm(X, g)
                    if Y not in seen: seen.add(Y); nf.append(Y)
            fr = nf
        print(f'p={p} {"I" if isI[i] else "-I"} trx={trs["x"][k]} try={trs["y"][k]} trxy={trs["xy"][k]} kappa={trs["xyXY"][k]} '
              f'trT={trs["xxxxxyy"][k]} trt={trs["XYYYXyy"][k]} trt2={trs[t2][k]} |image|={len(seen)}')
