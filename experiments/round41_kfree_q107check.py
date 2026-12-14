#!/usr/bin/env python3
"""Round 41, track kfree: independent check of the CLASS lines of experiments/round41_kfree_q107quot.g, and the residue
coverage of Q107 (shape 66, C1/C2) they give together with Round 40's classes.

For each line  CLASS K o target ctu ctv | xlist | ylist  (permutations as image lists on 1..n):
  * the relator W_K = a^K b^-1 a^(1-K) b^3 a^-2 b^-2 evaluates to the identity;
  * x has order o (so the same permutations satisfy W_K' for every K' = K mod o);
  * the cycle types of u_K and v_K differ (v^-1 has the cycle type of v), so u is conjugate to neither v nor v^-1 in
    Sym(n), hence not in the image group.  (Lines whose cycle types agree are reported as NEEDS_GROUP_TEST: GAP's
    IsConjugate in the image group separated them; that is not re-checked here.)
Then the residue classes K = K0 (mod o) are combined with Round 40's classes for Q107 and the uncovered residues modulo
the lcm are listed.
Usage: python3 experiments/round41_kfree_q107check.py GAP_OUTPUT [GAP_OUTPUT ...]
"""
import sys, re, ast
from math import gcd
from functools import reduce

R40 = [(0, 5), (1, 5), (1, 7), (3, 6), (4, 12), (5, 7), (6, 7), (9, 15)]  # round40_kfree_residues.py, Q107


def compose(p, q):  # first p then q (GAP convention: i^(pq) = (i^p)^q)
    return [q[p[i] - 1] for i in range(len(p))]


def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j - 1] = i + 1
    return r


def power(p, e):
    n = len(p)
    r = list(range(1, n + 1))
    base = p if e >= 0 else inverse(p)
    for _ in range(abs(e)):
        r = compose(r, base)
    return r


def word(seq, P):
    n = len(next(iter(P.values())))
    r = list(range(1, n + 1))
    for g, e in seq:
        r = compose(r, power(P[g], e))
    return r


def order(p):
    seen, o = set(), 1
    for i in range(1, len(p) + 1):
        if i in seen:
            continue
        L, j = 0, i
        while j not in seen:
            seen.add(j); j = p[j - 1]; L += 1
        o = o * L // gcd(o, L)
    return o


def ctype(p):
    seen, t = set(), []
    for i in range(1, len(p) + 1):
        if i in seen:
            continue
        L, j = 0, i
        while j not in seen:
            seen.add(j); j = p[j - 1]; L += 1
        t.append(L)
    return sorted(t)


def main():
    classes = []
    ok_all = True
    for fn in sys.argv[1:]:
        for line in open(fn):
            if not line.startswith('CLASS'):
                continue
            head, xs, ys = line.split('|')
            f = head.split()
            K, o, tgt = int(f[1]), int(f[2]), f[3]
            x = ast.literal_eval(xs.strip()); y = ast.literal_eval(ys.strip())
            n = max(len(x), len(y)); x += list(range(len(x) + 1, n + 1)); y += list(range(len(y) + 1, n + 1))
            P = {'a': x, 'b': y}
            Wk = word([('a', K), ('b', -1), ('a', 1 - K), ('b', 3), ('a', -2), ('b', -2)], P)
            u = word([('b', 2), ('a', -1), ('b', -2), ('a', K), ('b', -1), ('a', K), ('a', 1)], P)
            v = word([('b', 3), ('a', -1), ('b', -2), ('a', 2 * K), ('a', -2)], P)
            rel = Wk == list(range(1, n + 1))
            oo = order(x) == o
            sep = ctype(u) != ctype(v)
            verdict = 'OK' if (rel and oo and sep) else ('NEEDS_GROUP_TEST' if (rel and oo) else 'FAIL')
            if verdict == 'FAIL':
                ok_all = False
            print('K=%d o=%d %s n=%d relator=%s order=%s cycletypes_differ=%s -> %s (class %d mod %d)'
                  % (K, o, tgt, n, rel, oo, sep, verdict, K % o, o))
            if verdict == 'OK':
                classes.append((K % o, o))
    allc = sorted(set(R40) | set(classes))
    L = reduce(lambda p, q: p * q // gcd(p, q), [m for _, m in allc], 1)
    unc = [r for r in range(L) if not any(r % m == k for k, m in allc)]
    print('new classes (checked here):', sorted(set(classes)))
    print('Round 40 classes:', R40)
    print('combined modulus %d: %d of %d residues uncovered' % (L, len(unc), L))
    print('uncovered residues (first 60):', unc[:60])
    print('ALL LINES OK' if ok_all else 'SOME LINE FAILED')


if __name__ == '__main__':
    main()
