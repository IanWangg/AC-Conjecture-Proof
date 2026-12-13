#!/usr/bin/env python3
"""Round 33, track e977: is u conjugate to v^{+-1} in G_H = <x,y | H>?  Search for homomorphisms
G_H -> S_n (H(X,Y) = id) under which u and v have different cycle types (then they are not conjugate,
up to inversion).  X runs over one representative per cycle type, Y over all of S_n.
Words are evaluated left to right as products of permutations acting on the right (p then q); this is a
homomorphism to S_n^op, and cycle types are the same in S_n and S_n^op.
Usage: python3 round33_e977_permsep.py H u v NMAX
"""
import sys, itertools

def mul(p, q):            # p then q
    return tuple(q[i] for i in p)

def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)

def ev(w, X, Y):
    n = len(X); Xi, Yi = inv(X), inv(Y)
    m = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    r = tuple(range(n))
    for c in w:
        r = mul(r, m[c])
    return r

def ctype(p):
    n = len(p); seen = [False] * n; t = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]:
                seen[j] = True; j = p[j]; l += 1
            t.append(l)
    return tuple(sorted(t))

def partitions(n, m=None):
    if m is None: m = n
    if n == 0:
        yield (); return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k):
            yield (k,) + p

def rep(part):
    n = sum(part); p = list(range(n)); s = 0
    for k in part:
        for i in range(k):
            p[s + i] = s + (i + 1) % k
        s += k
    return tuple(p)

def main():
    H, u, v, nmax = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    for n in range(2, nmax + 1):
        found = 0; homs = 0
        for part in partitions(n):
            X = rep(part)
            for Y in itertools.permutations(range(n)):
                if ev(H, X, Y) != tuple(range(n)):
                    continue
                homs += 1
                cu, cv = ctype(ev(u, X, Y)), ctype(ev(v, X, Y))
                if cu != cv:
                    found += 1
                    if found == 1:
                        print('n=%d SEPARATED: X=%s Y=%s  type(u)=%s type(v)=%s' % (n, X, Y, cu, cv))
        print('n=%d: %d homomorphisms (X up to conjugacy), %d separating' % (n, homs, found), flush=True)
        if found:
            return

if __name__ == '__main__':
    main()
