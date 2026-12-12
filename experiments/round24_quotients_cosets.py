#!/usr/bin/env python3
"""Round 24, quotients track: a small HLT Todd-Coxeter coset enumerator.

Used for two kinds of exact finite checks:
  * index of a subgroup <words> in a finitely presented group (e.g. that an
    "exotic" pair generates a triangle group: index 1);
  * order of a finitely presented group (subgroup = trivial), e.g. the cokernel
    Q/<<pi(c)>> of a Baumslag-Solitar class coordinate c of AK(3).
A completed enumeration is a proof of the stated index (standard: a complete,
consistent coset table defines a transitive permutation action of the group on
the cosets).  An enumeration that hits the coset limit proves nothing.

Generators are single letters; inverses are upper/lower case swaps.
"""
import sys


def letters_of(rels, gens):
    return gens


class TC:
    def __init__(self, gens, rels, sub, limit=2_000_000):
        self.gens = gens
        self.ng = len(gens)
        # columns: 2*i for gen i, 2*i+1 for its inverse
        self.col = {}
        for i, g in enumerate(gens):
            self.col[g] = 2 * i
            self.col[g.swapcase()] = 2 * i + 1
        self.rels = [[self.col[c] for c in r] for r in rels if r]
        self.sub = [[self.col[c] for c in w] for w in sub if w]
        self.limit = limit
        self.table = [[0] * (2 * self.ng)]  # index 0 unused; coset 1 = subgroup
        self.table.append([0] * (2 * self.ng))
        self.p = [0, 1]  # union-find for coincidences
        self.n = 1
        self.live = 1

    @staticmethod
    def inv(c):
        return c ^ 1

    def find(self, a):
        p = self.p
        while p[a] != a:
            p[a] = p[p[a]]
            a = p[a]
        return a

    def new(self):
        if len(self.table) - 1 >= self.limit:
            raise MemoryError
        self.table.append([0] * (2 * self.ng))
        self.p.append(len(self.p))
        self.live += 1
        return len(self.table) - 1

    def define(self, a, c):
        b = self.new()
        self.table[a][c] = b
        self.table[b][self.inv(c)] = a
        return b

    def coincidence(self, a, b):
        q = [(a, b)]
        while q:
            a, b = q.pop()
            a, b = self.find(a), self.find(b)
            if a == b:
                continue
            if a > b:
                a, b = b, a
            self.p[b] = a
            self.live -= 1
            for c in range(2 * self.ng):
                tb = self.table[b][c]
                if tb:
                    # remove back pointer
                    ta = self.table[a][c]
                    self.table[b][c] = 0
                    if self.table[tb][self.inv(c)] == b:
                        self.table[tb][self.inv(c)] = 0
                    if ta:
                        q.append((ta, tb))
                    else:
                        tb2 = self.find(tb)
                        self.table[a][c] = tb2
                        if self.table[tb2][self.inv(c)] == 0:
                            self.table[tb2][self.inv(c)] = a
                        else:
                            q.append((self.table[tb2][self.inv(c)], a))

    def scan_and_fill(self, a, w):
        """HLT: trace w from a, defining cosets as needed, then deduce/coincide."""
        T = self.table
        f = a
        i = 0
        b = a
        j = len(w) - 1
        while True:
            # forward
            while i <= j and T[f][w[i]]:
                f = T[f][w[i]]
                i += 1
            if i > j:
                if f != b:
                    self.coincidence(f, b)
                return
            # backward
            while j >= i and T[b][self.inv(w[j])]:
                b = T[b][self.inv(w[j])]
                j -= 1
            if j < i:
                self.coincidence(f, b)
                return
            if i == j:
                T[f][w[i]] = b
                T[b][self.inv(w[i])] = f
                return
            self.define(f, w[i])

    def run(self):
        for w in self.sub:
            self.scan_and_fill(1, w)
        a = 1
        while a < len(self.table):
            if self.find(a) == a:
                for r in self.rels:
                    if self.find(a) != a:
                        break
                    self.scan_and_fill(a, r)
                if self.find(a) == a:
                    for c in range(2 * self.ng):
                        if self.find(a) != a:
                            break
                        if self.table[a][c] == 0:
                            self.define(a, c)
            a += 1
        return self.live


def index(gens, rels, sub, limit=2_000_000):
    t = TC(gens, rels, sub, limit)
    try:
        return t.run()
    except MemoryError:
        return None


if __name__ == '__main__':
    # self-test: S3 = <a,b | a^2, b^3, (ab)^2> has order 6; A5 = <a,b|a^2,b^3,(ab)^5> order 60
    assert index('ab', ['aa', 'bbb', 'abab'], []) == 6
    assert index('ab', ['aa', 'bbb', 'ababababab'], []) == 60
    assert index('ab', ['aa', 'bbb', 'ababababab'], ['b']) == 20
    print('selftest ok')
