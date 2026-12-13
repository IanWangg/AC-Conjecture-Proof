#!/usr/bin/env python3
"""Round 28 (deligne): exact checks of Theorem G and first-order (F_p[eps]/eps^2) deformations.

Independent implementation (shares no code with round27_verlinde_*).  Hopf algebras over
F_p in Vec are given by structure tensors with the conventions
    mu[c,a,b] : e_a e_b = sum_c mu[c,a,b] e_c        De[b,c,a] : Delta(e_a) = sum De[b,c,a] e_b (x) e_c
    S[b,a]    : S(e_a) = sum_b S[b,a] e_b            eta[c], ep[a], Lam[c], lam[a].
Every tensor is a "dual" pair (X0, X1) over R = F_p[eps]/eps^2, so the same code evaluates
Z_H(P) over R for first-order deformations H = H0 + eps H1.

Part A (Theorem G, exact over F_p):
  * phi_P := lam^{(x)n} o W_P  equals  Z_H(P) * lam^{(x)n}  for every P presenting the trivial group;
  * dim H = eps(Lam) lam(1)  (mod p);   the Frobenius identity  sum lam(h S(Lam_1)) Lam_2 = h;
  * Z(P o Q) = Z(P) Z(Q) when P presents the trivial group (Q arbitrary).
Part B (first-order deformations): the full space of first-order deformations of
(mu, eta, Delta, eps, S, Lam, lam) satisfying every unimodular-cocommutative-Hopf axiom over R,
and the eps-part Z_1(P) of Z_H(P) on every basis deformation.

Usage: python3 -B round28_deligne_hopfcheck.py OUT.txt [--quick]
"""
import sys
import time
import itertools
import numpy as np

# ------------------------------------------------------------------ dual tensors


class D:
    """Dual tensor X0 + eps X1 over F_p; X1 may carry a leading batch axis."""

    def __init__(self, x0, x1=None, batched=False):
        self.x0 = np.asarray(x0, dtype=np.int64)
        self.x1 = None if x1 is None else np.asarray(x1, dtype=np.int64)
        self.batched = batched and x1 is not None


P_MOD = None


def de(spec, *ops):
    """Dual einsum mod P_MOD.  Batch axis 'K' is inserted automatically for eps-parts."""
    p = P_MOD
    ins, out = spec.split('->')
    subs = ins.split(',')
    r0 = np.einsum(spec, *[o.x0 for o in ops], optimize=True) % p
    r1 = None
    batched = any(o.batched for o in ops)
    for k, o in enumerate(ops):
        if o.x1 is None:
            continue
        s = list(subs)
        if o.batched:
            s[k] = 'K' + s[k]
        sp = ','.join(s) + '->' + ('K' + out if batched else out)
        args = [ops[j].x0 if j != k else o.x1 for j in range(len(ops))]
        term = np.einsum(sp, *args, optimize=True) % p
        if batched and not o.batched:
            term = np.broadcast_to(term, (BATCH,) + term.shape)
        r1 = term if r1 is None else (r1 + term) % p
    return D(r0, r1, batched)


BATCH = 0


def dsub(A, B):
    p = P_MOD
    x0 = (A.x0 - B.x0) % p
    if A.x1 is None and B.x1 is None:
        return D(x0)
    a1 = A.x1 if A.x1 is not None else 0
    b1 = B.x1 if B.x1 is not None else 0
    batched = A.batched or B.batched
    x1 = (np.asarray(a1) - np.asarray(b1)) % p
    if batched and x1.ndim == x0.ndim:
        x1 = np.broadcast_to(x1, (BATCH,) + x1.shape)
    return D(x0, x1, batched)


def const(x):
    return D(np.asarray(x, dtype=np.int64) % P_MOD)


# ------------------------------------------------------------------ Hopf algebras


class Hopf:
    FIELDS = ['mu', 'eta', 'De', 'ep', 'S', 'Lam', 'lam']

    def __init__(self, p, name, **kw):
        self.p, self.name = p, name
        for f in self.FIELDS:
            v = kw[f]
            setattr(self, f, v if isinstance(v, D) else D(np.asarray(v, dtype=np.int64) % p))
        self.d = self.mu.x0.shape[0]

    def zeroth(self):
        return Hopf(self.p, self.name, **{f: D(getattr(self, f).x0) for f in self.FIELDS})


