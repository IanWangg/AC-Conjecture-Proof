#!/usr/bin/env python3
"""Round 36, track fthree: separate u from v^{+-1} up to conjugacy in G_W = <x,y | W> by finite covers.

For a transitive permutation representation rho of G_W of degree n (right action, letters applied left to right,
i -> i^g), H = Stab(0) has index n.  For an element w of G_W and a cycle (orbit) of rho(w) of length k through the
coset c, the element t_c w^k t_c^{-1} lies in H; its class in H^ab (tensor F_ell) does not depend on the point chosen
on the cycle nor on the transversal t.  The multiset

    I_ell(w) = { (k, [t_c w^k t_c^{-1}] in H^ab/ell) : cycles of rho(w) }

is a conjugacy invariant of w in G_W (if v = g u g^-1, the bijection Hh -> Hhg carries the cycles of v to the cycles
of u and the elements to H-conjugates).  I_ell(w^-1) is I_ell(w) with all classes negated.  So I_ell(u) differing
from I_ell(v) and from -I_ell(v) proves that u is conjugate neither to v nor to v^-1 in G_W.  With ell = 0 the test
is the cycle type alone (conjugacy in S_n).

H^ab is computed by Reidemeister-Schreier: Schreier generators = edges (c, g) of the coset graph (g in {x, y}),
tree edges of a BFS spanning tree are trivial, relators = W read from every coset.  A class is the canonical reduced
form of the edge vector modulo the F_ell-span of the relator rows (reduced row echelon form).

Usage: python3 round36_fthree_coversep.py CASEFILE LISFILE [ELLS] [MAXDEG]
  CASEFILE: GAP list CASES := [ [name, W, u, v], ... ];   LISFILE: output of round33_bridge4_lowindex.cpp
  ELLS: comma separated primes (default 2,3,5,7); MAXDEG: largest degree used (default all).
Output: one line per case
  SEP name kind n ell ximg yimg      (kind = perm: cycle types differ; cover: I_ell differs)
  NOSEP name reps_tried
"""
import sys
import re
from collections import defaultdict

LET = {'x': (0, 1), 'X': (0, -1), 'y': (1, 1), 'Y': (1, -1)}


def perm_of(word, P, Pinv, n):
    r = list(range(n))
    for ch in word:
        g, e = LET[ch]
        q = P[g] if e == 1 else Pinv[g]
        r = [q[r[i]] for i in range(n)]
    return r


def cycles(p):
    n = len(p); seen = [False] * n; out = []
    for i in range(n):
        if not seen[i]:
            c = []; j = i
            while not seen[j]:
                seen[j] = True; c.append(j); j = p[j]
            out.append(c)
    return out


class Cover:
    def __init__(self, W, P, n, ell):
        self.n, self.P, self.ell = n, P, ell
        self.Pinv = [[0] * n for _ in range(2)]
        for g in range(2):
            for i in range(n):
                self.Pinv[g][P[g][i]] = i
        # BFS spanning tree from 0
        tree = set(); seen = {0}; fr = [0]
        while fr:
            nf = []
            for c in fr:
                for g in range(2):
                    d = P[g][c]
                    if d not in seen:
                        seen.add(d); tree.add((c, g)); nf.append(d)
                    d = self.Pinv[g][c]
                    if d not in seen:
                        seen.add(d); tree.add((d, g)); nf.append(d)
            fr = nf
        assert len(seen) == n, 'not transitive'
        self.col = {}
        for c in range(n):
            for g in range(2):
                if (c, g) not in tree:
                    self.col[(c, g)] = len(self.col)
        self.m = len(self.col)
        rows = [self.walk(W, c)[0] for c in range(n)]
        for c in range(n):
            assert self.walk(W, c)[1] == c, 'W does not act trivially'
        self.basis = self.rref(rows)

    def walk(self, word, c):
        v = [0] * self.m
        for ch in word:
            g, e = LET[ch]
            if e == 1:
                k = self.col.get((c, g))
                if k is not None:
                    v[k] += 1
                c = self.P[g][c]
            else:
                d = self.Pinv[g][c]
                k = self.col.get((d, g))
                if k is not None:
                    v[k] -= 1
                c = d
        return v, c

    def rref(self, rows):
        ell = self.ell; basis = []  # list of (pivot, row) with row[pivot] = 1
        for r in rows:
            r = [x % ell for x in r]
            for piv, b in basis:
                if r[piv]:
                    f = r[piv]; r = [(x - f * y) % ell for x, y in zip(r, b)]
            nz = [i for i, x in enumerate(r) if x]
            if not nz:
                continue
            p = nz[0]; f = pow(r[p], ell - 2, ell); r = [(x * f) % ell for x in r]
            nb = []
            for piv, b in basis:
                if b[p]:
                    g = b[p]; b = [(x - g * y) % ell for x, y in zip(b, r)]
                nb.append((piv, b))
            nb.append((p, r)); basis = nb
        return basis

    def reduce(self, v):
        ell = self.ell; r = [x % ell for x in v]
        for piv, b in self.basis:
            if r[piv]:
                f = r[piv]; r = [(x - f * y) % ell for x, y in zip(r, b)]
        return tuple(r)

    def invariant(self, word, sign=1):
        p = perm_of(word, self.P, self.Pinv, self.n)
        inv = []
        for cyc in cycles(p):
            k = len(cyc); c = cyc[0]
            vec, end = self.walk(word * k, c)
            assert end == c
            inv.append((k, self.reduce([sign * x for x in vec])))
        return sorted(inv)


def cycle_type(word, P, Pinv, n):
    return sorted(len(c) for c in cycles(perm_of(word, P, Pinv, n)))


def main():
    cases = re.findall(r'\["([^"]+)", "(\w+)", "(\w+)", "(\w+)"\]', open(sys.argv[1]).read())
    reps = defaultdict(list)
    for line in open(sys.argv[2]):
        p = line.split()
        if len(p) < 2:
            continue
        W, n = p[0], int(p[1])
        reps[W].append((n, [int(t) for t in p[2:2 + n]], [int(t) for t in p[2 + n:2 + 2 * n]]))
    ells = [int(t) for t in sys.argv[3].split(',')] if len(sys.argv) > 3 else [2, 3, 5, 7]
    maxdeg = int(sys.argv[4]) if len(sys.argv) > 4 else 99
    for name, W, u, v in cases:
        done = False; tried = 0
        rl = sorted(reps[W], key=lambda r: r[0])
        # pass 1: cycle types (cheap), pass 2: covers
        for n, xi, yi in rl:
            if n > maxdeg:
                continue
            tried += 1
            P = [xi, yi]; Pinv = [[0] * n for _ in range(2)]
            for g in range(2):
                for i in range(n):
                    Pinv[g][P[g][i]] = i
            assert perm_of(W, P, Pinv, n) == list(range(n))
            if cycle_type(u, P, Pinv, n) != cycle_type(v, P, Pinv, n):
                print('SEP', name, 'perm', n, 0, ' '.join(map(str, xi)), ' '.join(map(str, yi))); done = True; break
        if not done:
            for ell in ells:
                for n, xi, yi in rl:
                    if n > maxdeg:
                        continue
                    C = Cover(W, [xi, yi], n, ell)
                    iu = C.invariant(u)
                    if iu != C.invariant(v) and iu != C.invariant(v, -1):
                        print('SEP', name, 'cover', n, ell, ' '.join(map(str, xi)), ' '.join(map(str, yi)))
                        done = True; break
                if done:
                    break
        if not done:
            print('NOSEP', name, tried)
        sys.stdout.flush()


if __name__ == '__main__':
    main()
