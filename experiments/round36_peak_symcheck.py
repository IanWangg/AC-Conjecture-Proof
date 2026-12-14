#!/usr/bin/env python3
# Round 36, track peak (see research/round-36-peak.md).
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import *
from round36_peak_frozen import connect
def find_aut(M):
    # an automorphism with matrix M (up to inner): search images of short length
    a,b,c,d = M
    letters = 'xXyY'
    for L1 in range(1,5):
        for L2 in range(1,7):
            for ix in itertools.product(letters, repeat=L1):
                ix = red(''.join(ix))
                if len(ix)!=L1 or ab(ix)!=(a,c): continue
                for iy in itertools.product(letters, repeat=L2):
                    iy = red(''.join(iy))
                    if len(iy)!=L2 or ab(iy)!=(b,d): continue
                    # check it is an automorphism: commutator image conjugate to [x,y]^{+-1}
                    cm = ccanon(apply((ix,iy),'xyXY'))
                    if cm in (ccanon('xyXY'),): return (ix,iy)
    return None
cases0 = [('xxxyxxxyxxYYYXyyyXYXXXYXXXYXy', (1,-3,0,-1), ['xyyyxYY','xyyyyxYYY','xxxyxxxyxxYYYXyxyyXXXYXXXYXy','xxxyxxxyxYYYxxyyyyXYXXXYXXXYxy'], (0,1,-1,0)),
         ('xxxxyXXXYYYXYYYXYxyyyxyyyxyyy', (1,0,3,-1), ['xxxxyXXXy','xxxyXXy','xxxyXXXYYYXYYYXYxyyyyxyyyxy','xxxxyXXXYYYXYYYxxyXyyyxyyyxyyy'], (1,-1,-3,2))]
REF = "-2,-1,3,1;-2,-1,3,2;-1,-1,0,1;-1,-1,3,2;-1,0,0,-1;-1,0,3,1;1,0,-3,-1;1,0,0,1;1,1,-3,-2;1,1,0,-1;2,1,-3,-2;2,1,-3,-1"
D = set(pnorm(tuple(int(t) for t in e.split(','))) for e in REF.split(';'))
for W, M, partners, F in []:
    tau = find_aut(M)
    print('W', W, 'tau', tau, 'mat', mat(tau), 'tau(W)~W^+-1:', ccanon(apply(tau, W)) == ccanon(W))
    g = mmul(mmul(F, M), minv(F)); print('  F rho F^-1 =', pnorm(g), 'in D:', pnorm(g) in D)
    for s in partners:
        ts = cred(apply(tau, s))
        d = connect(W, s, ts, max(len(s), len(ts)) + 6, 300000)
        print('  partner', s, '-> tau(s)', ccanon(ts), 'frozen distance', d)
print('==== with the actual stabiliser elements')
for W, Mp, partners, F in cases0:
    S = stab(W); M = [m for m in S if m != (1,0,0,1)][0]
    tau = find_aut(M)
    print('W', W, 'Stab', S, 'tau', tau, 'tau(W)~W^+-1:', ccanon(apply(tau, W)) == ccanon(W))
    g = mmul(mmul(F, M), minv(F)); print('  frame coset rep F =', F, ' F rho F^-1 =', pnorm(g), 'in D:', pnorm(g) in D)
    for s in partners:
        ts = cred(apply(tau, s))
        d = connect(W, s, ts, max(len(s), len(ts)) + 4, 300000)
        print('  partner', s, '-> tau(s)', ccanon(ts), 'frozen distance', d)