def axioms(H):
    """Return list of (name, residual dual tensor) for all axioms."""
    d = H.d
    I = const(np.eye(d, dtype=np.int64))
    mu, eta, De, ep, S, Lam, lam = H.mu, H.eta, H.De, H.ep, H.S, H.Lam, H.lam
    res = []
    res.append(('assoc', dsub(de('oxc,xab->oabc', mu, mu), de('oay,ybc->oabc', mu, mu))))
    res.append(('unitL', dsub(de('oua,u->oa', mu, eta), I)))
    res.append(('unitR', dsub(de('oau,u->oa', mu, eta), I)))
    res.append(('coassoc', dsub(de('pqx,xca->pqca', De, De), de('pya,qcy->pqca', De, De))))
    res.append(('counitL', dsub(de('b,bca->ca', ep, De), I)))
    res.append(('counitR', dsub(de('c,bca->ba', ep, De), I)))
    res.append(('bialg', dsub(de('pqc,cab->pqab', De, mu),
                              de('uva,wzb,puw,qvz->pqab', De, De, mu, mu))))
    res.append(('ep_mu', dsub(de('c,cab->ab', ep, mu), de('a,b->ab', ep, ep))))
    res.append(('De_eta', dsub(de('pqc,c->pq', De, eta), de('p,q->pq', eta, eta))))
    res.append(('ep_eta', dsub(de('c,c->', ep, eta), const(1))))
    res.append(('antipodeL', dsub(de('bca,xb,oxc->oa', De, S, mu), de('o,a->oa', eta, ep))))
    res.append(('antipodeR', dsub(de('bca,xc,obx->oa', De, S, mu), de('o,a->oa', eta, ep))))
    res.append(('cocomm', dsub(De, D(De.x0.transpose(1, 0, 2),
                                     None if De.x1 is None else
                                     (De.x1.transpose(0, 2, 1, 3) if De.batched else De.x1.transpose(1, 0, 2)),
                                     De.batched))))
    res.append(('LamL', dsub(de('oua,u->oa', mu, Lam), de('o,a->oa', Lam, ep))))
    res.append(('LamR', dsub(de('oau,u->oa', mu, Lam), de('o,a->oa', Lam, ep))))
    res.append(('lamL', dsub(de('bca,c->ba', De, lam), de('b,a->ba', eta, lam))))
    res.append(('lamR', dsub(de('bca,b->ca', De, lam), de('c,a->ca', eta, lam))))
    res.append(('lamLam', dsub(de('c,c->', lam, Lam), const(1))))
    return res


def word_functional(H, word, n):
    """A_w[b_1..b_n] = lam( w_H(e_b1 (x) ... (x) e_bn) )."""
    letters = 'abcdefgh'[:n]
    U = H.eta
    for i in range(n):
        U = de(('O' + letters[:i]) + ',' + letters[i] + '->O' + letters[:i + 1], U, H.ep)
    Sm1 = H.S
    for (i, s) in word:
        # U_new[O, .. b_i ..] = sum De[P, Q, b_i] U[Y, .. P ..] (S^s)[R, Q] mu[O, Y, R]
        bi = letters[i]
        src = 'Y' + letters.replace(bi, 'P')
        if s == 1:
            spec = f"PQ{bi},{src},OYQ->O{letters}"
            U = de(spec, H.De, U, H.mu)
        else:
            spec = f"PQ{bi},{src},RQ,OYR->O{letters}"
            U = de(spec, H.De, U, Sm1, H.mu)
    return de('O,O' + letters + '->' + letters, H.lam, U)


