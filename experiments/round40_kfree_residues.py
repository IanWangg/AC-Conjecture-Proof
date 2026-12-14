#!/usr/bin/env python3
"""Round 40, track kfree: residue extension of PERM separation lines for the K-families (z = x^K).

A PERM line (checked by experiments/round36_coord_sepcheck.py) for question q at K gives permutations X, Y with W_K
trivial and u_K not conjugate to v_K^{+-1}.  If X has order o, then W_{K'}, u_{K'}, v_{K'} have the same images for
every K' = K (mod o) (x^K' = x^K in the quotient), so the line separates the question for the whole residue class.
This script re-derives the token words from questions.json, checks that the line's W, u, v are the K-expansions of
the question's words, computes o, and lists the residue classes covered and those left uncovered.
Usage: python3 experiments/round40_kfree_residues.py CERT.txt [QUESTIONS.json]
"""
import sys, json, math
from collections import defaultdict


def expand(w, K):
    m = {'x': 'x', 'X': 'X', 'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y'}
    return ''.join(m[c] for c in w)


def order(p):
    n, o, seen = len(p), 1, set()
    for i in range(n):
        if i in seen:
            continue
        L, j = 0, i
        while j not in seen:
            seen.add(j); j = p[j]; L += 1
        o = o * L // math.gcd(o, L)
    return o


def main():
    qs = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    cls = defaultdict(list)
    for line in open(sys.argv[1]):
        if not line.startswith('PERM'):
            continue
        f = line.split()
        tag, W, u, v, n, xs = f[1], f[2], f[3], f[4], int(f[5]), f[6]
        q, K = tag[4:].split('_')
        q, K = int(q), int(K[1:])
        if qs is not None:
            Q = qs[q]
            assert (expand(Q['W'], K), expand(Q['u'], K), expand(Q['v'], K)) == (W, u, v), tag
        cls[q].append((K, order([int(t) for t in xs.split(',')])))
    for q in sorted(cls):
        F = cls[q]
        L = 1
        for _, o in F:
            L = L * o // math.gcd(L, o)
        unc = [K for K in range(2, 2 + L) if not any((K - K0) % o == 0 for K0, o in F)]
        print(f'Q{q}: {len(F)} lines; classes K0 mod o: {sorted(set((K0 % o, o) for K0, o in F))}')
        print(f'     period {L}; residues K in [2, {1 + L}] not covered: {len(unc)} {unc}')


if __name__ == '__main__':
    main()
