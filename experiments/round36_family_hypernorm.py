#!/usr/bin/env python3
"""Round 36, track family: PGL(3, F) images of C1, C2 in positive characteristic (hypergeometric triples).

By the argument of round36_family_hyper.py (Scott's formula on End(V), valid in every characteristic; Levelt's
construction is algebraic), for a prime l not dividing 2*3*p*q an absolutely irreducible image of C1 (C2) in
PGL(3, Fbar_l) is the reduction of one of the n = 3 hypergeometric triples, whose matrices have entries in
Z[zeta_N] (N = 2*3*p*q: alpha = zeta_p^-i, beta = mu zeta_q^j with mu^3 a root of unity of order | 2pq).
The relation (y^-d x)^2 = scalar holds modulo a prime P | l of Z[zeta_N] iff P contains every entry of
E = 3 g^2 - tr(g^2) I, g = (y^-d x)(a, c).  Hence l divides the norm of every entry.  This script computes, for
one triple per Galois orbit, the norms N(e) = prod_{t in (Z/N)^*} e(alpha^t, beta^t) (mpmath, high precision,
rounded and checked to be integers) and their gcd.  gcd = 1 for an orbit means: no reduction of that triple
satisfies the relation in any characteristic l not dividing N (l = 3 is excluded anyway: E is scalar mod 3).

usage: python3 -B experiments/round36_family_hypernorm.py [C1|C2] [dps]
"""
import itertools
import math
import sys

import mpmath as mp


def run(name, a_, b_, c_, d_, dps):
    mp.mp.dps = dps
    p, q = a_ + b_, c_ + d_
    N = 2 * 3 * p * q
    units = [t for t in range(1, N) if math.gcd(t, N) == 1]
    e = (-pow(b_, -1, p)) % p
    # triples as exponent tuples mod N: alpha_k = z^{A_k}, beta_k = z^{B_k}
    triples = set()
    for I in itertools.combinations(range(p), 3):
        A = tuple(sorted((-i * (N // p)) % N for i in I))
        for J in itertools.combinations(range(q), 3):
            # prod beta = -prod alpha  with beta = mu zeta_q^j: mu^3 = -prod(alpha)/prod(zeta_q^j)
            s = (N // 2 + sum(A) - sum(j * (N // q) for j in J)) % N   # exponent of mu^3
            for m in range(N):
                if (3 * m - s) % N == 0:
                    B = tuple(sorted((m + j * (N // q)) % N for j in J))
                    if set(A) & set(B):
                        continue
                    triples.add((A, B))
    # Galois orbits
    seen, reps = set(), []
    for T in sorted(triples):
        if T in seen:
            continue
        orb = set()
        for t in units:
            orb.add((tuple(sorted(t * x % N for x in T[0])), tuple(sorted(t * x % N for x in T[1]))))
        seen |= orb
        reps.append((T, len(orb)))
    print(f'{name}: {len(triples)} hypergeometric triples, {len(reps)} Galois orbits, N = {N}, |units| = {len(units)}',
          flush=True)

    z = mp.exp(2j * mp.pi / N)

    def mats(A, B, t):
        al = [z ** ((t * x) % N) for x in A]
        be = [z ** ((t * x) % N) for x in B]

        def comp(r):
            c1 = -(r[0] + r[1] + r[2])
            c2 = r[0] * r[1] + r[0] * r[2] + r[1] * r[2]
            c3 = -(r[0] * r[1] * r[2])
            return mp.matrix([[0, 0, -c3], [1, 0, -c2], [0, 1, -c1]])
        A0, B0 = comp(al), comp(be)
        a = mp.inverse(A0)
        c = B0
        X = a ** e
        g = mp.inverse(c) ** d_ * X
        g2 = g * g
        tr = g2[0, 0] + g2[1, 1] + g2[2, 2]
        E = 3 * g2 - tr * mp.eye(3)
        return E

    allone = True
    primes = {}
    for (T, osz) in reps:
        pos = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1), (0, 0), (1, 1)]
        prods = [mp.mpc(1) for _ in pos]
        for t in units:
            E = mats(T[0], T[1], t)
            for k, (r, cidx) in enumerate(pos):
                prods[k] *= E[r, cidx]
        norms = []
        for k, prod in enumerate(prods):
            re = mp.nint(prod.real)
            err = abs(prod - re)
            if err > 1e-6:
                print('  WARNING non-integral norm', T, pos[k], mp.nstr(err, 5))
            norms.append(int(re))
        g = 0
        for v in norms:
            g = math.gcd(g, abs(v))
        if g != 1:
            allone = False
            primes[T] = g
            print(f'  orbit {T} (size {osz}): gcd of entry norms = {g}', flush=True)
    print(f'{name}: orbits with gcd != 1: {len(primes)}; all gcd = 1: {allone}')
    return primes


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'C1'
    dps = int(sys.argv[2]) if len(sys.argv) > 2 else 1200
    if which == 'C1':
        run('C1', 4, 3, 7, 4, dps)
    elif which == 'C2':
        run('C2', 5, 2, 7, 6, dps)
    else:
        # positive control, e.g. 5,4,7,4 = (x^5 y x^-4 y, x y^7 x y^-4), which has a PSL(2,109) image
        # (certificates/round35_family_census_psl2.txt); its Sym^2 is a PGL(3,F_109) image, so 109 must divide
        # the gcd of some orbit.
        a_, b_, c_, d_ = (int(t) for t in which.split(','))
        run('control ' + which, a_, b_, c_, d_, dps)
