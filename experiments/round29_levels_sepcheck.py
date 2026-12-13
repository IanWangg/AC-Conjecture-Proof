#!/usr/bin/env python3
"""Round 29 (levels): independent check of a separating permutation quotient (no GAP).

Claim checked: theta: x -> X, y -> Y (permutations of {1..n}, GAP right action i^(gh) = (i^g)^h) satisfies
theta(v) = 1 (so theta is a homomorphism of G_v = <x,y | v>, or of <x,y | v, W^m> if --m is given and
theta(W)^m = 1), and for every n in [0, ord(theta(q))) the permutations theta(U) and theta(c q^n) have
different cycle types.  Different cycle types => not conjugate in Sym(n), hence not conjugate in the image
group, hence U is conjugate in G_v (resp. H_m(v)) to NO element c q^n, n in Z (theta(c q^n) is periodic in n).
Since (c, q) is a basis of F2 with ev(q) = ev(v), {c q^n} are representatives of all conjugacy classes of
primitive elements whose image in F2/<<v>> ~ Z equals that of c: so (U, v) is not carried to a primitive
pair by Lemma F1 moves with v fixed (report, section 1).
With --group, the image group P = <theta(x), theta(y)> is enumerated (BFS closure, for |P| <= 10^6) and
conjugacy IN P is decided by brute force over all elements of P (needed when cycle types coincide).
Usage: python3 -B experiments/round29_levels_sepcheck.py "X-perm" "Y-perm" v U c q [--m m W] [--group]
  perms as comma-separated images of 1..n.
"""
import sys


def word_perm(w, X, Y):
    n = len(X)
    Xi = [0] * n
    Yi = [0] * n
    for i in range(n):
        Xi[X[i]] = i
        Yi[Y[i]] = i
    P = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    cur = list(range(n))       # i -> i^w, right action: apply letters left to right
    for ch in w:
        g = P[ch]
        cur = [g[j] for j in cur]
    return cur


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    ct = []
    for i in range(n):
        if not seen[i]:
            k = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                k += 1
            ct.append(k)
    return tuple(sorted(ct))


def order(p):
    from math import gcd
    o = 1
    for k in cycle_type(p):
        o = o * k // gcd(o, k)
    return o


def main():
    X = [int(t) - 1 for t in sys.argv[1].split(',')]
    Y = [int(t) - 1 for t in sys.argv[2].split(',')]
    v, U, c, q = sys.argv[3:7]
    ident = list(range(len(X)))
    assert word_perm(v, X, Y) == ident, 'theta(v) != 1'
    if '--m' in sys.argv:
        k = sys.argv.index('--m')
        m, W = int(sys.argv[k + 1]), sys.argv[k + 2]
        assert word_perm(W * m, X, Y) == ident, 'theta(W)^m != 1'
        print('theta(W)^%d = 1 checked' % m)
    tq = order(word_perm(q, X, Y))
    ctU = cycle_type(word_perm(U, X, Y))
    bad = [n for n in range(tq) if cycle_type(word_perm(c + q * n, X, Y)) == ctU]
    print('theta(v) = 1; ord(theta(q)) = %d; cycle type of theta(U) = %s' % (tq, ctU))
    print('n in [0,%d) with cycle type of theta(c q^n) equal to it: %s' % (tq, bad))
    if not bad:
        print('SEPARATED (by cycle type in Sym(%d))' % len(X))
        return
    if '--group' not in sys.argv:
        print('NOT SEPARATED BY CYCLE TYPE')
        return
    # enumerate P and decide conjugacy in P by brute force
    gens = [tuple(X), tuple(Y)]
    e = tuple(range(len(X)))
    seen = {e}
    frontier = [e]
    while frontier:
        nf = []
        for g in frontier:
            for h in gens:
                k = tuple(h[j] for j in g)
                if k not in seen:
                    seen.add(k)
                    nf.append(k)
        frontier = nf
        assert len(seen) <= 10 ** 6
    P = list(seen)
    print('|P| =', len(P))
    u = tuple(word_perm(U, X, Y))
    def inv_p(g):
        r = [0] * len(g)
        for i, j in enumerate(g):
            r[j] = i
        return tuple(r)
    # conjugacy class of u in P (right-action convention: u^g = g^-1 u g)
    cls = set()
    for g in P:
        gi = inv_p(g)
        # i -> i^(g^-1 u g): apply gi, then u, then g
        cls.add(tuple(g[u[gi[i]]] for i in range(len(u))))
    hits = [n for n in bad if tuple(word_perm(c + q * n, X, Y)) in cls]
    print('class of theta(U) in P has %d elements; n with theta(c q^n) in it: %s' % (len(cls), hits))
    print('SEPARATED (by conjugacy in P)' if not hits else 'NOT SEPARATED')


if __name__ == '__main__':
    main()
