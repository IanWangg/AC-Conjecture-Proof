#!/usr/bin/env python3
"""Round 57 en (research/round-57-en.md §3.3): search for block-translation separations (cocycles of permutation modules
F_l^n of the GQuotients / low-index images; equivalently homomorphisms of point stabilisers to Z/l, Shapiro).
usage: round57_en_blocksearch.py W s t EPIFILE [primes] [kmax]"""
# usage: blocksearch.py W s t EPIFILE [primes] [kmax]
import sys, itertools, random
import numpy as np
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round56_en_twfox import parse
W, s, t, fn = sys.argv[1:5]
primes = [int(v) for v in (sys.argv[5] if len(sys.argv) > 5 else '2,3,5,7,11,13').split(',')]
KMAX = int(sys.argv[6]) if len(sys.argv) > 6 else 12
random.seed(57)
def inv(p): r = [0]*len(p); [r.__setitem__(v, i) for i, v in enumerate(p)]; return r
def nullspace(A, l):
    A = A.copy() % l; r, c = A.shape; piv = []; row = 0
    for col in range(c):
        pr = next((i for i in range(row, r) if A[i, col] % l), None)
        if pr is None: continue
        A[[row, pr]] = A[[pr, row]]; A[row] = (A[row] * pow(int(A[row, col]), l - 2, l)) % l
        for i in range(r):
            if i != row and A[i, col]: A[i] = (A[i] - A[i, col] * A[row]) % l
        piv.append(col); row += 1
    free = [j for j in range(c) if j not in piv]; basis = []
    for fj in free:
        v = np.zeros(c, dtype=np.int64); v[fj] = 1
        for k, pc in enumerate(piv): v[pc] = (-A[k, fj]) % l
        basis.append(v)
    return basis
found = {1: None, -1: None}
for ep in parse(fn):
    a, b = list(ep['a']), list(ep['b']); n = len(a)
    G = {'x': inv(a), 'y': inv(b)}; G['X'] = inv(G['x']); G['Y'] = inv(G['y'])
    def ev(w):
        p = list(range(n))
        for c in w: p = [p[G[c][i]] for i in range(n)]
        return p
    if ev(W) != list(range(n)): print('relator not trivial in', ep['id'], ep['name']); continue
    pt, ps = ev(t), ev(s)
    for l in primes:
        def rho(p):
            M = np.zeros((n, n), dtype=np.int64); pi_ = inv(p)
            for i in range(n): M[i, pi_[i]] = 1
            return M
        R = {c: rho(G[c]) for c in 'xyXY'}
        def foxmat(w):
            Ax = np.zeros((n, n), dtype=np.int64); Ay = np.zeros((n, n), dtype=np.int64); P = np.eye(n, dtype=np.int64)
            for c in w:
                if c == 'x': Ax = (Ax + P) % l
                elif c == 'y': Ay = (Ay + P) % l
                elif c == 'X': Ax = (Ax - P @ R['X']) % l
                elif c == 'Y': Ay = (Ay - P @ R['Y']) % l
                P = (P @ R[c]) % l
            return np.concatenate([Ax, Ay], axis=1) % l, P
        JW, PW = foxmat(W)
        B = nullspace(JW, l)
        if not B: continue
        Jt, Pt = foxmat(t); Js, Ps = foxmat(s)
        r = len(B)
        cands = itertools.product(range(l), repeat=r) if l ** r <= 3000 else (tuple(random.randrange(l) for _ in range(r)) for _ in range(3000))
        for co in cands:
            if not any(co): continue
            be = sum(c * v for c, v in zip(co, B)) % l
            ft, fs = (Jt @ be) % l, (Js @ be) % l
            for e in (1, -1):
                if found[e] is not None: continue
                if e == 1: fsp, Psp = fs, Ps
                else: Psp = Ps.T.copy(); fsp = (-(Psp @ fs)) % l      # f(s^-1) = -rho(s^-1) f(s); rho(s^-1) = rho(s)^T
                for k in range(1, KMAX + 1):
                    Ptk = np.linalg.matrix_power(Pt, k) % l; Psk = np.linalg.matrix_power(Psp, k) % l
                    ftk = sum(np.linalg.matrix_power(Pt, j) @ ft for j in range(k)) % l
                    fsk = sum(np.linalg.matrix_power(Psp, j) @ fsp for j in range(k)) % l
                    fixt = [q for q in range(n) if Ptk[q, q] == 1]; fixs = [p for p in range(n) if Psk[p, p] == 1]
                    tt = set(int(ftk[q]) for q in fixt)
                    good = [p for p in fixs if int(fsk[p]) not in tt]
                    if good:
                        found[e] = (ep['id'], ep['name'], n, l, k, be.tolist(), good[0], int(fsk[good[0]]), sorted(tt))
                        print('SEP e=%+d' % e, 'epi', ep['id'], ep['name'], 'deg', n, 'l', l, 'k', k, 'p0', good[0], 'd_s', int(fsk[good[0]]), 'd_t on fixed blocks', sorted(tt), 'beta', be.tolist(), flush=True)
                        break
            if found[1] is not None and found[-1] is not None: break
        if found[1] is not None and found[-1] is not None: break
    if found[1] is not None and found[-1] is not None: break
print('RESULT', 'e=+1:', 'found' if found[1] else 'none', ' e=-1:', 'found' if found[-1] else 'none')
