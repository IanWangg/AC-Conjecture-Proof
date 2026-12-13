#!/usr/bin/env python3
"""Round 27 (track `twisted`): exhaustive check of Theorem 4.6 at the matrix level.

Theorem 4.6 of research/round-27-twisted.md is a statement about the group
Gamma0' = <A, B> (with S if Q = 2) acting on Z^2, where
    A = [[1,P],[0,1]],  B = [[1,0],[Q,1]],  S = diag(1,-1),
    chi(v) = Q v1 - P v2,  rho0 = (P, Q).
It says: let v be primitive with chi(v) = +-1 (mod PQ), and let G be the matrix
produced by the ping-pong reduction of Lemma 4.5(b) (so [Gv] lies in
F = {2/Q <= |r| <= P/2}).  Then every M in Gamma0' with |chi(M v)| = 1 is of the form
    M = s^-1 N0^-1 G,  N0 in calN,  s in calS,
where calN = calS = {I} if Q >= 3, and calN = {I, S, tau = S B^-1, B^-1},
calS = {I, betaP = A S} if Q = 2.

This script verifies the statement for every primitive v in a box |v_i| <= V with
chi(v) = +-1 (mod PQ) and every M in the ball ||M||_inf <= N of Gamma0' (built by BFS
from the generators), for a list of types (P, Q).  It shares no code with the C++
engines (experiments/round27_twisted_gbar.cpp).

Usage:
    python3 -B experiments/round27_twisted_thm46_check.py [--N 300] [--V 120] [--types 3,2:5,2:...]
Output: one line per type; a final line "ALL PASS" or the first counterexamples.
"""
import argparse
import sys
from math import gcd

import numpy as np


def mat_mul(X, Y):
    return (X[0] * Y[0] + X[1] * Y[2], X[0] * Y[1] + X[1] * Y[3],
            X[2] * Y[0] + X[3] * Y[2], X[2] * Y[1] + X[3] * Y[3])


def mat_inv(X):
    det = X[0] * X[3] - X[1] * X[2]
    assert det in (1, -1)
    return (X[3] * det, -X[1] * det, -X[2] * det, X[0] * det)


I2 = (1, 0, 0, 1)


def ball(P, Q, N):
    """All elements of Gamma0' with sup-norm <= N, by BFS over the generators.

    Completeness of the BFS inside the ball: by induction, the columns of a reduced word
    in A, B that starts with a power of A (resp. B) lie in Y_A = {|r| >= P/2} (resp.
    Y_B = {|r| <= 2/Q}), and A^i (resp. B^j), i, j != 0, does not decrease the sup-norm
    of a vector whose direction lies in F u Y_B (resp. F u Y_A); within one syllable the
    norm grows with |i|.  So every suffix of a reduced word has sup-norm at most that of
    the word.  S has norm 1 and normalises <A, B>.  Since the BFS multiplies on the left,
    it reaches every element of the ball.  (Elements are stored as 4-tuples.)
    """
    gens = [(1, P, 0, 1), (1, -P, 0, 1), (1, 0, Q, 1), (1, 0, -Q, 1)]
    if Q == 2:
        gens.append((1, 0, 0, -1))
    seen = {I2}
    frontier = [I2]
    while frontier:
        nxt = []
        for M in frontier:
            for g in gens:
                X = mat_mul(g, M)
                if max(abs(c) for c in X) <= N and X not in seen:
                    seen.add(X)
                    nxt.append(X)
        frontier = nxt
    return seen


def nearest(num, den):
    """Nearest integer to num/den (den != 0); ties are rounded up."""
    if den < 0:
        num, den = -num, -den
    return (2 * num + den) // (2 * den)


def reduce_G(P, Q, v):
    """Lemma 4.5(b): returns (G, Gv) with [Gv] in F."""
    G = I2
    z1, z2 = v
    for _ in range(10000):
        if 2 * abs(z1) > P * abs(z2):          # |z1| > (P/2)|z2|  -> apply A^-k
            k = nearest(z1, P * z2)
            Ak = (1, -k * P, 0, 1)
            G = mat_mul(Ak, G)
            z1 = z1 - k * P * z2
        elif 2 * abs(z2) > Q * abs(z1):        # |z2| > (Q/2)|z1|  -> apply B^-k
            k = nearest(z2, Q * z1)
            Bk = (1, 0, -k * Q, 1)
            G = mat_mul(Bk, G)
            z2 = z2 - k * Q * z1
        else:
            return G, (z1, z2)
    raise RuntimeError("reduction did not terminate")


def candidates(P, Q, G):
    if Q >= 3:
        return {G}
    S = (1, 0, 0, -1)
    Binv = (1, 0, -2, 1)
    tau = mat_mul(S, Binv)                      # [[1,0],[2,-1]]
    beta = mat_mul((1, P, 0, 1), S)            # A S = [[1,-P],[0,-1]]
    out = set()
    for N0 in (I2, S, tau, Binv):
        for s in (I2, beta):
            out.add(mat_mul(mat_inv(s), mat_mul(mat_inv(N0), G)))
    return out


def check_type(P, Q, N, V):
    B = sorted(ball(P, Q, N))
    Ms = np.array(B, dtype=np.int64)                    # (m, 4)
    # chi(M v) = (Q M11 - P M21) v1 + (Q M12 - P M22) v2
    R = np.stack([Q * Ms[:, 0] - P * Ms[:, 2], Q * Ms[:, 1] - P * Ms[:, 3]], axis=1)
    PQ = P * Q
    vs = [(a, b) for a in range(-V, V + 1) for b in range(-V, V + 1)
          if gcd(a, b) == 1 and ((Q * a - P * b) % PQ in (1, PQ - 1))]
    Vs = np.array(vs, dtype=np.int64)                   # (n, 2)
    hits = 0
    fails = []
    nboundary = 0
    for idx, v in enumerate(vs):
        vals = R @ Vs[idx]
        good = np.nonzero(np.abs(vals) == 1)[0]
        if len(good) == 0:
            continue
        G, v0 = reduce_G(P, Q, v)
        if Q == 2 and abs(v0[0]) == abs(v0[1]):
            nboundary += 1
        C = candidates(P, Q, G)
        for j in good:
            hits += 1
            M = B[j]
            if M not in C:
                fails.append((v, M, G, v0))
    return len(B), len(vs), hits, nboundary, fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=300)
    ap.add_argument("--V", type=int, default=120)
    ap.add_argument("--types", default="3,2:5,2:7,2:9,2:11,2:21,2:4,3:5,3:7,5:8,5:17,5:7,3:11,4")
    a = ap.parse_args()
    types = [tuple(int(x) for x in t.split(",")) for t in a.types.split(":")]
    allok = True
    print(f"# round27_twisted_thm46_check: ball ||M||_inf <= {a.N}, box |v_i| <= {a.V}")
    for P, Q in types:
        assert P > Q >= 2 and gcd(P, Q) == 1 and P * Q > 4
        nb, nv, hits, nbd, fails = check_type(P, Q, a.N, a.V)
        status = "PASS" if not fails else f"FAIL ({len(fails)})"
        print(f"type ({P},{Q}): ball {nb} elements, {nv} vectors v with chi(v) = +-1 mod PQ, "
              f"{hits} pairs (M, v) with |chi(Mv)| = 1, boundary-reduced v {nbd}: {status}")
        for f in fails[:5]:
            print("   counterexample v=%s M=%s G=%s Gv=%s" % f)
        allok = allok and not fails
        sys.stdout.flush()
    print("ALL PASS" if allok else "FAILURES FOUND")


if __name__ == "__main__":
    main()