def phi_and_Z(H, P):
    n, rels = P
    m = len(rels)
    A = [word_functional(H, w, n) for w in rels]
    if n == 1:
        # phi[b] = sum_{c_1..c_m} D^(m)[c; b] prod A_j[c_j]
        if m == 1:
            phi = A[0]
        else:
            raise NotImplementedError
    elif n == 2 and m == 2:
        phi = de('ijb,klc,ik,jl->bc', H.De, H.De, A[0], A[1])
    elif n == 3 and m == 3:
        D3 = de('ixb,jkx->ijkb', H.De, H.De)
        phi = de('ijka,lmnb,pqrc,ilp,jmq,knr->abc', D3, D3, D3, A[0], A[1], A[2])
    else:
        raise NotImplementedError((n, m))
    letters = 'abc'[:n]
    Z = phi
    for i in range(n):
        Z = de(letters[i:] + ',' + letters[i] + '->' + letters[i + 1:], Z, H.Lam)
    return phi, Z


def lam_power(H, n):
    letters = 'abc'[:n]
    T = H.lam
    for i in range(1, n):
        T = de(letters[:i] + ',' + letters[i] + '->' + letters[:i + 1], T, H.lam)
    return T

# ------------------------------------------------------------------ presentations


def parse(w):
    return [('xyz'.index(ch.lower()), 1 if ch.islower() else -1) for ch in w]


TRIV = {'std': ('x', 'y'), 'AK2': ('xxYYY', 'xyxYXY'), 'AK3': ('xxxYYYY', 'xyxYXY'),
        'AK3inv': ('yyyyXXX', 'xyxYXY'), 'P1': ('XyyxYYY', 'xYXXyxx'), 'P2': ('XyyxYYY', 'xyXXyxx'),
        'C4': ('xxxxyXy', 'xyyyxYY'), 'U17': ('xxxyXYXy', 'xyyyyxYYY'), 'U18a': ('xxxyXXy', 'xyyyyyyxYYY'),
        'R325': ('xxyXYXy', 'xyXyyXYYY'), 'V20a_dummy_swap': ('y', 'x')}
CTRL = {'Z2xZ': ('xx', 'xyXY'), 'Q8': ('xyxY', 'yxyX'), 'Z3*Z2': ('xxx', 'yy'),
        'SL23': ('xyxyXXX', 'xxxYYY'), 'free_x': ('x', 'x'), 'Z^2': ('xyXY', 'xyXY'),
        'Z5xZ': ('xxxxx', 'xyXY'), 'Z4xZ': ('xxxx', 'xyXY')}


def pres(rels):
    return (max(max(i for i, _ in parse(w)) for w in rels) + 1 if rels else 0, [parse(w) for w in rels])


def pres2(rels):
    return (2, [parse(w) for w in rels])


def substitute(P, Q):
    """(P o Q)_j = r_j(s_1, ..., s_n)."""
    n, rels = P
    _, subs = Q
    out = []
    for w in rels:
        nw = []
        for (i, s) in w:
            piece = subs[i] if s == 1 else [(k, -e) for (k, e) in reversed(subs[i])]
            nw.extend(piece)
        # free reduction
        red = []
        for l in nw:
            if red and red[-1][0] == l[0] and red[-1][1] == -l[1]:
                red.pop()
            else:
                red.append(l)
        out.append(red)
    return (n, out)


# ------------------------------------------------------------------ constructions over F_p

def solve_mod(A, b, p):
    """One solution of A x = b mod p (A: m x n), or None."""
    M = np.concatenate([A % p, (b % p).reshape(-1, 1)], axis=1).astype(np.int64)
    m, n1 = M.shape
    piv = []
    r = 0
    for c in range(n1 - 1):
        rows = np.nonzero(M[r:, c])[0]
        if len(rows) == 0:
            continue
        k = r + rows[0]
        M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        others = np.nonzero(M[:, c])[0]
        others = others[others != r]
        M[others] = (M[others] - np.outer(M[others, c], M[r])) % p
        piv.append(c)
        r += 1
        if r == m:
            break
    if any(M[r:, -1] % p):
        return None
    x = np.zeros(n1 - 1, dtype=np.int64)
    for i, c in enumerate(piv):
        x[c] = M[i, -1]
    return x


