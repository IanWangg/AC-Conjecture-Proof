#!/usr/bin/env python3
"""Round 31, track bridge2: torus-family specifications "P,Q,c0,a,b,c,d" (input of round30_bridgelemma_famenum.cpp)
for the two relators of a source pair U (frame I).  For a torus relator r, an automorphism phi with phi(r) a rotation
of (x^P y^Q)^{+-1} is found by Whitehead reduction of r and a search of its minimal level set (with the signed
permutations); then c0 = cyc(phi(s)) and the family frame is mu(phi)^-1 (frame(phi(U)) = frame(U) mu(phi)^-1).
Usage: round31_bridge2_famspec.py r s"""
import sys
from round31_bridge2_check import WS, MAT, apply, canon, mm, minv, cred

def wl_deltas(w):
    best = None
    for g in range(4):
        w2 = apply([g], w)
        if len(w2) < len(w) and (best is None or len(w2) < best[1]):
            best = (g, len(w2))
    return best

def torus_norm(r):
    seq = []
    w = cred(r)
    while True:
        b = wl_deltas(w)
        if b is None:
            break
        seq.append(b[0]); w = apply([b[0]], w)
    from collections import deque
    seen = {canon(w): []}
    q = deque([(w, [])])
    while q:
        v, p = q.popleft()
        ex = v.count('x') - v.count('X'); ey = v.count('y') - v.count('Y')
        nsyl = sum(1 for i in range(len(v)) if v[i].lower() != v[i - 1].lower())
        if nsyl == 2 and abs(ex) >= 2 and abs(ey) >= 2 and abs(ex) + abs(ey) == len(v):
            P, Q = max(abs(ex), abs(ey)), min(abs(ex), abs(ey))
            target = canon('x' * P + 'y' * Q)
            for extra in ([], [4], [5], [6], [4, 5], [4, 6], [5, 6], [4, 5, 6]):
                if canon(apply(extra, v)) == target:
                    return P, Q, seq + p + extra
        for g in range(7):
            v2 = apply([g], v)
            if len(v2) == len(v) and canon(v2) not in seen:
                seen[canon(v2)] = p + [g]; q.append((v2, p + [g]))
    return None

r, s = sys.argv[1], sys.argv[2]
for a, b in ((r, s), (s, r)):
    res = torus_norm(a)
    if res is None:
        print('#', a, 'not torus'); continue
    P, Q, seq = res
    T = (1, 0, 0, 1)
    for g in seq:
        T = mm(MAT[g], T)
    F = minv(T)
    c0 = apply(seq, b)
    print(f'{P},{Q},{c0},{F[0]},{F[1]},{F[2]},{F[3]}')
