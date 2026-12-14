#!/usr/bin/env python3
"""Round 39 kadj: independent check of PERM separation lines (not sharing code with round36_coord_sepcheck.py).
For each line 'PERM cls W u v n ximg yimg': x, y act on {0..n-1} on the right (i -> i^x), words are read left to right.
Checks (1) x, y are permutations, (2) W acts trivially (also in the opposite composition order, as a guard against a convention
mismatch the line must satisfy the right-action convention), (3) transitivity (union-find), (4) the cycle types of u and v differ
(then u is conjugate neither to v nor to v^-1 in the image, hence not in G_W).  With --order it also computes the order of
<x, y> by sympy's Schreier-Sims (an independent group-theoretic description).  With --brute LIMIT a line whose cycle types agree
is still accepted if |<x, y>| <= LIMIT and, enumerating <x, y> by breadth-first closure, no element conjugates u to v or to v^-1."""
import sys
def compose_right(p, q):          # first p then q (right action): i -> q[p[i]]
    return [q[i] for i in p]
def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return r
def evaluate(word, X, Y):
    n = len(X); g = {'x': X, 'X': inverse(X), 'y': Y, 'Y': inverse(Y)}
    r = list(range(n))
    for c in word: r = compose_right(r, g[c])
    return r
def cycle_type(p):
    seen = [False] * len(p); ct = []
    for i in range(len(p)):
        if not seen[i]:
            k, j = 0, i
            while not seen[j]: seen[j] = True; j = p[j]; k += 1
            ct.append(k)
    return tuple(sorted(ct))
def transitive(X, Y):
    n = len(X); par = list(range(n))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for g in (X, Y):
        for i in range(n): par[f(i)] = f(g[i])
    return len({f(i) for i in range(n)}) == 1
def closure(gens, limit):
    e = tuple(range(len(gens[0]))); seen = {e}; frontier = [e]
    while frontier:
        nf = []
        for a in frontier:
            for g in gens:
                b = tuple(g[i] for i in a)
                if b not in seen:
                    seen.add(b); nf.append(b)
                    if len(seen) > limit: return None
        frontier = nf
    return seen
def brute_nonconj(X, Y, U, V, limit):
    G = closure([X, Y], limit)
    if G is None: return False
    targets = {tuple(V), tuple(inverse(V))}
    for g in G:
        g = list(g)
        if tuple(compose_right(compose_right(inverse(g), U), g)) in targets: return False
    return True
ok = bad = 0
want_order = '--order' in sys.argv
brute = int(sys.argv[sys.argv.index('--brute') + 1]) if '--brute' in sys.argv else 0
args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith('--') and sys.argv[i - 1] != '--brute']
for line in open(args[0]):
    if not line.startswith('PERM'): continue
    t = line.split('#')[0].split()
    W, u, v, n = t[2], t[3], t[4], int(t[5])
    X = [int(z) for z in t[6].split(',')]; Y = [int(z) for z in t[7].split(',')]
    good = sorted(X) == list(range(n)) and sorted(Y) == list(range(n))
    good = good and evaluate(W, X, Y) == list(range(n)) and transitive(X, Y)
    U, V = evaluate(u, X, Y), evaluate(v, X, Y)
    cu, cv = cycle_type(U), cycle_type(V)
    good = good and (cu != cv or (brute > 0 and brute_nonconj(X, Y, U, V, brute)))
    msg = ''
    if want_order:
        from sympy.combinatorics import Permutation, PermutationGroup
        msg = ' |<x,y>| = %d' % PermutationGroup([Permutation(X), Permutation(Y)]).order()
    print('OK' if good else 'FAIL', 'n', n, 'u', u, 'v', v, 'ctype(u)', dict((k, cu.count(k)) for k in set(cu)), 'ctype(v)', dict((k, cv.count(k)) for k in set(cv)), msg)
    ok += good; bad += (not good)
print('# lines OK %d, FAIL %d' % (ok, bad))
