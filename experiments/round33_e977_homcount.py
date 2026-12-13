#!/usr/bin/env python3
"""Round 33 e977: |Hom(G_w, SL(2,p))| for one-relator groups G_w = <x,y | w> (an isomorphism invariant).
|Hom| = sum over conjugacy-class representatives X0 of |class(X0)| * #{Y : w(X0, Y) = I}.
Usage: python3 experiments/round33_e977_homcount.py P1,P2,... w1 w2 ...
"""
import sys
sys.path.insert(0, 'experiments')
from round33_e977_sl2sep import sl2, mul, inv, ev

def classes(G, p):
    seen = {}; reps = []
    for A in G:
        if A in seen: continue
        cl = set()
        for g in G:
            cl.add(mul(mul(g, A, p), inv(g, p), p))
        for c in cl: seen[c] = True
        reps.append((A, len(cl)))
    return reps

primes = [int(t) for t in sys.argv[1].split(',')]
words = sys.argv[2:]
for p in primes:
    G = sl2(p); reps = classes(G, p); I = (1, 0, 0, 1)
    row = []
    for w in words:
        tot = 0
        for X0, sz in reps:
            n = sum(1 for Y in G if ev(w, X0, Y, p) == I)
            tot += sz * n
        row.append(tot)
    print('p=%d ' % p + '  '.join('%s:%d' % (w, c) for w, c in zip(words, row)), flush=True)
