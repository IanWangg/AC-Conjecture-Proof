#!/usr/bin/env python3
"""Round 40, track en: independent exact re-computation of the norms of experiments/round40_en_pgl4hyp.py (section 3.2 of
research/round-40-en.md), by modular arithmetic and the Chinese remainder theorem (no floating point, no matrix inversion).

For a Levelt pair (a, c) = (comp(alpha)^-1, comp(beta)) with alpha = 4 distinct 7th roots of unity and beta = mu * (4 distinct
11th roots of unity): a^7 = 1 and c^11 = mu^11 * 1 (c has distinct eigenvalues), hence
    g = c^-4 a^2 = mu^-11 * comp(beta)^7 * comp(alpha)^5.
The 15 test entries of g^2 (off-diagonal entries and g2[0][0] - g2[k][k]) therefore equal mu^-22 times those of h^2,
h = comp(beta)^7 comp(alpha)^5, and have the same absolute norm.  For a prime p = 1 (mod 616) and a primitive 616th root of
unity w mod p, the 240 embeddings zeta -> w^t (t a unit mod 616) give N(e) mod p = prod_t e(w^t) mod p.  Rigorous size bound:
companion matrices of monic polynomials whose roots are roots of unity have max-row-sum norm <= 1 + 6 = 7, so every test
entry has absolute value <= 2 * 7^24 in every embedding and |N(e)| <= (2 * 7^24)^240; the script uses primes until their
product exceeds twice this bound and recovers N(e) exactly (symmetric residue).
usage: python3 -B experiments/round40_en_pgl4modp.py   (one line per Galois orbit: |norms| digits, gcd; summary)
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
    bound = 2 * (2 * 7 ** 24) ** 240
    primes, prod = [], 1
    p = (2 ** 30 // N) * N + 1
    while prod <= bound:
        p -= N
        if is_prime(p):
            primes.append(p)
            prod *= p
    print(f'{len(primes)} primes p = 1 mod 616 below 2^30, product > 2 * (2 * 7^24)^240', flush=True)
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
            h = matmul(matpow(comp_batch(be, p), 7, p), matpow(comp_batch(al, p), 5, p), p)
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