def find_integrals(p, mu, eta, De, ep):
    """Solve for two-sided Lam (in H) and lam (on H) with lam(Lam)=1 (unique up to scalar)."""
    d = mu.shape[0]
    # Lam: mu(Lam x a) = Lam ep(a) and mu(a x Lam) = Lam ep(a): linear in Lam
    rows = []
    for o in range(d):
        for a in range(d):
            r1 = mu[o, :, a].copy(); r1[o] = (r1[o] - ep[a]) % p
            r2 = mu[o, a, :].copy(); r2[o] = (r2[o] - ep[a]) % p
            rows += [r1, r2]
    A = np.array(rows) % p
    NL = nullspace_mod(A, p)
    rows = []
    for b in range(d):
        for a in range(d):
            r1 = De[b, :, a].copy(); r1[a] = (r1[a] - eta[b]) % p
            r2 = De[:, b, a].copy(); r2[a] = (r2[a] - eta[b]) % p
            rows += [r1, r2]
    Nl = nullspace_mod(np.array(rows) % p, p)
    if len(NL) != 1 or len(Nl) != 1:
        return None, None, (len(NL), len(Nl))
    Lam, lam = NL[0], Nl[0]
    s = int(lam @ Lam) % p
    if s == 0:
        return None, None, (1, 1, 'lam(Lam)=0')
    lam = (lam * pow(s, -1, p)) % p
    return Lam, lam, None


def nullspace_mod(A, p):
    A = np.array(A, dtype=np.int64) % p
    m, n = A.shape
    M = A.copy()
    piv = []
    r = 0
    for c in range(n):
        if r == m:
            break
        rows = np.nonzero(M[r:, c])[0]
        if len(rows) == 0:
            continue
        k = r + rows[0]
        M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        others = np.nonzero(M[:, c])[0]
        others = others[others != r]
        if len(others):
            M[others] = (M[others] - np.outer(M[others, c], M[r])) % p
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-M[i, f]) % p
        basis.append(v)
    return basis


def make_hopf(p, name, mu, eta, De, ep, S):
    Lam, lam, err = find_integrals(p, mu, eta, De, ep)
    if err is not None:
        return None, err
    return Hopf(p, name, mu=mu, eta=eta, De=De, ep=ep, S=S, Lam=Lam, lam=lam), None


def binom_mod(n, k, p):
    from math import comb
    return comb(n, k) % p if 0 <= k <= n else 0


def truncated_poly(p, N=None):
    """u(F_p x) = F_p[x]/(x^p), x primitive; basis x^k.  (N = p.)"""
    N = p if N is None else N
    d = N
    mu = np.zeros((d, d, d), np.int64); De = np.zeros((d, d, d), np.int64); S = np.zeros((d, d), np.int64)
    for a in range(d):
        for b in range(d):
            if a + b < d:
                mu[a + b, a, b] = 1
        for j in range(a + 1):
            De[j, a - j, a] = binom_mod(a, j, p)
        S[a, a] = (-1) ** a % p
    eta = np.zeros(d, np.int64); eta[0] = 1
    ep = np.zeros(d, np.int64); ep[0] = 1
    return make_hopf(p, f"F{p}[x]/x^{N} (x primitive)", mu, eta, De, ep, S)


def divided_powers(p, N):
    """Dist(G_a,r) truncated: basis x^(k) (k<N=p^r), x^(a)x^(b)=C(a+b,a)x^(a+b), Delta x^(k)=sum x^(j)(x)x^(k-j)."""
    d = N
    mu = np.zeros((d, d, d), np.int64); De = np.zeros((d, d, d), np.int64); S = np.zeros((d, d), np.int64)
    for a in range(d):
        for b in range(d):
            if a + b < d:
                mu[a + b, a, b] = binom_mod(a + b, a, p)
        for j in range(a + 1):
            De[j, a - j, a] = 1
        S[a, a] = (-1) ** a % p
    eta = np.zeros(d, np.int64); eta[0] = 1
    ep = np.zeros(d, np.int64); ep[0] = 1
    return make_hopf(p, f"Dist(G_a)_<{N} char {p} (divided powers)", mu, eta, De, ep, S)


