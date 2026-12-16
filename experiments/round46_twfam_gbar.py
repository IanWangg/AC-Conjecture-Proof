#!/usr/bin/env python3
"""Round 46 twfam: an independent toolkit for Gbar = <a | a^5> * <b | b^2> (written from scratch this round).

Elements are reduced syllable lists of ints: 0 = b, e in 1..4 = a^e.  rho(x) = a, rho(y) = b (rho = rho-bar of the
reports).  Translation length on the Bass-Serre tree: ||g|| = number of syllables of the cyclic normal form if that
form has >= 2 syllables (then it alternates a^e, b and has even length), 0 otherwise (elliptic).

Also: Christoffel bases of Z^2 vectors, inverse automorphisms of F2 (words over x, X, y, Y), Dehn twists.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ab

# ----------------------------------------------------------------------------- Gbar arithmetic
def push(st, s):
    if s == 0:
        if st and st[-1] == 0:
            st.pop()
        else:
            st.append(0)
    else:
        if st and st[-1] != 0:
            e = (st[-1] + s) % 5
            if e:
                st[-1] = e
            else:
                st.pop()
        else:
            st.append(s)


def mul(*gs):
    st = []
    for g in gs:
        for s in g:
            push(st, s)
    return st


def ginv(g):
    return [0 if s == 0 else 5 - s for s in reversed(g)]


def gpow(g, n):
    if n < 0:
        g, n = ginv(g), -n
    st = []
    for _ in range(n):
        for s in g:
            push(st, s)
    return st


IMG = {'x': [1], 'X': [4], 'y': [0], 'Y': [0]}


def rho(w):
    st = []
    for c in w:
        push(st, IMG[c][0])
    return st


def evalw(w, G, H):
    """w(G, H) in Gbar for a word w over x, X, y, Y"""
    Gi, Hi = ginv(G), ginv(H)
    m = {'x': G, 'X': Gi, 'y': H, 'Y': Hi}
    st = []
    for c in w:
        for s in m[c]:
            push(st, s)
    return st


def cycred(g):
    """(conjugator-free) cyclic reduction: returns the cyclically reduced core as a list"""
    i, j = 0, len(g) - 1
    core = list(g)
    while len(core) >= 2 and ((core[0] == 0) == (core[-1] == 0)):
        if core[0] == 0:            # b ... b
            core = core[1:-1]
        else:
            e = (core[0] + core[-1]) % 5
            mid = core[1:-1]
            core = ([e] if e else []) + mid
            # re-normalise (mid starts with b if core[0] was a; fine) -- merge if needed
            st = []
            for s in core:
                push(st, s)
            core = st
    return core


def tlen(g):
    c = cycred(g)
    return len(c) if len(c) >= 2 else 0


def necklace(g):
    """a-exponents of the cyclic normal form (None if elliptic), least rotation"""
    c = cycred(g)
    if len(c) < 2:
        return None
    ex = tuple(s for s in c if s != 0)
    return min(ex[i:] + ex[:i] for i in range(len(ex)))


def conj_eq(g, h):
    """g ~ h in Gbar (loxodromic case: equal necklaces; elliptic: compare conjugacy classes of a^e / b / 1)"""
    cg, ch = cycred(g), cycred(h)
    if len(cg) >= 2 or len(ch) >= 2:
        if len(cg) != len(ch):
            return False
        a = tuple(cg); b = tuple(ch)
        n = len(a)
        return any(a[i:] + a[:i] == b for i in range(n))
    return tuple(cg) == tuple(ch)


# ----------------------------------------------------------------------------- F2: Christoffel bases
def christoffel_pair(m, n):
    """m, n >= 0 coprime, (m, n) != (0, 0): returns (c, d) with c a primitive word with ab = (m, n) and (c, d) a basis
    of F2.  Lower Christoffel words, c(mediant) = c(U) c(L) (slope = #x / #y)."""
    if (m, n) == (1, 0):
        return 'x', 'y'
    if (m, n) == (0, 1):
        return 'y', 'x'
    L, U = ((0, 1), 'y'), ((1, 0), 'x')
    while True:
        med = (L[0][0] + U[0][0], L[0][1] + U[0][1])
        wmed = U[1] + L[1]
        if med == (m, n):
            return wmed, L[1]          # (c(U) c(L), c(L)) is a basis
        # compare m/n with med
        if m * med[1] > med[0] * n:     # m/n > med -> go right (L := med)
            L = (med, wmed)
        else:
            U = (med, wmed)


def signed(w, sm, sn):
    t = {'x': 'x' if sm > 0 else 'X', 'X': 'X' if sm > 0 else 'x', 'y': 'y' if sn > 0 else 'Y', 'Y': 'Y' if sn > 0 else 'y'}
    return ''.join(t[c] for c in w)


def prim_basis(u):
    """basis (gam, dlt) of F2 with ab(gam) = u (u primitive, any signs)"""
    m, n = u
    c, d = christoffel_pair(abs(m), abs(n))
    sm = -1 if m < 0 else 1
    sn = -1 if n < 0 else 1
    return signed(c, sm, sn), signed(d, sm, sn)


def inverse_aut(phi):
    """inverse of the automorphism phi = (phi(x), phi(y)) by Nielsen reduction of the pair (words over x,y).
    Returns (psi(x), psi(y)) with phi o psi = id."""
    # track pairs (U, V) = (phi(A), phi(B)) with A, B words in x,y; reduce |U| + |V| by Nielsen moves until (U,V) is a
    # signed permutation of (x, y)
    U, V = phi
    A, B = 'x', 'y'
    for _ in range(100000):
        if sorted([U.lower(), V.lower()]) == ['x', 'y'] and len(U) == 1 and len(V) == 1:
            break
        best = None
        for (nu, nv, na, nb) in (
                (red(U + V), V, red(A + B), B), (red(U + inv(V)), V, red(A + inv(B)), B),
                (red(V + U), V, red(B + A), B), (red(inv(V) + U), V, red(inv(B) + A), B),
                (U, red(V + U), A, red(B + A)), (U, red(V + inv(U)), A, red(B + inv(A))),
                (U, red(U + V), A, red(A + B)), (U, red(inv(U) + V), A, red(inv(A) + B))):
            if len(nu) + len(nv) < len(U) + len(V):
                if best is None or len(nu) + len(nv) < len(best[0]) + len(best[1]):
                    best = (nu, nv, na, nb)
        if best is None:
            raise RuntimeError('Nielsen reduction stuck: %r' % ((U, V),))
        U, V, A, B = best
    # now phi(A) = U, phi(B) = V with {U, V} = {x^{+-1}, y^{+-1}}
    res = {}
    for W, C in ((U, A), (V, B)):
        if W in ('x', 'y'):
            res[W] = C
        else:
            res[W.lower()] = inv(C)
    return res['x'], res['y']


def check_inverse(phi, psi):
    return apply(phi, psi[0]) == 'x' and apply(phi, psi[1]) == 'y'


C5 = 'YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx'

if __name__ == '__main__':
    import random
    rng = random.Random(46)
    # self-tests
    for _ in range(300):
        w = ''.join(rng.choice('xXyY') for _ in range(rng.randint(1, 40)))
        g = rho(w)
        assert mul(g, ginv(g)) == []
        assert tlen(g) == tlen(rho(cred(w)))
    for m in range(0, 30):
        for n in range(0, 30):
            from math import gcd
            if gcd(m, n) != 1:
                continue
            for sm in (1, -1):
                for sn in (1, -1):
                    u = (sm * m, sn * n)
                    c, d = prim_basis(u)
                    assert ab(c) == u, (u, c)
                    psi = inverse_aut((c, d))
                    assert check_inverse((c, d), psi), (u, c, d, psi)
    print('gbar self-tests OK; |rho(c5)| =', tlen(rho(C5)), 'necklace', necklace(rho(C5)))
