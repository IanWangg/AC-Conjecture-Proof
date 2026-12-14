#!/usr/bin/env python3
"""Round 37, track exact (decisive question 2): empirical slack test for frozen family balls of non-torus classes.
For a random sample of C'(1/6) classes and of Brown (free-by-cyclic, not C'(1/6)) classes of a closure signature file, it runs
  OPEN --famball W,s,L0,L0+EXTRA,1500000
(round37_exact_open.cpp, built from experiments/round37_exact_open.cpp) and reports the number of partners (W, s') of length <= L0
found by the frozen BFS with caps L0, L0+1, ..., L0+EXTRA, and the smallest cap from which this number is stable.
This is a HEURISTIC check of the conjectured cap bound L0 + 2*maxpiece for C'(1/6) families; it proves nothing.
Usage: python3 round37_exact_famball_sample.py OPEN SIGFILE NSAMPLE L0 EXTRA   (seed 37)
"""
import sys, subprocess, random
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round37_exact_census as C
random.seed(37)
OPEN = sys.argv[1]; sig = sys.argv[2]; nsamp = int(sys.argv[3]); L0x = int(sys.argv[4]); extra = int(sys.argv[5])
comps = {}
for line in open(sig):
    f = line.split()
    if f and f[0] == 'C': comps.setdefault(f[2], f[3])
c6 = [w for w in comps if 6 * C.max_piece(w) < len(w)]
br = [w for w in comps if not (6 * C.max_piece(w) < len(w)) and C.brown(w) and C.brown(w)[0]]
for label, pool in (("C'(1/6)", c6), ('Brown, not C\'(1/6)', br)):
    sample = random.sample(pool, min(nsamp, len(pool)))
    for w in sample:
        s = comps[w]; L0 = max(L0x, len(s)); mp = C.max_piece(w)
        out = subprocess.run([OPEN, '--famball', f'{w},{s},{L0},{L0 + extra},1500000'], capture_output=True, text=True, timeout=600).stdout.strip()
        caps = []
        for part in out.split(' cap ')[1:]:
            c, rest = part.split(': ', 1); n0 = int(rest.split()[0]); caps.append((int(c), n0, 'BUDGET' in rest))
        complete = [z for z in caps if not z[2]]
        if not complete: print(f'{label} W {w} |W| {len(w)} piece {mp} s {s} L0 {L0}: no complete ball'); continue
        nmax = complete[-1][1]; cstar = min(c for c, n0, b in complete if n0 == nmax)
        print(f'{label} W {w} |W| {len(w)} maxpiece {mp} s {s} L0 {L0}: partners<=L0 at caps {[(c, n0) for c, n0, b in caps]}; stable from cap {cstar} (excess {cstar - L0}); largest complete cap {complete[-1][0]}; bound L0+2*maxpiece = {L0 + 2 * mp}')
