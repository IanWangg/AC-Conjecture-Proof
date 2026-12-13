#!/usr/bin/env python3
"""Round 27 (track newcand): one decisive presentation for a presentation U whose certified group
H <= S^(U) contains a swap-type reflection rho (conjugate in GL2(Z) to [[0,1],[1,0]]; every hidden
reflection of a T(2,n)-relator is of this type, research/round-27-newcand.md Lemma 1.5).

Proved (§1.7 of the report): let P in GL2(Z) with P^-1 rho P = [[0,1],[1,0]] =: J and T = [[1,1],[0,1]].
Since <J, T> = GL2(Z), for every g in the double coset H (P T^{+-1} P^-1, P T'^{+-1} P^-1) H
(T' = transpose of T) one has <H, g> = GL2(Z); hence
      S^(U) = GL2(Z)  <=>  g(U) ~AC U,
and a negative answer to this single question disproves AC.  P is determined up to the
centraliser {+-I, +-J} of J, so the set of such g does not depend on the choice of P.
The script lists, for the candidate g's, the cyclic lengths of g(U) (independent of the lift, as two
lifts differ by an inner automorphism) and prints the shortest decisive presentation.

Usage: python3 -B experiments/round27_newcand_decisive.py NAME w1,w2 "a,b,c,d;..." [NAME w1,w2 "..." ...]
       (the third argument lists generators of the certified group H; it must contain a swap-type
        reflection)
"""
import os
import sys
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import cred, apply, matrix, mmul, minv, closure, canon_cyc  # noqa: E402
from round24_chirality_t2n_words import lift  # noqa: E402

J = ((0, 1), (1, 0))
T = ((1, 1), (0, 1))
TT = ((1, 0), (1, 1))
I2 = ((1, 0), (0, 1))


def prim(v):
    g = gcd(abs(v[0]), abs(v[1]))
    return (v[0] // g, v[1] // g)


def eig(M, lam):
    a, b = M[0]
    c, d = M[1]
    if (a - lam, b) != (0, 0):
        return prim((b, -(a - lam)))
    return prim((d - lam, -c))


def is_swap_type(M):
    a, b = M[0]
    c, d = M[1]
    if a + d != 0 or a * d - b * c != -1 or M == ((1, 0), (0, 1)):
        return False
    u, v = eig(M, 1), eig(M, -1)
    return abs(u[0] * v[1] - u[1] * v[0]) == 2


def frame(rho):
    u, v = eig(rho, 1), eig(rho, -1)
    p = ((u[0] + v[0]) // 2, (u[1] + v[1]) // 2)
    q = ((u[0] - v[0]) // 2, (u[1] - v[1]) // 2)
    P = ((p[0], q[0]), (p[1], q[1]))
    assert abs(P[0][0] * P[1][1] - P[0][1] * P[1][0]) == 1
    assert mmul(mmul(minv(P), rho), P) == J, (rho, P)
    return P


def main():
    a = sys.argv[1:]
    for k in range(0, len(a), 3):
        name, pair, gens = a[k], a[k + 1].split(','), a[k + 2]
        G = [tuple(tuple(int(t) for t in s.split(',')[i:i + 2]) for i in (0, 2)) for s in gens.split(';')]
        H = sorted(closure(G))
        rhos = [M for M in H if is_swap_type(M)]
        assert rhos, 'no swap-type reflection in H'
        best = None
        rows = []
        for rho in rhos:
            P = frame(rho)
            Pi = minv(P)
            for M in (T, minv(T), TT, minv(TT)):
                g0 = mmul(mmul(P, M), Pi)
                for h in H:
                    for h2 in H:
                        g = mmul(mmul(h, g0), h2)
                        phi = lift(g)
                        assert matrix(phi) == g
                        img = [cred(apply(phi, w)) for w in pair]
                        L = sum(map(len, img))
                        key = (L, g, img)
                        rows.append(key)
                        if best is None or key < best:
                            best = key
        L, g, img = best
        Ls = sorted(set(r[0] for r in rows))
        print('%s: U = (%s), |U| = %d, |H| = %d, swap-type reflections in H: %d' % (
            name, ', '.join(pair), sum(map(len, pair)), len(H), len(rhos)))
        print('   decisive g = %s (with <H, g> = GL2(Z)); shortest g(U) = (%s), length %d; lengths seen: %s'
              % ([list(g[0]), list(g[1])], ', '.join(img), L, Ls[:6]))
        # sanity: g(U) is not cyclically equal to U up to order/inversion (else g would be in S trivially)
        same = sorted(canon_cyc(w) for w in img) == sorted(canon_cyc(w) for w in pair)
        print('   g(U) literally equal to U up to rotation/inversion/order: %s' % same)


if __name__ == '__main__':
    main()
