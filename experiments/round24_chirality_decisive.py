#!/usr/bin/env python3
"""Round 24, chirality track: the decisive automorphism of a "double-torus" class.

For a pair U = (r, s) in which both relators are T(2,n)-type torus words, the hidden
reflections rho_r, rho_s (research-th02 Thm. 1; Lean `mem_stab_of_frozen` for the abstract
mechanism) lie in S^(U).  If they generate (together with -I when -I is a state symmetry)
a group G_U of order 12, G_U is the stabiliser of a Farey triangle Delta_U, and by
Theorem 3.1 of research/round-24-chirality.md (transported by any k with k Delta_0 =
Delta_U) a subgroup H >= G_U equals GL2(Z) iff H contains one (equivalently every)
element g with g Delta_U adjacent to Delta_U.  For such g, S^(U) = GL2(Z) <=> g(U) ~AC U.

This script computes, for each candidate, G_U, Delta_U, the 36 elements g of G_U E G_U
(E = an edge reflection of Delta_U), lifts each g to an automorphism, and prints the
shortest images g(U) (cyclically reduced): each of them is a single presentation V with
"V not AC-equivalent to U  =>  U is a counterexample to the AC conjecture".

    python3 experiments/round24_chirality_decisive.py            # all candidates
    python3 experiments/round24_chirality_decisive.py --self-test
    python3 experiments/round24_chirality_decisive.py --group NAME w1,w2 "a,b,c,d;..."
        # the same analysis with extra (e.g. certified) matrices [[a,b],[c,d]] in S^(U)
    python3 experiments/round24_chirality_decisive.py --scan SEEDFILE
        # classify seeds ('seed NAME w1,w2 ...' lines): double-T(2,n) pairs and the order of
        # the product of their hidden reflections (0 = infinite order)
"""
import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import (torus_type, hidden_reflection, cred, apply, matrix,  # noqa: E402
                                     mmul, minv, closure, D6, inv)
from round24_chirality_t2n_words import lift  # noqa: E402

I2 = ((1, 0), (0, 1))
MI = ((-1, 0), (0, -1))
E1 = ((-1, 2), (0, 1))
DELTA0 = [(1, 0), (1, 1), (2, 1)]
# the 8 signed permutation matrices (automorphisms permuting and inverting x, y: they induce
# isomorphisms of presentation complexes)
SIGNED_PERM = {((a, 0), (0, b)) for a in (1, -1) for b in (1, -1)} | \
    {((0, a), (b, 0)) for a in (1, -1) for b in (1, -1)}

CANDIDATES = [
    ('C4', ('xxxxyXy', 'xyyyxYY')),
    ('R48', ('xxxyXXy', 'xyXYYYXy')),
    ('R107', ('xxxxyXy', 'xyyyyxYYY')),
    ('R137', ('xxxyXXy', 'xyyyyyxYY')),
    ('C3', ('xxyXy', 'xyyyyyxYY')),   # control: S^(C3) = GL2(Z) (certificates)
]


