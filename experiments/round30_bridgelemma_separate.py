#!/usr/bin/env python3
"""Round 30, track `bridgelemma`: refute family-length-1 bridge candidates by finite quotients.

A candidate (from experiments/round30_bridgelemma_doublepartner.py) is a non-torus cyclic word w with two torus
relators r, t such that (r, w) and (t, w) are both states of (translates of) the torus families of U and the two
teleport frames differ by an element outside D.  It is a bridge iff t is conjugate to r^{+-1} in
G_w = <x, y | w>.  A homomorphism G_w -> S_n is a pair of permutations (X, Y) with w(X, Y) = 1; conjugate
elements of G_w map to conjugate permutations, and r^{-1} has the cycle type of r.  So if some such pair gives
r(X, Y) and t(X, Y) of different cycle types, then t is not conjugate to r^{+-1} in G_w: the candidate is NOT a
bridge (proved, with the pair (X, Y) as a certificate that anyone can re-check by multiplying permutations).

The search runs over X in a set of cycle-type representatives of S_n and all Y in S_n (every pair is conjugate to
one of these), n = 2 .. NMAX.  Certificates are printed as permutation images of 0..n-1.

Usage: python3 round30_bridgelemma_separate.py [--nmax 7] CANDFILE   (lines "CAND partner W (...) relators R / T ...")
       python3 round30_bridgelemma_separate.py --check W R T X Y       (re-check one certificate)
"""
import itertools
import sys


def parse_perm(s):
    return tuple(int(v) for v in s.split(','))


def mul(p, q):          # apply p first, then q  (right action, words read left to right)
    return tuple(q[i] for i in p)


def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def evalw(w, X, Y):
    n = len(X)
    ims = {'x': X, 'X': inv(X), 'y': Y, 'Y': inv(Y)}
    cur = tuple(range(n))
    for c in w:
        cur = mul(cur, ims[c])
    return cur


def ctype(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            L = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                L += 1
            out.append(L)
    return tuple(sorted(out))


def partitions(n, m=None):
    if m is None:
        m = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, m), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def perm_of_type(part):
    n = sum(part)
    p = list(range(n))
    i = 0
    for k in part:
        for j in range(k):
            p[i + j] = i + (j + 1) % k
        i += k
    return tuple(p)


def separate(w, r, t, nmax):
    for n in range(2, nmax + 1):
        reps = [perm_of_type(pt) for pt in partitions(n)]
        allp = list(itertools.permutations(range(n)))
        for X in reps:
            for Y in allp:
                if evalw(w, X, Y) != tuple(range(n)):
                    continue
                if ctype(evalw(r, X, Y)) != ctype(evalw(t, X, Y)):
                    return n, X, Y
    return None


def main():
    a = sys.argv[1:]
    if a and a[0] == '--check':
        w, r, t, X, Y = a[1], a[2], a[3], parse_perm(a[4]), parse_perm(a[5])
        ok = evalw(w, X, Y) == tuple(range(len(X)))
        print('w(X,Y) = 1:', ok, ' type r:', ctype(evalw(r, X, Y)), ' type t:', ctype(evalw(t, X, Y)),
              ' SEPARATED' if ok and ctype(evalw(r, X, Y)) != ctype(evalw(t, X, Y)) else ' not separated')
        return
    nmax = 7
    if '--nmax' in a:
        i = a.index('--nmax')
        nmax = int(a[i + 1])
        a = a[:i] + a[i + 2:]
    nsep = nopen = 0
    for line in open(a[0]):
        if 'CAND partner' not in line:
            continue
        f = line.split()
        w = f[f.index('partner') + 1]
        i = f.index('relators')
        r, t = f[i + 1], f[i + 3]
        res = separate(w, r, t, nmax)
        if res:
            nsep += 1
            n, X, Y = res
            print(f'SEPARATED w={w} r={r} t={t} in S_{n}: X={",".join(map(str, X))} Y={",".join(map(str, Y))} '
                  f'types {ctype(evalw(r, X, Y))} vs {ctype(evalw(t, X, Y))}')
        else:
            nopen += 1
            print(f'OPEN w={w} r={r} t={t} (no separating homomorphism to S_n, n <= {nmax})')
        sys.stdout.flush()
    print(f'# candidates separated {nsep}, open {nopen}')


if __name__ == '__main__':
    main()