def tensor_hopf(H1, H2, name):
    p = H1.p
    d1, d2 = H1.d, H2.d
    A, B = H1.zeroth(), H2.zeroth()
    mu = np.einsum('cab,zxy->czaxby', A.mu.x0, B.mu.x0).reshape(d1 * d2, d1 * d2, d1 * d2) % p
    De = np.einsum('bca,yzx->bycza x'.replace(' ', ''), A.De.x0, B.De.x0).reshape(d1 * d2, d1 * d2, d1 * d2) % p
    S = np.einsum('ba,yx->byax', A.S.x0, B.S.x0).reshape(d1 * d2, d1 * d2) % p
    eta = np.einsum('a,b->ab', A.eta.x0, B.eta.x0).reshape(-1) % p
    ep = np.einsum('a,b->ab', A.ep.x0, B.ep.x0).reshape(-1) % p
    return make_hopf(p, name, mu, eta, De, ep, S)


def smash_truncated_cyclic(p, m):
    """F_p[x]/(x^p) # F_p[Z/m], g x g^-1 = z x, z of order m in F_p^*; basis x^a g^k."""
    z = None
    for c in range(2, p):
        if pow(c, m, p) == 1 and all(pow(c, j, p) != 1 for j in range(1, m)):
            z = c
            break
    if m == 1:
        z = 1
    assert z is not None
    d = p * m
    idx = lambda a, k: a * m + k
    mu = np.zeros((d, d, d), np.int64); De = np.zeros((d, d, d), np.int64); S = np.zeros((d, d), np.int64)
    for a in range(p):
        for k in range(m):
            for b in range(p):
                for l in range(m):
                    if a + b < p:
                        # x^a g^k x^b g^l = z^{kb} x^{a+b} g^{k+l}
                        mu[idx(a + b, (k + l) % m), idx(a, k), idx(b, l)] = pow(z, k * b, p)
            # Delta(x^a g^k) = sum C(a,j) x^j g^k (x) x^{a-j} g^k
            for j in range(a + 1):
                De[idx(j, k), idx(a - j, k), idx(a, k)] = binom_mod(a, j, p)
            # S(x^a g^k) = g^{-k} (-x)^a = (-1)^a z^{-k a} x^a g^{-k}
            S[idx(a, (-k) % m), idx(a, k)] = ((-1) ** a * pow(z, (-k * a) % (p - 1), p)) % p
    eta = np.zeros(d, np.int64); eta[idx(0, 0)] = 1
    ep = np.zeros(d, np.int64)
    for k in range(m):
        ep[idx(0, k)] = 1
    return make_hopf(p, f"F{p}[x]/x^{p} # F{p}[Z/{m}]", mu, eta, De, ep, S)


def group_algebra(p, elements, mul, inv, e, name):
    d = len(elements)
    pos = {g: i for i, g in enumerate(elements)}
    mu = np.zeros((d, d, d), np.int64); De = np.zeros((d, d, d), np.int64); S = np.zeros((d, d), np.int64)
    for a, ga in enumerate(elements):
        De[a, a, a] = 1
        S[pos[inv(ga)], a] = 1
        for b, gb in enumerate(elements):
            mu[pos[mul(ga, gb)], a, b] = 1
    eta = np.zeros(d, np.int64); eta[pos[e]] = 1
    ep = np.ones(d, np.int64)
    return make_hopf(p, name, mu, eta, De, ep, S)