def det(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def act_vec(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def line(v):
    a, b = v
    if a < 0 or (a == 0 and b < 0):
        a, b = -a, -b
    return (a, b)


def cols(a, b):
    return ((a[0], b[0]), (a[1], b[1]))


def is_palindromic_pair(u, v):
    """-I (iota: x->X, y->Y) is a symmetry if each iota(r) is a cyclic conjugate of r^{-1}"""
    iota = ('X', 'Y')
    for r in (u, v):
        a = cred(apply(iota, r))
        b = cred(inv(r))
        if len(a) != len(b) or a not in b + b:
            return False
    return True


def fixed_triangle(G, bound=12):
    """the Farey triangle {a, b, a+b} (as a set of lines) whose line set is G-invariant"""
    vecs = [(a, b) for a in range(0, bound + 1) for b in range(-bound, bound + 1)
            if (a, b) != (0, 0) and line((a, b)) == (a, b)]
    from math import gcd
    vecs = [v for v in vecs if gcd(abs(v[0]), abs(v[1])) == 1]
    found = []
    for i, a in enumerate(vecs):
        for b in vecs[i + 1:]:
            if abs(det(cols(a, b))) != 1:
                continue
            for c in (line((a[0] + b[0], a[1] + b[1])),):
                T = {a, b, c}
                if all({line(act_vec(g, t)) for t in T} == T for g in G):
                    found.append(sorted(T))
    return found


def edge_reflection(a, b):
    """fixes a, negates b (maps the triangle {a, b, a+b} to {a, b, a-b})"""
    K = cols(a, b)
    return mmul(mmul(K, ((1, 0), (0, -1))), minv(K))


def analyse(name, U, verbose=True, extra=()):
    """`extra`: further matrices known to lie in S^(U) (e.g. from certificates)"""
    u, v = U
    refl = []
    for r in U:
        t = torus_type(r)
        if t is None:
            continue
        P, Q, thinv = t
        if Q == 2:
            refl.append(hidden_reflection(P, thinv))
    gens = list(refl) + [tuple(map(tuple, M)) for M in extra]
    pal = is_palindromic_pair(u, v)
    if pal:
        gens.append(MI)
    G = closure(gens)
    out = {'name': name, 'U': U, 'hidden_reflections': refl, 'minus_I_symmetry': pal,
           'order': len(G) if G else None}
    if not G or len(G) != 12:
        if verbose:
            print(name, 'group order', out['order'], '(not 12; skipped)')
        return out
    tri = fixed_triangle(G)
    assert len(tri) == 1, tri
    T = tri[0]
    out['triangle'] = T
    # k with k Delta0 = Delta_U: columns a, b with a + b = c (up to signs)
    a, b, c = T
    k = None
    for sa, sb in product((1, -1), repeat=2):
        A = (sa * a[0], sa * a[1])
        B = (sb * b[0], sb * b[1])
        if line((A[0] + B[0], A[1] + B[1])) == c:
            k = cols(A, B)
            break
    if k is None:   # c = a - b orientation: use (a, c)
        for sa, sc in product((1, -1), repeat=2):
            A = (sa * a[0], sa * a[1])
            C = (sc * c[0], sc * c[1])
            if line((A[0] + C[0], A[1] + C[1])) == b:
                k = cols(A, C)
                break
    assert k is not None and abs(det(k)) == 1
    # k maps the standard triangle {(1,0),(0,1),(1,1)}; compose with the matrix
    # (1,0)->(1,0), (0,1)->(1,1): standard -> Delta0 is S0 = cols((1,0),(1,1))
    S0 = cols((1, 0), (1, 1))
    kk = mmul(k, minv(S0))   # kk Delta0 = Delta_U
    conjD = sorted(mmul(mmul(kk, d), minv(kk)) for d in D6)
    assert conjD == sorted(G), 'G_U is not k D k^-1'
    E = edge_reflection(a, b)
    assert all(abs(x) < 10**6 for row in E for x in row)
    kE1k = mmul(mmul(kk, E1), minv(kk))
    # E and kE1k^-1 lie in the same double coset G E G (adjacent triangles)
    dbl = {mmul(mmul(g1, E), g2) for g1 in G for g2 in G}
    assert kE1k in dbl, 'edge reflection not in the double coset of k E1 k^-1'
    imgs = []
    for g in sorted(dbl):
        phi = lift(g)
        assert matrix(phi) == g
        img = tuple(cred(apply(phi, r)) for r in U)
        imgs.append((sum(map(len, img)), img, g))
    imgs.sort()
    out['decisive'] = imgs[:6]
    out['n_double_coset'] = len(dbl)
    out['signed_permutations_in_double_coset'] = sorted(dbl & SIGNED_PERM)
    if verbose:
        print('%s U=%s hidden reflections %s, extra %s, -I symmetry %s, |G_U| = %d'
              % (name, U, refl, list(extra), pal, len(G)))
        print('   Farey triangle %s; k = %s; |G E G| = %d; signed permutation matrices in G E G: %s'
              % (T, kk, len(dbl), out['signed_permutations_in_double_coset']))
        for L, img, g in imgs[:4]:
            print('   decisive: g = %s  g(U) = %s  (length %d)' % (g, img, L))
    return out


def self_test():
    o = analyse('C4', ('xxxxyXy', 'xyyyxYY'), verbose=False)
    assert o['order'] == 12 and sorted(o['triangle']) == sorted(DELTA0)
    shortest = o['decisive'][0]
    assert shortest[0] <= 17, shortest           # T_y(C4) has length 17
    lens = {L for L, _, _ in o['decisive']}
    assert min(lens) == shortest[0]
    print('self-test passed: C4 triangle', o['triangle'], 'shortest decisive image length', shortest[0])


def mat_order(M):
    P = M
    for k in range(1, 13):
        if P == I2:
            return k
        P = mmul(P, M)
    return 0


def scan(path):
    n = 0
    hits = []
    for line in open(path):
        p = line.split()
        if len(p) < 3 or p[0] != 'seed':
            continue
        n += 1
        name, (a, b) = p[1], p[2].split(',')
        refl, types = [], []
        for r in (a, b):
            t = torus_type(r)
            if t is None:
                types.append('-')
                continue
            P, Q, thinv = t
            types.append('T(%d,%d)' % (P, Q))
            if Q == 2:
                refl.append(hidden_reflection(P, thinv))
        if len(refl) == 2:
            o = mat_order(mmul(refl[0], refl[1]))
            hits.append((name, a, b, types, refl, o))
    print('seeds:', n, ' double-T(2,n) seeds:', len(hits))
    for h in hits:
        print('  %-5s %-10s %-12s %-16s product order %s' % (h[0], h[1], h[2], ','.join(h[3]),
                                                              h[5] if h[5] else 'infinite'))
    return hits


def main(argv):
    if '--self-test' in argv:
        self_test()
        return
    if '--scan' in argv:
        scan(argv[argv.index('--scan') + 1])
        return
    if '--group' in argv:   # --group NAME w1,w2 "a,b,c,d;..." (extra matrices [[a,b],[c,d]])
        i = argv.index('--group')
        name, ws, ms = argv[i + 1], argv[i + 2].split(','), argv[i + 3]
        extra = []
        for q in ms.split(';'):
            a, b, c, d = map(int, q.split(','))
            extra.append(((a, b), (c, d)))
        analyse(name, tuple(ws), extra=extra)
        return
    for name, U in CANDIDATES:
        analyse(name, U)


if __name__ == '__main__':
    main(sys.argv[1:])
