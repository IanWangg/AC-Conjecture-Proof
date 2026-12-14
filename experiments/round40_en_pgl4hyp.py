#!/usr/bin/env python3
"""Round 40, track en: hypergeometric (pseudo-reflection) PGL(4, Fbar_l) images of C1, for EVERY prime l (research/round-40-en.md, section 3).

C1 = (x^4 y x^-3 y, x y^7 x y^-4); every PGL(4) image of C1 factors through T1 = < a, c | a^7, c^11, (ac)^2, (c^-4 a^2)^2 >
(a = image of x^-3, c = image of y; R35/R37/R38).  Scott's bound in dimension 4 (adjoint module M_4, any characteristic)
leaves three types of absolutely irreducible images (section 3.1 of the report); this script decides the rigid type
(4, 4, 10): a, c regular and ac = scalar * (pseudo-reflection with eigenvalue -1), resp. a transvection in characteristic 2.

Levelt (any field): such a pair is conjugate to (comp(alpha)^-1, comp(beta)) with companion matrices, alpha = eigenvalues of
a^-1 (4 distinct 7th roots of unity), beta = mu * (4 distinct 11th roots of unity), prod(beta) = -prod(alpha) (so that
comp(alpha)^-1 comp(beta) is a pseudo-reflection with eigenvalue -1), alpha and beta disjoint (Beukers-Heckman: irreducible);
mu is a 616th root of unity.  Every characteristic-l pair is the reduction modulo a prime P | l of such a pair.  The fourth
relation says g^2 = scalar for g = c^-4 a^2, i.e. the 15 entries g2[i][j] (i != j) and g2[0][0] - g2[k][k] (k = 1, 2, 3) of
g2 = g^2 lie in P.  They are algebraic integers of Q(zeta_616); their norms are computed (one Galois orbit at a time: the
product over the 240 conjugates, mpmath, integrality checked) and their gcd taken.  gcd = 1 excludes every l for that orbit;
all entries 0 would be an image in characteristic 0.
usage: python3 -B experiments/round40_en_pgl4hyp.py [--orbits K]  (prints one line per Galois orbit and a summary)
"""
import itertools
import math
import sys

import mpmath as mp

P, Q, D = 7, 11, 4          # a^7, c^11, (c^-D a^E)^2
E = 2                        # x = a^E with a = x^-3: E = -3^-1 mod 7 = 2
DIM = 4
N = 2 * DIM * P * Q          # 616


def triples():
    out = set()
    for I in itertools.combinations(range(P), DIM):
        A = tuple(sorted((-i * (N // P)) % N for i in I))
        for J in itertools.combinations(range(Q), DIM):
            s = (N // 2 + sum(A) - sum(j * (N // Q) for j in J)) % N
            for m in range(N):
                if (DIM * m - s) % N == 0:
                    B = tuple(sorted((m + j * (N // Q)) % N for j in J))
                    if set(A) & set(B):
                        continue
                    out.add((A, B))
    return out


def comp(r):
    # companion matrix of prod (X - r_i): last column = -coefficients
    co = [mp.mpc(1)]
    for x in r:
        co = [mp.mpc(0)] + co
        for k in range(len(co) - 1):
            co[k] -= x * co[k + 1]
    # co[k] = coefficient of X^k, co[DIM] = 1
    M = mp.matrix(DIM, DIM)
    for i in range(1, DIM):
        M[i, i - 1] = 1
    for i in range(DIM):
        M[i, DIM - 1] = -co[i]
    return M


def entries(A, B, t, z):
    al = [z ** ((t * x) % N) for x in A]
    be = [z ** ((t * x) % N) for x in B]
    a = mp.inverse(comp(al))
    c = comp(be)
    ci = mp.inverse(c)
    g = ci ** D * a ** E
    g2 = g * g
    ent = [g2[i, j] for i in range(DIM) for j in range(DIM) if i != j]
    ent += [g2[0, 0] - g2[k, k] for k in range(1, DIM)]
    return ent, (a, c)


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
    print(f'C1 in PGL(4), hypergeometric type: {len(T)} triples, {len(reps)} Galois orbits, N = {N}, |units| = {len(units)}', flush=True)
    lim = len(reps)
    if '--orbits' in sys.argv:
        lim = int(sys.argv[sys.argv.index('--orbits') + 1])
    # sanity check of the construction on the first orbit (double precision)
    mp.mp.dps = 30
    z = mp.exp(2j * mp.pi / N)
    _, (a, c) = entries(reps[0][0][0], reps[0][0][1], 1, z)
    I4 = mp.eye(DIM)
    ac = a * c
    print('sanity: |a^7 - 1| = %.1e, c^11 scalar defect %.1e, (ac)^2 scalar defect %.1e, rank(ac - 1) = 1 defect %.1e' % (
        mp.mnorm(a ** 7 - I4, 1), mp.mnorm(c ** 11 - (c ** 11)[0, 0] * I4, 1), mp.mnorm(ac * ac - (ac * ac)[0, 0] * I4, 1),
        min(abs(x) for x in mp.eig(ac - I4)[0])), flush=True)
    bad, zero = [], []
    for k, (X, osz) in enumerate(reps[:lim]):
        # magnitude estimate in double precision
        mp.mp.dps = 20
        z = mp.exp(2j * mp.pi / N)
        logs = [0.0] * 15
        for t in units:
            ent, _ = entries(X[0], X[1], t, z)
            for i in range(15):
                v = abs(ent[i])
                logs[i] += math.log10(max(float(v), 1e-300))
        order = sorted(range(15), key=lambda i: logs[i])
        mx = max(logs)
        if mx < -50:
            zero.append(X)
            print(f'orbit {k}: ALL ENTRIES ~ 0 (characteristic-0 image?)', X, flush=True)
            continue
        mp.mp.dps = int(max(logs) + 60)
        z = mp.exp(2j * mp.pi / N)
        prods = [mp.mpc(1)] * 15
        for t in units:
            ent, _ = entries(X[0], X[1], t, z)
            prods = [prods[i] * ent[i] for i in range(15)]
        norms = []
        for i in range(15):
            v = prods[i]
            r = int(mp.nint(v.real))
            if abs(v.imag) > 0.1 or abs(v.real - r) > 0.1:
                raise SystemExit(f'non-integral norm in orbit {k}, entry {i}: {v}')
            norms.append(abs(r))
        nz = [x for x in norms if x != 0]
        g = 0
        for x in nz:
            g = math.gcd(g, x)
        nzero = 15 - len(nz)
        print(f'orbit {k} (size {osz}): alpha-exps {X[0]}, beta-exps {X[1]}; zero entries {nzero}; '
              f'max log10|norm| {mx:.0f}; gcd of norms = {g}', flush=True)
        if g != 1:
            bad.append((X, g))
    print(f'SUMMARY: orbits {lim}, gcd = 1 in {lim - len(bad) - len(zero)}, gcd > 1 in {len(bad)}, all-zero {len(zero)}')
    for X, g in bad:
        print('  gcd > 1:', X, g)


if __name__ == '__main__':
    main()
