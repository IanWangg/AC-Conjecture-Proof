#!/usr/bin/env python3
"""Round 38 twinf: are there skeleton-adjacent words with an infinite stabiliser?  Every word with infinite mu(Stab)
is gamma(U) with U a cyclic word in x0 = x, x1 = y x y^-1 (fixed by the Dehn twist phi_k: x -> x, y -> y x^k).
For every such U with e_x(U) = +-1 (ab(U) must be primitive) and |U| <= LMAX, and every T(2,5)/T(2,7) relator t with
|t| <= ELL and |e_y(t)| = 1 (det condition), test by Theorem T whether (t, U) lies in Aut.f_0 or Aut.f_1.
A hit is a base partner (after gamma) with an infinite stabiliser, i.e. a counterexample to (TW-inf) as stated."""
import sys, itertools, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import *
LMAX = int(sys.argv[1]); ELL = int(sys.argv[2])
TL = {7: torus_list(7, ELL), 5: torus_list(5, ELL)}
TLf = {P: [(t, phi) for t, phi in L.items() if abs(ab(t)[1]) == 1] for P, L in TL.items()}
print('# torus words with |e_y| = 1:', {P: len(v) for P, v in TLf.items()}, flush=True)
def words():
    # cyclic sequences of pairs (a_k, b_k), a_k, b_k != 0; U = prod x^a y x^b Y; length sum|a| + sum|b| + 2n
    seen = set()
    for n in range(1, LMAX // 4 + 1):
        budget = LMAX - 2 * n
        # compositions of exponent magnitudes
        def rec(k, rem, acc):
            if k == 2 * n:
                yield tuple(acc); return
            for m in range(1, rem - (2 * n - k - 1) + 1):
                for sg in (1, -1):
                    acc.append(sg * m); yield from rec(k + 1, rem - m, acc); acc.pop()
        for seq in rec(0, budget, []):
            if abs(sum(seq)) != 1: continue
            U = ''.join(('x' * a if a > 0 else 'X' * (-a)) + 'y' + ('x' * b if b > 0 else 'X' * (-b)) + 'Y'
                        for a, b in zip(seq[0::2], seq[1::2]))
            k = ccanon(U)
            if k in seen: continue
            seen.add(k); yield U
cnt = collections.Counter(); hits = []
for U in words():
    cnt['U'] += 1
    if cnt['U'] % 20000 == 0: print('# progress', cnt['U'], 'words', flush=True)
    for P in (7, 5):
        for t, phi in TLf[P]:
            s = cred(apply(phi, U))
            if fullkey(P, s) == KEY[P]:
                hits.append((U, P, t)); print('HIT', U, P, t, flush=True)
print('# words U tested:', cnt['U'], ' hits:', len(hits))
