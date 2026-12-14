#!/usr/bin/env python3
"""Round 36, track peak: independent re-check of frame rigidity F mu(Stab W) F^-1 in D on a --sig file of
round35_closure_open.cpp, with stabilisers recomputed by round36_peak_wh.py (own level-set BFS), and a census of the
stabilisers.  Usage: python3 round36_peak_rigidity.py SIGFILE"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import stab, mmul, minv, pnorm, cred, ccanon
REF = "-2,-1,3,1;-2,-1,3,2;-1,-1,0,1;-1,-1,3,2;-1,0,0,-1;-1,0,3,1;1,0,-3,-1;1,0,0,1;1,1,-3,-2;1,1,0,-1;2,1,-3,-2;2,1,-3,-1"
D = set(pnorm(tuple(int(t) for t in e.split(','))) for e in REF.split(';'))
assert len(D) == 6
def inD(m): return pnorm(m) in D
# D is a group (mod +-I)
for a in D:
    for b in D: assert inD(mmul(a, b))
comps = collections.defaultdict(list)
for line in open(sys.argv[1]):
    if line.startswith('C '):
        p = line.split()
        W = p[2]; F = tuple(int(t) for t in p[p.index('coset') + 1].split(','))
        comps[W].append(F)
census = collections.Counter(); bad = 0; ntrip = 0; nontriv = []
for W, Fs in comps.items():
    S = stab(W)
    if S is None: census['infinite/large'] += 1; continue
    Sp = set(pnorm(m) for m in S)          # mod +-I
    census[len(Sp)] += 1
    if len(Sp) > 1: nontriv.append((W, sorted(Sp), len(Fs)))
    for F in Fs:
        for M in S:
            ntrip += 1
            if not inD(mmul(mmul(F, M), minv(F))): bad += 1; print('VIOLATION', W, F, M)
    # all components in one double coset D F Stab: check pairwise
    F0 = Fs[0]
    for F in Fs[1:]:
        if not any(inD(mmul(F, mmul(M, minv(F0)))) for M in S): print('TWO DOUBLE COSETS', W, F0, F)
print('classes', len(comps), 'components', sum(len(v) for v in comps.values()))
print('|mu(Stab W)/+-I| census:', dict(census))
print('(component, tau) checks', ntrip, 'violations', bad)
print('classes with nontrivial stabiliser mod +-I:', len(nontriv))
byshape = collections.Counter()
for W, Sp, nf in nontriv:
    byshape[(len(W), tuple(Sp))] += 1
for W, Sp, nf in nontriv[:60]:
    print('  ', len(W), W, Sp, 'components', nf)