def heisenberg_char2():
    """u(heis) over F_2: x,y,z primitive, [x,y]=z central, x^[2]=y^[2]=z^[2]=0. PBW basis x^a y^b z^c."""
    p = 2
    basis = [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]
    pos = {v: i for i, v in enumerate(basis)}
    d = 8

    def mono_mul(m1, m2):
        # (x^a1 y^b1 z^c1)(x^a2 y^b2 z^c2); move x^a2 past y^b1: y x = x y + z (char 2: xy - yx = z => yx = xy - z = xy + z)
        a1, b1, c1 = m1
        a2, b2, c2 = m2
        out = {}
        # y^b1 x^a2 = x^a2 y^b1 + [b1 a2] z
        terms = [((a2, b1), 0)]
        if b1 == 1 and a2 == 1:
            terms.append(((0, 0), 1))   # extra z, with x^0 y^0
        for (aa, bb), extra_z in terms:
            a, b, c = a1 + aa, bb + b2, c1 + c2 + extra_z
            if a >= 2 or b >= 2 or c >= 2:
                continue
            out[(a, b, c)] = (out.get((a, b, c), 0) + 1) % 2
        return out
    mu = np.zeros((d, d, d), np.int64)
    for m1 in basis:
        for m2 in basis:
            for m3, c in mono_mul(m1, m2).items():
                mu[pos[m3], pos[m1], pos[m2]] = c % 2
    De = np.zeros((d, d, d), np.int64)
    for (a, b, c) in basis:
        for a1 in range(a + 1):
            for b1 in range(b + 1):
                for c1 in range(c + 1):
                    De[pos[(a1, b1, c1)], pos[(a - a1, b - b1, c - c1)], pos[(a, b, c)]] = 1
    # antipode: anti-automorphism with S(v) = -v = v (char 2): S(x^a y^b z^c) = z^c y^b x^a
    S = np.zeros((d, d), np.int64)
    for (a, b, c) in basis:
        # z^c y^b x^a = z^c (x^a y^b + [ab] z)
        terms = {(a, b, c): 1}
        if a == 1 and b == 1:
            if c == 0:
                terms[(0, 0, 1)] = 1
        for m3, cc in terms.items():
            S[pos[m3], pos[(a, b, c)]] = (S[pos[m3], pos[(a, b, c)]] + cc) % 2
    eta = np.zeros(d, np.int64); eta[pos[(0, 0, 0)]] = 1
    ep = np.zeros(d, np.int64); ep[pos[(0, 0, 0)]] = 1
    return make_hopf(p, "u(heis_3) char 2", mu, eta, De, ep, S)


# ------------------------------------------------------------------ checks

def check_axioms0(H):
    bad = []
    for name, R in axioms(H):
        if np.any(R.x0 % H.p):
            bad.append(name)
    return bad


def frobenius_identity(H):
    """sum_{(Lam)} lam(h S(Lam_1)) Lam_2 = h for every basis vector h (exact over F_p)."""
    T = np.einsum('bca,a->bc', H.De.x0, H.Lam.x0) % H.p           # Delta(Lam) = sum T[b,c] e_b (x) e_c
    SL = np.einsum('xb,bc->xc', H.S.x0, T) % H.p                  # (S (x) id) Delta(Lam)
    M = np.einsum('yhx,y->hx', H.mu.x0, H.lam.x0) % H.p           # M[h,x] = lam(e_h e_x)
    out = np.einsum('hx,xc->ch', M, SL) % H.p
    return bool(np.all(out == np.eye(H.d, dtype=np.int64)))


def theoremG_checks(H, log, quick=False):
    p = H.p
    lam2 = lam_power(H, 2).x0
    dim_ok = (H.d % p) == (int(H.ep.x0 @ H.Lam.x0) * int(H.lam.x0 @ H.eta.x0)) % p
    log(f"  dim H = {H.d} = {H.d % p} mod p;  eps(Lam) = {int(H.ep.x0 @ H.Lam.x0) % p}, lam(1) = "
        f"{int(H.lam.x0 @ H.eta.x0) % p};  dim = eps(Lam)lam(1): {dim_ok};  Frobenius identity: {frobenius_identity(H)}")
    vals = {}
    for nm, rels in list(TRIV.items()) + list(CTRL.items()):
        P = pres2(rels)
        phi, Z = phi_and_Z(H, P)
        z = int(Z.x0) % p
        prop = bool(np.all((phi.x0 - z * lam2) % p == 0))
        vals[nm] = (z, prop)
    triv_ok = all(vals[k][1] and vals[k][0] == 1 for k in TRIV)
    log("  trivial-group presentations: phi_P == 1*lam^2 for all: " + str(triv_ok))
    log("  controls (Z, phi_P proportional to lam^2?): " +
        ", ".join(f"{k}:({vals[k][0]},{'Y' if vals[k][1] else 'N'})" for k in CTRL))
    # multiplicativity
    pairs = [('AK3', 'AK2'), ('AK2', 'Q8'), ('C4', 'Z2xZ'), ('P1', 'SL23')] if not quick else [('AK3', 'AK2'), ('AK2', 'Q8')]
    mres = []
    for a, b in pairs:
        A = pres2(TRIV[a]); B = pres2(TRIV.get(b, CTRL.get(b)))
        PQ = substitute(A, B)
        _, Z = phi_and_Z(H, PQ)
        zb = vals[b][0]
        mres.append(f"Z({a} o {b}) = {int(Z.x0) % p} vs Z({a})Z({b}) = {vals[a][0] * zb % p}")
    log("  multiplicativity: " + "; ".join(mres))
    return triv_ok and dim_ok


