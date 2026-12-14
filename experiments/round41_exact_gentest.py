#!/usr/bin/env python3
# Round 41, track exact (research/round-41-exact.md §1.3): synthetic validation lines "W u CAP BUDGET L" for round41_exact_dr.py validate:
# P3 classes of a closure signature, u = Dehn reduction of a product of 1-3 long relator subwords, CAP = L + Estar (Theorem 3).
# usage: round41_exact_gentest.py SIG N SEED MAXCAP
# synthetic validation inputs: P3 classes from a closure signature, start words built from long relator subwords (rich DR sets)
import sys, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, cyc_reduce, winv
random.seed(int(sys.argv[3]))
sig, nwant = sys.argv[1], int(sys.argv[2]); maxcap = int(sys.argv[4]) if len(sys.argv) > 4 else 40
Ws = []
seen = set()
for ln in open(sig):
    if ln.startswith('C '):
        W = ln.split()[2]
        if W not in seen: seen.add(W); Ws.append(W)
random.shuffle(Ws)
out = 0
for W in Ws:
    R = Rel(W)
    if R.pp or not R.p3: continue
    n = R.n
    for trial in range(3):
        k = random.choice([1, 2, 2, 3])
        parts = []
        for _ in range(k):
            r = random.choice(R.R); l = random.randint(max(1, n // 2 - 2 * R.m), n // 2)
            parts.append(r[:l])
        s = cyc_reduce(''.join(parts))
        if not s: continue
        u = R.dehn_reduce(s)
        if len(u) < 4: continue
        L = len(u) + random.choice([0, 1, 2, 4])
        cap = max(L, len(u)) + R.estar
        if cap > maxcap: continue
        print(W, u, cap, 3000000, L)
        out += 1
        break
    if out >= nwant: break
