#!/usr/bin/env python3
"""Round 42 twfam: Claim 7' on Gamma = <T_P, L_2, R_P> (research/round-42-twfam.md, Section 3).
Checks, with exact rationals, every ingredient of the ping-pong proof for P = 5, 7:
 (1) R_P T_P R_P = T_P^-1 and R_P L_2 R_P = T_P L_2^-1 T_P^-1 (so Gamma = H x| <R_P>, H = <T_P, L_2>);
 (2) for every reduced word g in T_P^{+-1}, L_2^{+-1} of length <= N (right action on slopes z = lambda_2/lambda_1 of
     lambda = chi M), z0.g lies in X_L = {|z| <= P/(2(P-1))} if the last letter is L, in {|z| >= P - P/(2(P-1))} if the
     last letter is T and the word has length >= 2, and equals z0 + kP if g = T^k;  hence |z0.g - z0| >= Delta;
 (3) every lambda in the orbit with the coincidence condition m | k has lambda = chi, and Stab(chi) = {I, R_P};
 (4) the window bound: m | k with lambda != chi forces |z - z0| <= delta = P/(2(P-1)) < Delta = P(P-2)/(2(P-1)).
usage: python3 experiments/round42_twfam_claim7.py [N]"""
import sys
from fractions import Fraction as Fr

def mul(A, B):
    return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])

def inv(A):
    d = A[0]*A[3]-A[1]*A[2]
    return (A[3]*d, -A[1]*d, -A[2]*d, A[0]*d)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
for P, c in ((5, (-2, -1)), (7, (4, 1))):
    chi = (2, -P)
    assert 2*c[0] - P*c[1] in (1, -1) and c[1] % 2 == 1        # chi(c_P) = +-1, e_y(c_P) odd
    T = (1, P, 0, 1); L = (1, 0, 2, 1); R = (1, -P, 0, -1)
    assert mul(mul(R, T), R) == inv(T)
    assert mul(mul(R, L), R) == mul(mul(T, inv(L)), inv(T))
    z0 = Fr(-P, 2); dL = Fr(P, 2*(P-1)); rho = P - dL; Delta = Fr(P*(P-2), 2*(P-1)); delta = Fr(P, 2*(P-1))
    assert Delta > delta
    gens = [(T, 'T'), (inv(T), 'T'), (L, 'L'), (inv(L), 'L')]
    lam_row = lambda M: (chi[0]*M[0]+chi[1]*M[2], chi[0]*M[1]+chi[1]*M[3])
    def coin(lam):
        a, r1 = divmod(lam[0]-2, 2*P); b, r2 = divmod(lam[1]+P, 2*P)
        assert r1 == 0 and r2 == 0                              # lambda = chi mod 2P
        m = P*a + 2*b; k = a*c[0] + b*c[1]
        return (m == 0 and k == 0) or (m != 0 and k % m == 0)
    # BFS over reduced words: state (M, last generator index, word length, letter type, pure-T flag)
    frontier = [((1, 0, 0, 1), -1, 0, None, True)]
    nwords = 0; ncoin = 0; mindist = None
    for depth in range(N):
        nf = []
        for M, last, ln, typ, pureT in frontier:
            for gi, (g, gt) in enumerate(gens):
                if last >= 0 and gi == (last ^ 1):
                    continue
                if last >= 0 and gens[last][1] == gt:   # same letter type: only continue the same power direction
                    if gi != last:
                        continue
                M2 = mul(M, g); lam = lam_row(M2); nwords += 1
                z = Fr(lam[1], lam[0])
                newtyp = gt
                # power-syllable bookkeeping: the region claim refers to the last syllable
                pure = pureT and gt == 'T'
                if gt == 'L':
                    assert abs(z) <= dL, (P, M2, z)
                elif pure:
                    assert (z - z0) % P == 0 and z != z0
                else:
                    assert abs(z) >= rho, (P, M2, z)
                d = abs(z - z0)
                assert d >= Delta
                mindist = d if mindist is None or d < mindist else mindist
                for e in (0, 1):
                    lamR = lam_row(mul(M2, R)) if e else lam
                    if coin(lamR):
                        ncoin += 1
                nf.append((M2, gi, ln+1, newtyp, pure))
        frontier = nf
    # window bound (4) for all a != 0, |a| <= 200 and all b with |m| <= |a|
    for a in range(-200, 201):
        if a == 0:
            continue
        for b in range(-200*P, 200*P+1):
            m = P*a + 2*b
            if m == 0 or abs(m) > abs(a):
                continue
            lam = (2+2*P*a, -P+2*P*b); z = Fr(lam[1], lam[0])
            assert abs(z - z0) <= delta
    print('P=%d: %d non-identity reduced words of length <= %d; regions as claimed; min |z - z0| = %s >= Delta = %s; '
          'coincidences among g and g*R_P with g != 1: %d; delta = %s' % (P, nwords, N, mindist, Delta, ncoin, delta))
    assert ncoin == 0
print('ALL CHECKS PASSED')
