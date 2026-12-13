#!/usr/bin/env python3
"""Round 24 (chirality track): the T(2,n)-type relators that a chiral C4 would allow.

For each reflection rho of D = <-I, M1, M2> (the certified part of S^(C4)) and each odd n,
compute the unique T(2,n)-type cyclic word r = theta(x^n y^2) whose hidden reflection
theta beta_n theta^{-1} (research-th02 Thm 1, beta_n = [[1,-n],[0,-1]]) equals rho, if it
exists: theta(1,0) = +-u, theta(n,2) = +-v for the (+1)- and (-1)-eigenvectors u, v of rho.
Report research/round-24-chirality.md Corollary 3.4: if S^(C4) = D, these are the only
T(2,n)-type relators in the whole AC class of C4.

Optionally (--dump FILE, a state dump of round24_chirality_engine.cpp --dump) count the
distinct torus-type relators of a forward set.

With --frozen R --dump FILE [--partners w1,w2,...]: for the torus-type relator R list the
exact conjugacy classes (in <x,y | R>, transported to <x,y | x^P y^Q>) of the partners of all
states of the dump containing R, and the classes of the given partners (one-move test:
(R, s) ~ (R, s') by one frozen-relator move iff the classes agree, research-g Lemma G0).

Usage: python3 round24_chirality_t2n_words.py [--n 3,5,11] [--dump FILE]
       python3 round24_chirality_t2n_words.py --frozen xyxyxyxYXY --dump FILE --partners xxxxxyy,xyyyxYY
"""
import os
import sys
from math import gcd
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import (torus_type, hidden_reflection, canon_cyc, cred, apply,  # noqa: E402
                                     compose, matrix, mmul, minv, WH, PERMS, ID, D6, torus_invariant)


def lift(M):
    """an automorphism (pair of image words) with matrix M (greedy Euclid on columns)"""
    phi, cur = ID, M
    gens = [(W, matrix(W)) for W in WH]

    def size(A):
        return sum(abs(v) for r in A for v in r)
    while True:
        for p in PERMS:
            if matrix(p) == cur:
                return compose(p, phi)
        W, c2 = min(((W, mmul(cur, minv(MW))) for W, MW in gens), key=lambda t: size(t[1]))
        assert size(c2) < size(cur)
        cur, phi = c2, compose(W, phi)


def eigvec(M, lam):
    a, b = M[0]
    c, d = M[1]
    if (a - lam, b) != (0, 0):
        x, y = b, -(a - lam)
    else:
        x, y = d - lam, -c
    g = gcd(abs(x), abs(y))
    return (x // g, y // g)


def allowed_words(n):
    refl = [M for M in D6 if M[0][0] + M[1][1] == 0 and M[0][0] * M[1][1] - M[0][1] * M[1][0] == -1]
    out = []
    for M in refl:
        u, v = eigvec(M, 1), eigvec(M, -1)
        word = None
        for su in (1, -1):
            for sv in (1, -1):
                U = (su * u[0], su * u[1])
                V = (sv * v[0], sv * v[1])
                if (V[0] - n * U[0]) % 2 or (V[1] - n * U[1]) % 2:
                    continue
                T = ((U[0], (V[0] - n * U[0]) // 2), (U[1], (V[1] - n * U[1]) // 2))
                if abs(T[0][0] * T[1][1] - T[0][1] * T[1][0]) != 1:
                    continue
                th = lift(T)
                assert matrix(th) == T
                r = canon_cyc(cred(apply(th, 'x' * n + 'yy')))
                t = torus_type(r)
                assert t is not None and t[0] == n and t[1] == 2
                assert hidden_reflection(n, t[2]) == M
                word = r
                break
            if word:
                break
        out.append((M, word))
    return out


def frozen_classes(R, dump, partners):
    cR = canon_cyc(cred(R))
    P, Q, thinv = torus_type(R)
    cnt, ex = Counter(), {}
    for line in open(dump):
        p = line.split()
        for r, s in ((p[2], p[3]), (p[3], p[2])):
            if r == cR:
                k = torus_invariant(cred(apply(thinv, s)), P, Q)
                cnt[k] += 1
                ex.setdefault(k, s)
    print('relator %s (type T(%d,%d)); states containing it: %d; partner classes: %d' % (R, P, Q, sum(cnt.values()), len(cnt)))
    for k, c in cnt.items():
        print('   class %s : %d states, e.g. partner %s' % (k, c, ex[k]))
    for s in partners:
        k = torus_invariant(cred(apply(thinv, s)), P, Q)
        print('   given partner %s : class %s : %s' % (s, k, 'SAME as a dump class' if k in cnt else 'different from all dump classes'))


def main(argv):
    if '--frozen' in argv:
        partners = argv[argv.index('--partners') + 1].split(',') if '--partners' in argv else []
        frozen_classes(argv[argv.index('--frozen') + 1], argv[argv.index('--dump') + 1], partners)
        return 0
    ns = [3, 5, 11]
    if '--n' in argv:
        ns = [int(v) for v in argv[argv.index('--n') + 1].split(',')]
    for n in ns:
        print('n = %d' % n)
        for M, w in allowed_words(n):
            print('   reflection %s : %s' % (M, w))
    if '--dump' in argv:
        rels = Counter()
        for line in open(argv[argv.index('--dump') + 1]):
            p = line.split()
            rels[p[2]] += 1
            rels[p[3]] += 1
        print('distinct relators:', len(rels))
        tor = {}
        for w, c in rels.items():
            t = torus_type(w)
            if t:
                hr = hidden_reflection(t[0], t[2]) if t[1] == 2 else None
                tor.setdefault((t[0], t[1]), []).append((w, c, hr))
        for k, v in sorted(tor.items()):
            print('torus type T%s: %d distinct words' % (k, len(v)))
            for w, c, hr in sorted(v, key=lambda e: -e[1]):
                print('   %s  occurrences %d  hidden reflection %s' % (w, c, hr))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