# ------------------------------------------------------------------ first-order deformations

def deformation_space(H0, log):
    """Basis of the solution space of the linearised axioms at H0 (all 7 structure maps)."""
    global BATCH
    p, d = H0.p, H0.d
    shapes = [('mu', (d, d, d)), ('eta', (d,)), ('De', (d, d, d)), ('ep', (d,)), ('S', (d, d)),
              ('Lam', (d,)), ('lam', (d,))]
    sizes = [int(np.prod(s)) for _, s in shapes]
    N = sum(sizes)
    BATCH = N
    offs = np.cumsum([0] + sizes)
    kw = {}
    for (f, shp), o, sz in zip(shapes, offs, sizes):
        X1 = np.zeros((N,) + shp, np.int64)
        X1.reshape(N, -1)[o:o + sz, :] = np.eye(sz, dtype=np.int64)
        kw[f] = D(getattr(H0, f).x0, X1, batched=True)
    Hb = Hopf(p, H0.name, **kw)
    blocks = []
    for name, R in axioms(Hb):
        x1 = R.x1
        if x1 is None:
            continue
        if not R.batched:
            x1 = np.broadcast_to(x1, (N,) + x1.shape)
        blocks.append(np.ascontiguousarray(x1.reshape(N, -1)))
    J = np.concatenate(blocks, axis=1).T % p        # rows = equations, cols = unknowns
    log(f"  linearised system: {J.shape[0]} equations, {N} unknowns")
    t0 = time.time()
    B = nullspace_mod_big(J, p)
    log(f"  first-order deformation space: dimension {len(B)} ({time.time()-t0:.1f}s)")
    return B, shapes, offs, sizes, N


def nullspace_mod_big(J, p, chunk=3000):
    """Nullspace of J (m x N) mod p via incremental RREF with float64 matmul updates."""
    m, N = J.shape
    Bm = np.zeros((0, N), np.int64)   # RREF rows
    piv = []
    for s in range(0, m, chunk):
        C = J[s:s + chunk].astype(np.int64) % p
        if len(piv):
            C = (C - (C[:, piv].astype(np.float64) @ Bm.astype(np.float64)).astype(np.int64)) % p
        C = C[np.any(C, axis=1)]
        if len(C) == 0:
            continue
        # RREF of C restricted to non-pivot columns
        newp = []
        r = 0
        for c in range(N):
            if c in piv or r == len(C):
                continue
            rows = np.nonzero(C[r:, c])[0]
            if len(rows) == 0:
                continue
            k = r + rows[0]
            C[[r, k]] = C[[k, r]]
            C[r] = (C[r] * pow(int(C[r, c]), -1, p)) % p
            others = np.nonzero(C[:, c])[0]
            others = others[others != r]
            if len(others):
                C[others] = (C[others] - np.outer(C[others, c], C[r])) % p
            newp.append(c)
            r += 1
        C = C[:r]
        if r:
            # eliminate new pivot columns from old rows
            if len(piv):
                Bm = (Bm - (Bm[:, newp].astype(np.float64) @ C.astype(np.float64)).astype(np.int64)) % p
            Bm = np.concatenate([Bm, C], axis=0)
            piv = piv + newp
    free = [c for c in range(N) if c not in set(piv)]
    basis = []
    pivarr = np.array(piv, dtype=np.int64)
    for f in free:
        v = np.zeros(N, np.int64)
        v[f] = 1
        v[pivarr] = (-Bm[:, f]) % p
        basis.append(v)
    # verify
    if basis:
        Bv = np.array(basis, dtype=np.int64)
        R = (J.astype(np.float64) @ Bv.T.astype(np.float64)) % p
        assert not np.any(R), "nullspace verification failed"
    return basis


def deform(H0, v, shapes, offs, sizes):
    kw = {}
    for (f, shp), o, sz in zip(shapes, offs, sizes):
        kw[f] = D(getattr(H0, f).x0, v[o:o + sz].reshape(shp))
    return Hopf(H0.p, H0.name + "+eps", **kw)


