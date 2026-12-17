#!/usr/bin/env python3
"""Round 57 twfam: how often an insertion member has an epimorphism onto SL(2, 3) = 2T (the 'order-24 family').
For every generating pair (A, B) of SL(2, 3) (384 pairs) the base word is evaluated once; a member w' = w n has the
epimorphism (A, B) when w(A, B) n(A, B) = +-I (w'(A, B) is conjugate to it).  Prints the number of members with at least
one such pair and the histogram of the number of pairs.
usage: python3 experiments/round57_twfam_sl23freq.py BASEFILE INSFILE"""
import sys, itertools, numpy as np
basef, insf = sys.argv[1], sys.argv[2]
w = [l.split()[-1] for l in open(basef) if l.strip() and not l.startswith('#')][0]
p = 3
G = [m for m in itertools.product(range(p), repeat=4) if (m[0]*m[3]-m[1]*m[2]) % p == 1]
def mul1(a, b): return ((a[0]*b[0]+a[1]*b[2])%p, (a[0]*b[1]+a[1]*b[3])%p, (a[2]*b[0]+a[3]*b[2])%p, (a[2]*b[1]+a[3]*b[3])%p)
def order(A, B):
    S_ = {(1,0,0,1)}; fr = [(1,0,0,1)]
    while fr:
        nf = []
        for g in fr:
            for h in (A, B):
                k = mul1(g, h)
                if k not in S_: S_.add(k); nf.append(k)
        fr = nf
    return len(S_)
P = [(A, B) for A in G for B in G if order(A, B) == 24]
A = np.array([q[0] for q in P]); B = np.array([q[1] for q in P])
def inv(M): return np.stack([M[:, 3], (-M[:, 1]) % p, (-M[:, 2]) % p, M[:, 0]], axis=1)
def mul(X, Y):
    return np.stack([(X[:, 0]*Y[:, 0] + X[:, 1]*Y[:, 2]) % p, (X[:, 0]*Y[:, 1] + X[:, 1]*Y[:, 3]) % p,
                     (X[:, 2]*Y[:, 0] + X[:, 3]*Y[:, 2]) % p, (X[:, 2]*Y[:, 1] + X[:, 3]*Y[:, 3]) % p], axis=1)
M = {'x': A, 'X': inv(A), 'y': B, 'Y': inv(B)}
def ev(word, start):
    W = start
    for c in word: W = mul(W, M[c])
    return W
Wb = ev(w, np.tile(np.array([1, 0, 0, 1]), (len(P), 1)))
def pm(W): return (W[:, 1] == 0) & (W[:, 2] == 0) & (W[:, 0] == W[:, 3])
nb = int(pm(Wb).sum())
cnt = 0; n = 0; hist = {}
for l in open(insf):
    t = l.split()
    if not t or t[0] != 'INS': continue
    n += 1
    k = int(pm(ev(t[2] if len(t) > 2 else '', Wb)).sum())
    hist[k] = hist.get(k, 0) + 1
    cnt += k > 0
print(f'{basef.split("/")[-1]}: generating pairs of SL(2,3): {len(P)}; base: {nb} with w = +-I; members: {n}, with an epimorphism onto SL(2,3): {cnt} ({100*cnt/n:.1f} %); histogram (number of pairs: members) {dict(sorted(hist.items()))}')
