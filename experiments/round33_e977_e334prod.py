#!/usr/bin/env python3
"""Round 33 e977: is E334's escape-2 matrix h2 = [[-7,-6],[13,11]] a product of two Lemma-S hub reflections?
Hub normalisers from results/round33_e977_e334.txt: o7 runs N1 = [[1,2],[-1,-1]], N2 = [[15,8],[-2,-1]]; o8 run N8 = [[-5,-2],[2,1]].
Lemma-S reflections in hub coordinates have the form [[1,k],[0,-1]] (k = a - B); transported: R(k) = N^-1 [[1,k],[0,-1]] N.
Usage: python3 experiments/round33_e977_e334prod.py [K]
"""
import sys
def mm(A, B): return ((A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]),
                      (A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]))
def inv(A):
    d = A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return ((A[1][1]*d, -A[0][1]*d), (-A[1][0]*d, A[0][0]*d))
def neg(A): return tuple(tuple(-v for v in r) for r in A)
K = int(sys.argv[1]) if len(sys.argv) > 1 else 40
N1 = ((1, 2), (-1, -1)); N2 = ((15, 8), (-2, -1)); N8 = ((-5, -2), (2, 1)); h2 = ((-7, -6), (13, 11))
print('N2^-1 N1 =', mm(inv(N2), N1), '  (h2 =', h2, ')')
for nm, N7 in (('N1', N1), ('N2', N2)):
    sols = []
    for k in range(-K, K + 1):
        R7 = mm(mm(inv(N7), ((1, k), (0, -1))), N7)
        for l in range(-K, K + 1):
            R8 = mm(mm(inv(N8), ((1, l), (0, -1))), N8)
            for P in (mm(R7, R8), mm(R8, R7)):
                if P in (h2, neg(h2)):
                    sols.append((k, l))
    print('o7 reflections transported by %s: solutions of h2 = +-R7(k)R8(l) or +-R8(l)R7(k), |k|,|l| <= %d: %s' % (nm, K, sols))
