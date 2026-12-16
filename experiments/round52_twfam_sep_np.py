#!/usr/bin/env python3
"""Round 52 twfam: numpy-vectorised search for SL(2,p)-representations of G_W = <x, y | W> that separate given pairs (u, v)
(u conjugate to neither v nor v^-1 in G_W), same construction as experiments/round51_twfam_sl2.py (one pair (A, B) per trace
triple (tr A, tr B, tr AB), A = [[0,-1],[1,s]]).  Kind S: W(A,B) = I and tr u != tr v; kind P: W(A,B) = -I and tr u != +-tr v.
Hits are printed in the experiments/round36_coord_sepcheck.py MAT format  MAT CLS W u v K p a11,a12,a21,a22 b11,b12,b21,b22
usage: python3 sep_np.py WORDFILE CLS PMIN PMAX MAXHITS_PER_PAIR u1:v1 [u2:v2 ...]"""
import sys
import numpy as np


def primes(a, b):
    return [p for p in range(max(a, 3), b + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def pairs(p):
    sq = {}
    for z in range(p):
        sq.setdefault(z * z % p, z)
    inv2 = pow(2, p - 2, p)
    As, Bs = [], []
    for s in range(p):
        A = (0, p - 1, 1, s)
        for tb in range(p):
            for z in range(p):
                for u in range(p):
                    c1 = (z - s * u) % p
                    c0 = (1 - (tb - u) * u) % p
                    disc = (c1 * c1 - 4 * c0) % p
                    if disc in sq:
                        r = ((-c1 + sq[disc]) * inv2) % p
                        q = (r + c1) % p
                        As.append(A); Bs.append(((tb - u) % p, q, r, u))
                        break
    return np.array(As, dtype=np.int64), np.array(Bs, dtype=np.int64)


def evalw(word, A, B, p):
    Ai = np.stack([A[:, 3], (-A[:, 1]) % p, (-A[:, 2]) % p, A[:, 0]], axis=1)
    Bi = np.stack([B[:, 3], (-B[:, 1]) % p, (-B[:, 2]) % p, B[:, 0]], axis=1)
    d = {'x': A, 'X': Ai, 'y': B, 'Y': Bi}
    n = A.shape[0]
    r0, r1, r2, r3 = (np.ones(n, np.int64), np.zeros(n, np.int64), np.zeros(n, np.int64), np.ones(n, np.int64))
    for c in word:
        M = d[c]
        m0, m1, m2, m3 = M[:, 0], M[:, 1], M[:, 2], M[:, 3]
        r0, r1, r2, r3 = ((r0 * m0 + r1 * m2) % p, (r0 * m1 + r1 * m3) % p, (r2 * m0 + r3 * m2) % p, (r2 * m1 + r3 * m3) % p)
    return r0, r1, r2, r3


def main():
    path, cls, pmin, pmax, maxh = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    prs = [tuple(a.split(':')) for a in sys.argv[6:]]
    W = None
    for ln in open(path):
        if ln.strip() and not ln.startswith('#'):
            W = ln.split()[-1]
            break
    hits = {pr: 0 for pr in prs}
    for p in primes(pmin, pmax):
        A, B = pairs(p)
        r = evalw(W, A, B, p)
        isI = (r[0] == 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == 1)
        ismI = (r[0] == p - 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == p - 1)
        idx = np.nonzero(isI | ismI)[0]
        if len(idx) == 0:
            print(f'# p = {p}: {len(A)} pairs, 0 representations', flush=True)
            continue
        Ar, Br = A[idx], B[idx]
        trs = {}
        for wd in set(x for pr in prs for x in pr):
            q = evalw(wd, Ar, Br, p)
            trs[wd] = (q[0] + q[3]) % p
        nsep = {pr: 0 for pr in prs}
        for k, i in enumerate(idx):
            kindS = bool(isI[i])
            for (u, v) in prs:
                tu, tv = int(trs[u][k]), int(trs[v][k])
                if kindS and tu != tv:
                    kind = 'S'
                elif tu != tv and tu != (-tv) % p:
                    kind = 'P'
                else:
                    continue
                nsep[(u, v)] += 1
                if hits[(u, v)] < maxh:
                    hits[(u, v)] += 1
                    print(f'MAT {cls} {W} {u} {v} {kind} {p} {",".join(map(str, A[i]))} {",".join(map(str, B[i]))}'
                          f'  # tr u = {tu}, tr v = {tv}', flush=True)
        print(f'# p = {p}: {len(A)} pairs, {len(idx)} representations (W = +-I); separating: ' +
              ', '.join(f'{u}/{v} {nsep[(u, v)]}' for (u, v) in prs), flush=True)
        if all(hits[pr] >= maxh for pr in prs):
            break


main()
