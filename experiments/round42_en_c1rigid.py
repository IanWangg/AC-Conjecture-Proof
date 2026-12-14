#!/usr/bin/env python3
"""Round 42, track en: C1 type (4,4,8), the RIGID SUBCASE g = c^-4 a^2 of pseudo-reflection type (research/round-42-en.md, 2.3).

In type (4,4,8) put a' = a^-2, c' = c^4 (both regular; a = a'^3, c = mu^-11 c'^3) and g = c^-4 a^2, so a'c' = g^-1.  If g has
dim C(g) = 10 (eigenvalues +-beta with multiplicities (1,3)/(3,1); a transvection times a scalar in characteristic 2), the pair
(a', c') is a Levelt pair exactly as in Round 40's type (4,4,10): a' = comp(alpha)^-1, c' = comp(beta) with alpha = 4 distinct
7th roots of unity, beta = mu * (4 distinct 11th roots), prod beta = -prod alpha, no common root (Beukers-Heckman), 4200 pairs in
28 Galois orbits (the same set as Round 40).  The relation (ac)^2 = 1 of T1 becomes: h^2 is scalar for
    h = a'^3 c'^3 = comp(alpha)^-3 comp(beta)^3 = comp(alpha)^4 comp(beta)^3     (comp(alpha)^7 = 1).
The 15 test entries of h^2 (off-diagonal entries, h2[0][0] - h2[k][k]) must all vanish mod P.  Exact norms by CRT over primes
p = 1 (mod 616): companion matrices of these polynomials have max-row-sum norm <= 7, so every test entry has absolute value
<= 2 * 7^14 in every embedding and |N(e)| <= (2 * 7^14)^240.  Every characteristic-l pair (l = 2, 7, 11 included) is the
reduction of a characteristic-0 pair (companion matrices of the reduced polynomials), so gcd = 1 on an orbit excludes it in
every characteristic.  (Derived from experiments/round40_en_pgl4modp.py; only the tested word and the bound differ.)
usage: python3 -B experiments/round42_en_c1rigid.py
"""

import itertools
import math

import numpy as np

P7, Q11, DIM = 7, 11, 4
N = 616


def triples():
    out = set()
    for I in itertools.combinations(range(P7), DIM):
        A = tuple(sorted((-i * (N // P7)) % N for i in I))
        for J in itertools.combinations(range(Q11), DIM):
            s = (N // 2 + sum(A) - sum(j * (N // Q11) for j in J)) % N
            for m in range(N):
                if (DIM * m - s) % N == 0:
                    B = tuple(sorted((m + j * (N // Q11)) % N for j in J))
                    if set(A) & set(B):
                        continue
                    out.add((A, B))
    return out


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prim_root_616(p):
    for h in range(2, 10 ** 6):
        w = pow(h, (p - 1) // N, p)
        if all(pow(w, N // q, p) != 1 for q in (2, 7, 11)):
            return w
    raise ValueError


def matmul(X, Y, p):
    # X, Y: (k, 4, 4) int64 arrays with entries < p < 2^30; exact via splitting into one product per inner index
    Z = np.zeros_like(X)
    for i in range(DIM):
        Z = (Z + X[:, :, i:i + 1] * Y[:, i:i + 1, :]) % p
    return Z


def matpow(X, e, p):
    R = None
    B = X.copy()
    while e:
        if e & 1:
            R = B.copy() if R is None else matmul(R, B, p)
        e >>= 1
        if e:
            B = matmul(B, B, p)
    return R


def comp_batch(roots, p):
    # roots: (k, 4) residues; companion matrices (k, 4, 4) of prod (X - r_i): last column = -coefficients
    k = roots.shape[0]
    co = np.zeros((k, DIM + 1), dtype=np.int64)
    co[:, 0] = 1                       # co[:, j] = coefficient of X^j, built up by multiplying (X - r)
    deg = 0
    for i in range(DIM):
        r = roots[:, i]
        new = np.zeros_like(co)
        new[:, 1:deg + 2] = co[:, 0:deg + 1]
        new[:, 0:deg + 1] = (new[:, 0:deg + 1] - (co[:, 0:deg + 1] * r[:, None]) % p) % p
        co = new
        deg += 1
    M = np.zeros((k, DIM, DIM), dtype=np.int64)
    for i in range(1, DIM):
        M[:, i, i - 1] = 1
    for i in range(DIM):
        M[:, i, DIM - 1] = (-co[:, i]) % p
    return M


def main():
    T = triples()
    units = [t for t in range(1, N) if math.gcd(t, N) == 1]
    seen, reps = set(), []
    for X in sorted(T):
        if X in seen:
            continue
        orb = set()
        for t in units:
            orb.add((tuple(sorted(t * x % N for x in X[0])), tuple(sorted(t * x % N for x in X[1]))))
        seen |= orb
        reps.append((X, len(orb)))
    print(f'{len(T)} triples, {len(reps)} Galois orbits', flush=True)
    bound = 2 * (2 * 7 ** 14) ** 240
    primes, prod = [], 1
    p = (2 ** 30 // N) * N + 1
    while prod <= bound:
        p -= N
        if is_prime(p):
            primes.append(p)
            prod *= p
    print(f'{len(primes)} primes p = 1 mod 616 below 2^30, product > 2 * (2 * 7^14)^240', flush=True)
    ut = np.array(units, dtype=np.int64)
    res = [[0] * 15 for _ in reps]      # CRT accumulators
    mod = 1
    for p in primes:
        w = prim_root_616(p)
        wp = np.array([pow(w, k, p) for k in range(N)], dtype=np.int64)
        for oi, (X, _) in enumerate(reps):
            A = np.array(X[0], dtype=np.int64)
            B = np.array(X[1], dtype=np.int64)
            al = wp[(ut[:, None] * A[None, :]) % N]
            be = wp[(ut[:, None] * B[None, :]) % N]
            h = matmul(matpow(comp_batch(al, p), 4, p), matpow(comp_batch(be, p), 3, p), p)
            h2 = matmul(h, h, p)
            ent = [h2[:, i, j] for i in range(DIM) for j in range(DIM) if i != j]
            ent += [(h2[:, 0, 0] - h2[:, k, k]) % p for k in range(1, DIM)]
            for ei, v in enumerate(ent):
                r = 1
                for x in v.tolist():
                    r = r * x % p
                # CRT: combine res (mod mod) with r (mod p)
                cur = res[oi][ei]
                tt = ((r - cur) * pow(mod, -1, p)) % p
                res[oi][ei] = cur + mod * tt
        mod *= p
    bad = 0
    for oi, (X, osz) in enumerate(reps):
        norms = []
        for v in res[oi]:
            if v > mod // 2:
                v -= mod
            norms.append(abs(v))
        g = 0
        for v in norms:
            g = math.gcd(g, v)
        nz = sum(1 for v in norms if v == 0)
        mx = max(len(str(v)) for v in norms)
        print(f'orbit {oi} (size {osz}): alpha-exps {X[0]}, beta-exps {X[1]}; zero norms {nz}; max digits {mx}; gcd = {g}', flush=True)
        if g != 1:
            bad += 1
    print(f'SUMMARY (exact, modular): orbits {len(reps)}, gcd = 1 in {len(reps) - bad}, gcd != 1 in {bad}')


if __name__ == '__main__':
    main()
