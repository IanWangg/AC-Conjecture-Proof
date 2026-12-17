#!/usr/bin/env python3
"""Round 57 twfam: brute-force second check of the irreducible SL(2, F_p)-census (experiments/round57_twfam_census.c).
Runs over ALL pairs (A, B) in SL(2, p)^2 (no trace-triple representatives), keeps those with w(A, B) = +-I and
tr[A, B] != 2 (absolutely irreducible), and prints their number and their distinct trace triples (tr A, tr B, tr AB).
The member is BASEFILE's word followed by the insertion of line 'INS ID n' of INSFILE.
usage: python3 experiments/round57_twfam_brute.py BASEFILE INSFILE ID p"""
import sys, numpy as np, itertools
w = open(sys.argv[1]).read().split()[-1]
ins = sys.argv[2]
for ln in open(ins):
    t = ln.split()
    if t and t[0] == 'INS' and t[1] == sys.argv[3]:
        w = w + (t[2] if len(t) > 2 else '')
p = int(sys.argv[4])
S = np.array([m for m in itertools.product(range(p), repeat=4) if (m[0]*m[3]-m[1]*m[2]) % p == 1], dtype=np.int64)
n = len(S)
print('|w| =', len(w), 'p =', p, '|SL(2,p)| =', n)
def inv(M):
    return np.stack([M[:, 3], (-M[:, 1]) % p, (-M[:, 2]) % p, M[:, 0]], axis=1)
def mul(P, Q):
    return np.stack([(P[:, 0]*Q[:, 0] + P[:, 1]*Q[:, 2]) % p, (P[:, 0]*Q[:, 1] + P[:, 1]*Q[:, 3]) % p,
                     (P[:, 2]*Q[:, 0] + P[:, 3]*Q[:, 2]) % p, (P[:, 2]*Q[:, 1] + P[:, 3]*Q[:, 3]) % p], axis=1)
tot_irr = 0; triples = set()
Sinv = inv(S)
for i in range(n):
    A = np.repeat(S[i:i+1], n, axis=0); Ai = inv(A)
    B = S; Bi = Sinv
    M = {'x': A, 'X': Ai, 'y': B, 'Y': Bi}
    W = np.tile(np.array([1, 0, 0, 1], dtype=np.int64), (n, 1))
    for c in w:
        W = mul(W, M[c])
    ok = (W[:, 1] == 0) & (W[:, 2] == 0) & (W[:, 0] == W[:, 3]) & ((W[:, 0] == 1) | (W[:, 0] == p - 1))
    if ok.any():
        Bo = B[ok]; Ao = A[ok]
        C = mul(mul(Ao, Bo), mul(inv(Ao), inv(Bo)))
        irr = (C[:, 0] + C[:, 3]) % p != 2
        tot_irr += int(irr.sum())
        AB = mul(Ao, Bo)
        for k in np.nonzero(irr)[0]:
            triples.add(((Ao[k, 0] + Ao[k, 3]) % p, (Bo[k, 0] + Bo[k, 3]) % p, (AB[k, 0] + AB[k, 3]) % p))
print('irreducible solutions (A, B):', tot_irr, ' distinct trace triples:', sorted(triples))
