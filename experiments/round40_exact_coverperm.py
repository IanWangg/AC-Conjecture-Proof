#!/usr/bin/env python3
"""Round 40, track exact: turn a Round 36 'cover' separation into a permutation certificate that
round36_coord_sepcheck.py can check line by line (PERM line, different cycle types).

Input lines:  name W u v n ell X0 .. X(n-1) Y0 .. Y(n-1)
  (X, Y: a transitive permutation representation of G_W = <x, y | W> on {0..n-1}, right action i -> X[i];
   ell a prime).  These are the data of a Round 36 'SEP name cover n ell X Y' line.

Construction (proved in research/round-40-exact.md, Section Q2):  H = Stab(0), M = H^ab (x) F_ell, computed by
Reidemeister-Schreier (edges (c, g) of the coset graph, BFS tree edges set to 0, relators = W read from every coset).
For a linear form phi: M -> F_ell, the rule (a, c) . g = (a + phi[e(c, g)], c.g) on F_ell x {0..n-1} is a permutation
representation of G_W (W read from (a, c) adds phi(relator row of c) = 0 and returns to c); it is transitive when
phi != 0.  If w has a cycle of length k through c with class I = [t_c w^k t_c^-1] in M, then over that cycle w has
ell cycles of length k when phi(I) = 0 and one cycle of length k*ell otherwise.  The script searches phi for which the
cycle types of u and v differ (v and v^-1 have equal cycle types), and prints
  PERM name W u v (n*ell) ximg yimg          (point (a, c) is numbered a*n + c)
which round36_coord_sepcheck.py verifies from scratch (permutations, W trivial, transitive, cycle types differ).
"""
import sys
import itertools
from collections import Counter

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def perm_maps(X, Y):
    n = len(X)
    Xi, Yi = [0] * n, [0] * n
    for i in range(n):
        Xi[X[i]] = i
        Yi[Y[i]] = i
    return {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}


def walk(word, c, P):
    """edge vector (dict edge -> coefficient) of word read from coset c, and the end coset."""
    vec = Counter()
    for ch in word:
        if ch in 'xy':
            vec[(c, ch)] += 1
            c = P[ch][c]
        else:
            g = ch.lower()
            c2 = P[ch][c]
            vec[(c2, g)] -= 1
            c = c2
    return vec, c


def rref(rows, ncol, p):
    rows = [r[:] for r in rows]
    piv = []
    rk = 0
    for col in range(ncol):
        sel = None
        for i in range(rk, len(rows)):
            if rows[i][col] % p:
                sel = i
                break
        if sel is None:
            continue
        rows[rk], rows[sel] = rows[sel], rows[rk]
        iv = pow(rows[rk][col], p - 2, p)
        rows[rk] = [(z * iv) % p for z in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        piv.append(col)
        rk += 1
    return rows[:rk], piv


def main():
    for line in open(sys.argv[1]):
        t = line.split()
        if not t or t[0].startswith('#'):
            continue
        name, W, u, v = t[:4]
        n, ell = int(t[4]), int(t[5])
        X = [int(z) for z in t[6:6 + n]]
        Y = [int(z) for z in t[6 + n:6 + 2 * n]]
        P = perm_maps(X, Y)
        edges = [(c, g) for c in range(n) for g in 'xy']
        eidx = {e: i for i, e in enumerate(edges)}
        # BFS spanning tree
        tree, seen, fr = set(), {0}, [0]
        while fr:
            c = fr.pop(0)
            for g in 'xy':
                d = P[g][c]
                if d not in seen:
                    seen.add(d); fr.append(d); tree.add((c, g))
                d = P[INV[g]][c]
                if d not in seen:
                    seen.add(d); fr.append(d); tree.add((d, g))
        assert len(seen) == n, 'not transitive'
        rows = []
        for e in tree:
            r = [0] * len(edges); r[eidx[e]] = 1; rows.append(r)
        for c in range(n):
            vec, d = walk(W, c, P)
            assert d == c, 'W not trivial'
            r = [0] * len(edges)
            for e, z in vec.items():
                r[eidx[e]] = z % ell
            rows.append(r)
        R, piv = rref(rows, len(edges), ell)
        free = [i for i in range(len(edges)) if i not in piv]
        rk = len(free)

        def cls(vec):
            r = [0] * len(edges)
            for e, z in vec.items():
                r[eidx[e]] = (r[eidx[e]] + z) % ell
            for row, pc in zip(R, piv):
                if r[pc]:
                    f = r[pc]
                    r = [(a - f * b) % ell for a, b in zip(r, row)]
            return tuple(r[i] for i in free)

        def inv(w):
            res = []
            seenp = set()
            for c in range(n):
                if c in seenp:
                    continue
                k, d, tot = 0, c, Counter()
                while True:
                    seenp.add(d)
                    vec, d2 = walk(w, d, P)
                    tot.update(vec)
                    k += 1
                    d = d2
                    if d == c:
                        break
                res.append((k, cls(tot)))
            return res
        Iu, Iv = inv(u), inv(v)
        found = None
        for phi in itertools.product(range(ell), repeat=rk):
            if not any(phi):
                continue
            f = lambda I: sum(a * b for a, b in zip(phi, I)) % ell != 0
            if Counter((k, f(I)) for k, I in Iu) != Counter((k, f(I)) for k, I in Iv):
                found = phi
                break
        print('# %s: n %d ell %d rank(M) %d  I(u) %s  I(v) %s' % (name, n, ell, rk, sorted(Iu), sorted(Iv)))
        if found is None:
            print('# %s: no linear form separates the cycle types' % name)
            continue
        phie = {}
        for e in edges:
            phie[e] = sum(a * b for a, b in zip(found, cls(Counter({e: 1})))) % ell
        N = n * ell
        XX, YY = [0] * N, [0] * N
        for a in range(ell):
            for c in range(n):
                XX[a * n + c] = ((a + phie[(c, 'x')]) % ell) * n + X[c]
                YY[a * n + c] = ((a + phie[(c, 'y')]) % ell) * n + Y[c]
        print('PERM %s %s %s %s %d %s %s  # phi %s' % (name, W, u, v, N, ','.join(map(str, XX)), ','.join(map(str, YY)),
                                                      ','.join(map(str, found))))


if __name__ == '__main__':
    main()
