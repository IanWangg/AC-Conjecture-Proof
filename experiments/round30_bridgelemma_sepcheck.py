#!/usr/bin/env python3
"""Round 30, track `bridgelemma`: independent re-check of the finite-quotient certificates printed by
experiments/round30_bridgelemma_separate.py ("SEPARATED w=W r=R t=T in S_n: X=... Y=..." lines).

A permutation is printed as i_0,...,i_{n-1} (the map j -> i_j).  separate.py multiplies with the convention
"p then q", i.e. it uses the group law of the opposite group of (S_n, o); x -> X, y -> Y is a homomorphism
F_2 -> (S_n, then).  This script, written separately, evaluates a word by tracing every point through the
letters from left to right (point j goes to X[j] for the letter x, to the preimage of j under X for X, ...),
which computes the same "then" product by a different method, and checks that
  * w(X, Y) is the identity, and
  * r(X, Y) and t(X, Y) have different cycle types.
Then x -> X, y -> Y is a homomorphism G_w = <x,y|w> -> (S_n, then) under which r and t (hence r^{+-1} and t)
are not conjugate.  (Equivalently, x -> X^-1, y -> Y^-1 is a homomorphism to (S_n, o); cycle types are
unchanged by inversion.)  For information it also reports how many certificates happen to be valid in the
composition convention with X, Y themselves.

Usage: python3 round30_bridgelemma_sepcheck.py SEPFILE
"""
import re
import sys


def perm(s):
    return [int(v) for v in s.split(',')]


def inverse(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


def trace(w, X, Y):
    """permutation j -> image of j after applying the letters of w from left to right"""
    maps = {'x': X, 'X': inverse(X), 'y': Y, 'Y': inverse(Y)}
    out = []
    for j in range(len(X)):
        k = j
        for c in w:
            k = maps[c][k]
        out.append(k)
    return out


def compose_eval(w, X, Y):
    """composition convention (p o q)(i) = p(q(i)), product of the images in the order of the word"""
    maps = {'x': X, 'X': inverse(X), 'y': Y, 'Y': inverse(Y)}
    cur = list(range(len(X)))
    for c in w:
        m = maps[c]
        cur = [cur[m[i]] for i in range(len(X))]
    return cur


def cycle_type(p):
    seen = [False] * len(p)
    out = []
    for i in range(len(p)):
        if not seen[i]:
            L, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                L += 1
            out.append(L)
    return sorted(out)


ok = tot = okc = 0
for line in open(sys.argv[1]):
    if not line.startswith('SEPARATED'):
        continue
    tot += 1
    w = re.search(r'w=(\S+)', line).group(1)
    r = re.search(r' r=(\S+)', line).group(1)
    t = re.search(r' t=(\S+)', line).group(1)
    X = perm(re.search(r'X=(\S+)', line).group(1))
    Y = perm(re.search(r'Y=(\S+)', line).group(1))
    assert sorted(X) == list(range(len(X))) and sorted(Y) == list(range(len(Y)))
    ident = list(range(len(X)))
    if trace(w, X, Y) == ident and cycle_type(trace(r, X, Y)) != cycle_type(trace(t, X, Y)):
        ok += 1
    else:
        print('FAIL', line.strip())
    if compose_eval(w, X, Y) == ident and cycle_type(compose_eval(r, X, Y)) != cycle_type(compose_eval(t, X, Y)):
        okc += 1
print('independent check: %d of %d certificates valid (also valid with X, Y in the composition convention: %d)'
      % (ok, tot, okc))
