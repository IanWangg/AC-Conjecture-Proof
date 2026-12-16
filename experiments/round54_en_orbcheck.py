#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §3.2): line checker for ORBITAL-COUNT separations, for pairs whose images have
equal cycle types (e.g. the Galois-conjugate classes 10A / 10B of J1 in its action on 266 points).
Input: header 'W s ...', then lines '  t orb K a b k' (a, b = 0-based images of 0..K-1, k >= 1 a power).
Checks: W(a, b) = id (so x -> a, y -> b is a homomorphism G_W -> H = <a, b> <= S_K); computes the orbitals of H (orbits of
H on ordered pairs = connected components under (i, j) -> (a i, a j), (b i, b j)); for g in H and an orbital D the number
c_D(g) = #{i : (i, g(i)) in D} is constant on H-conjugacy classes (h maps the pairs (i, g i) to (h i, (h g h^-1)(h i)), and D
is H-invariant).  If t = c s^e c^-1 n (n in <<W>>, e = +-1), then t(a, b)^k is H-conjugate to s(a, b)^(ek); so if the vector
(c_D(t^k))_D differs from both (c_D(s^k))_D and (c_D(s^-k))_D, t is conjugate to neither s nor s^-1 in G_W.
Mode 'orb2' (lines '  t orb2 K a b k'): the same with the action of H on ORDERED PAIRS of distinct points (needed when H is
2-transitive, e.g. Sz(8) on 65 points): the checker computes H = <a, b> by closure, a transversal of H on ordered pairs and the
stabiliser of (0, 1), hence a canonical form of the H-orbit of any 4-tuple (i, j, k, l), and compares the multisets
{orbit of (i, j, g i, g j) : i != j} for g = t^k, s^k, s^-k (a class function of g by the same argument).
Permutations act on the right (x y = first x, then y), as in round52_en_permcheck.py; the class-function argument only uses
that ev(t) is H-conjugate to ev(s)^(+-1) when t ~ s^(+-1) in G_W (ev is an anti-homomorphism with W in its kernel).
usage: round54_en_orbcheck.py CERTFILE [CERTFILE ...]    (exit 1 on any failure)"""
from collections import Counter
import sys
def compose(p, q): return tuple(q[i] for i in p)
def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def ev(w, a, b):
    A, B = inverse(a), inverse(b); r = tuple(range(len(a)))
    for c in w: r = compose(r, {'x': a, 'X': A, 'y': b, 'Y': B}[c])
    return r
def power(g, k):
    r = tuple(range(len(g)))
    for _ in range(k): r = compose(r, g)
    return r
def orbitals(gens, K):
    lab = [-1] * (K * K); n = 0
    for st in range(K * K):
        if lab[st] >= 0: continue
        lab[st] = n; stack = [st]
        while stack:
            v = stack.pop(); i, j = divmod(v, K)
            for g in gens:
                u = g[i] * K + g[j]
                if lab[u] < 0: lab[u] = n; stack.append(u)
        n += 1
    return lab, n
def counts(g, lab, n, K):
    c = [0] * n
    for i in range(K): c[lab[i * K + g[i]]] += 1
    return tuple(c)
def closure(gens, K, cap=2000000):
    idp = tuple(range(K)); G = {idp}; fr = [idp]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                u = compose(g, h)
                if u not in G:
                    G.add(u); nf.append(u)
        if len(G) > cap: raise ValueError('group too large')
        fr = nf
    return list(G)
def pair_counts(gs, G, K):
    stab = [g for g in G if g[0] == 0 and g[1] == 1]
    T = {}
    for g in G:
        gi = inverse(g)
        T.setdefault((gi[0], gi[1]), g)          # g maps gi[0] -> 0, gi[1] -> 1
    assert len(T) == K * (K - 1), 'H is not 2-transitive: use mode orb'
    def canon(i, j, k, l):
        h = T[(i, j)]; k2, l2 = h[k], h[l]
        return min((sg[k2], sg[l2]) for sg in stab)
    return [Counter(canon(i, j, g[i], g[j]) for i in range(K) for j in range(K) if i != j) for g in gs]
ok = bad = 0
for fn in sys.argv[1:]:
    W = s = None
    for line in open(fn):
        f = line.split()
        if not f or line.startswith('#'): continue
        if not line.startswith(' '): W, s = f[0], f[1]; continue
        if f[1] not in ('orb', 'orb2'): continue
        t, K, k = f[0], int(f[2]), int(f[5])
        a = tuple(int(v) for v in f[3].split(',')); b = tuple(int(v) for v in f[4].split(','))
        good = k >= 1 and len(a) == K == len(b) and sorted(a) == list(range(K)) and sorted(b) == list(range(K))
        good = good and ev(W, a, b) == tuple(range(K))
        if good and f[1] == 'orb':
            lab, n = orbitals([a, b], K)
            T, S = power(ev(t, a, b), k), power(ev(s, a, b), k)
            ct, cs, csi = counts(T, lab, n, K), counts(S, lab, n, K), counts(inverse(S), lab, n, K)
            good = ct != cs and ct != csi
            print('%s %s %s K=%d k=%d orbitals=%d c(t^k)=%s c(s^k)=%s c(s^-k)=%s' % ('OK' if good else 'FAIL', W, t, K, k, n, ct, cs, csi))
        elif good:
            G = closure([a, b], K)
            T, S = power(ev(t, a, b), k), power(ev(s, a, b), k)
            ct, cs, csi = pair_counts([T, S, inverse(S)], G, K)
            good = ct != cs and ct != csi
            print('%s %s %s K=%d k=%d |H|=%d pair-orbitals hit by t^k, s^k, s^-k: %d %d %d, multisets differ: %s %s' % (
                'OK' if good else 'FAIL', W, t, K, k, len(G), len(ct), len(cs), len(csi), ct != cs, ct != csi))
        else:
            print('FAIL (not a homomorphism or bad data)', W, t)
        ok += good; bad += (not good)
print('orbital certificates verified %d, failed %d' % (ok, bad))
sys.exit(1 if bad else 0)