def deformation_Z1(H0, log, names_triv, names_ctrl):
    B, shapes, offs, sizes, N = deformation_space(H0, log)
    p = H0.p
    nonzero = {}
    ctrl_nonzero = {}
    for v in B:
        H = deform(H0, v, shapes, offs, sizes)
        bad = [nm for nm, R in axioms(H) if np.any(R.x0 % p) or (R.x1 is not None and np.any(R.x1 % p))]
        assert not bad, bad
        for nm in names_triv:
            _, Z = phi_and_Z(H, pres2(TRIV[nm]))
            if int(Z.x0) % p != 1:
                raise AssertionError("Z0 != 1")
            if int(Z.x1) % p != 0:
                nonzero[nm] = nonzero.get(nm, 0) + 1
        for nm in names_ctrl:
            _, Z = phi_and_Z(H, pres2(CTRL[nm]))
            if int(Z.x1) % p != 0:
                ctrl_nonzero[nm] = ctrl_nonzero.get(nm, 0) + 1
    log(f"  every basis deformation verified exactly over F_{p}[eps]/eps^2 (all axioms)")
    log(f"  Z_1 != 0 on trivial-group presentations: {nonzero if nonzero else 'none (Z = 1 exactly over R)'}")
    log(f"  Z_1 != 0 on controls (number of basis deformations): {ctrl_nonzero if ctrl_nonzero else 'none'}")
    return B, nonzero


def main():
    global P_MOD
    out = sys.argv[1]
    quick = '--quick' in sys.argv
    lines = []

    def log(s):
        print(s, flush=True)
        lines.append(s)
    cases = []
    for p in [2, 3, 5]:
        cases.append((p, lambda p=p: truncated_poly(p)))
    cases.append((3, lambda: smash_truncated_cyclic(3, 2)))
    cases.append((2, lambda: divided_powers(2, 4)))
    cases.append((2, lambda: heisenberg_char2()))
    cases.append((3, lambda: group_algebra(3, list(range(3)), lambda a, b: (a + b) % 3, lambda a: (-a) % 3, 0, "F3[Z/3]")))
    S3 = list(itertools.permutations(range(3)))
    cases.append((2, lambda: group_algebra(2, S3, lambda a, b: tuple(a[b[i]] for i in range(3)),
                                            lambda a: tuple(sorted(range(3), key=lambda i: a[i])), (0, 1, 2), "F2[S3]")))
    if not quick:
        cases.append((3, lambda: divided_powers(3, 9)))
        cases.append((5, lambda: smash_truncated_cyclic(5, 2)))
        cases.append((2, lambda: tensor_hopf(truncated_poly(2)[0], truncated_poly(2)[0], "F2[x,y]/(x^2,y^2)")))
    names_triv = ['std', 'AK2', 'AK3', 'AK3inv', 'P1', 'P2', 'C4', 'U18a', 'R325']
    names_ctrl = ['Z2xZ', 'Q8', 'Z3*Z2', 'Z5xZ']
    summary = []
    for p, mk in cases:
        P_MOD = p
        res = mk()
        if isinstance(res, tuple):
            H, err = res
        else:
            H, err = res, None
        if H is None:
            log(f"== construction failed: {err}")
            continue
        log(f"== {H.name} over F_{p}, dim {H.d}")
        bad = check_axioms0(H)
        log(f"  axioms over F_p: {'all hold' if not bad else 'FAIL ' + str(bad)}")
        okG = theoremG_checks(H, log, quick)
        if H.d <= 9:
            try:
                _, nz = deformation_Z1(H, log, names_triv, names_ctrl)
                summary.append((H.name, p, H.d, okG, not nz))
            except MemoryError:
                log("  deformation computation: MemoryError (skipped)")
                summary.append((H.name, p, H.d, okG, 'memory'))
        else:
            summary.append((H.name, p, H.d, okG, None))
    log("== summary (name, p, dim, Theorem G checks pass, Z_1 = 0 on all trivial-group presentations)")
    for s in summary:
        log("  " + str(s))
    with open(out, 'w') as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == '__main__':
    main()
