#!/usr/bin/env python3
"""Round 37, track census: PGL(3, Fbar_l) images of C1, C2 for EVERY prime l, including l = 3.

Round 36 (experiments/round36_family_hypernorm.py) tested the fourth relation (y^-d x)^2 = scalar through the
entries of E = 3 g^2 - tr(g^2) I, which is scalar modulo 3; so l = 3 was left open there.  Here the test uses the
eight entries g2[i][j] (i != j), g2[0][0] - g2[1][1], g2[0][0] - g2[2][2] of g2 = g^2, which all vanish modulo a
prime P iff g^2 is scalar modulo P, in every characteristic.  For one triple per Galois orbit the norms
N(e) = prod_{t in (Z/N)^*} e(alpha^t, beta^t) are computed (mpmath, rounded, integrality checked) and their gcd.
The triples and Galois orbits are those of Round 36 (n = 3 hypergeometric triples: alpha = zeta_p^-i,
beta = mu zeta_q^j, prod beta = -prod alpha), so the list of orbits is identical.

Why every characteristic is covered (proved; see research/round-37-census.md section 1.3): Scott's formula and
Levelt's companion-matrix construction are valid over every algebraically closed field, so an absolutely
irreducible image in PGL(3, Fbar_l) is given by a companion pair whose eigenvalues are roots of unity of order
dividing 2pq (times the normalisation); each such pair is the reduction modulo a prime P | l of a triple of the
characteristic-0 list (roots of unity reduce surjectively; in characteristic 2 the reflection becomes a
transvection, in characteristic p resp. q the order-p resp. order-q element becomes regular unipotent).  The
relation holds modulo P iff all eight entries lie in P, so l divides all eight norms.  gcd = 1 in every orbit
therefore excludes absolutely irreducible PGL(3, Fbar_l) images for every prime l.

usage: python3 -B experiments/round37_census_pgl3char3.py [C1|C2|a,b,c,d] [dps]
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
    triples = set()
    for I in itertools.combinations(range(p), 3):
        A = tuple(sorted((-i * (N // p)) % N for i in I))
        for J in itertools.combinations(range(q), 3):
            s = (N // 2 + sum(A) - sum(j * (N // q) for j in J)) % N
            for m in range(N):
                if (3 * m - s) % N == 0:
                    B = tuple(sorted((m + j * (N // q)) % N for j in J))
                    if set(A) & set(B):
                        continue
                    triples.add((A, B))
    seen, reps = set(), []
    for T in sorted(triples):
        if T in seen:
            continue
        orb = set()
        for t in units:
            orb.add((tuple(sorted(t * x % N for x in T[0])), tuple(sorted(t * x % N for x in T[1]))))
        seen |= orb
        reps.append((T, len(orb)))
    print(f'{name}: {len(triples)} hypergeometric triples, {len(reps)} Galois orbits, N = {N}', flush=True)
    z = mp.exp(2j * mp.pi / N)

    def comp(r):
        c1 = -(r[0] + r[1] + r[2])
        c2 = r[0] * r[1] + r[0] * r[2] + r[1] * r[2]
        c3 = -(r[0] * r[1] * r[2])
        return mp.matrix([[0, 0, -c3], [1, 0, -c2], [0, 1, -c1]])

    def entries(A, B, t):
        al = [z ** ((t * x) % N) for x in A]
        be = [z ** ((t * x) % N) for x in B]
        a = mp.inverse(comp(al))
        c = comp(be)
        g = mp.inverse(c) ** d_ * a ** e
        g2 = g * g
        return [g2[0, 1], g2[0, 2], g2[1, 0], g2[1, 2], g2[2, 0], g2[2, 1], g2[0, 0] - g2[1, 1], g2[0, 0] - g2[2, 2]]

    bad = {}
    for (T, osz) in reps:
        prods = [mp.mpc(1)] * 8
        for t in units:
            ent = entries(T[0], T[1], t)
            prods = [prods[k] * ent[k] for k in range(8)]
        norms = []
        for prod in prods:
            re = mp.nint(prod.real)
            if abs(prod - re) > 1e-6:
                print('  WARNING non-integral norm', T, mp.nstr(abs(prod - re), 5))
            norms.append(int(re))
        g = 0
        for v in norms:
            g = math.gcd(g, abs(v))
        if g != 1:
            bad[T] = g
            print(f'  orbit {T} (size {osz}): gcd = {g}  (divisible by 3: {g % 3 == 0})', flush=True)
    print(f'{name}: orbits {len(reps)}, orbits with gcd != 1: {len(bad)}, gcd divisible by 3: {sum(1 for g in bad.values() if g % 3 == 0)}')
    return bad


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'C1'
    dps = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    if which == 'C1':
        run('C1', 4, 3, 7, 4, dps)
    elif which == 'C2':
        run('C2', 5, 2, 7, 6, dps)
    else:
        a_, b_, c_, d_ = (int(t) for t in which.split(','))
        run('control ' + which, a_, b_, c_, d_, dps)
