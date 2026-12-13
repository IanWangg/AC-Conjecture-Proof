#!/usr/bin/env python3
"""Round 27 / verlinde -- core library (implementation 1, "H-side").

Hopf algebras in the Verlinde category Ver_p are represented by LIFTS to
Rep_{F_p}(Z/p): a Z/p-module Ht (generator g acting unipotently) together with
Z/p-equivariant structure maps mu, eta, Delta, eps, S, Lam, lam such that the Hopf
axioms hold MODULO NEGLIGIBLE MORPHISMS.  Ver_p is the semisimplification
Rep(Z/p)/N, and the quotient functor is symmetric monoidal (the symmetry of
Rep(Z/p) is the plain flip).  Hence any composite of lifts is a lift of the
corresponding composite in Ver_p, and the final scalar End(J_1) = F_p is the
exact Ver_p value (End(1) contains no non-zero negligible morphism).

Negligibility test (proved in the report, Lemma 4.1): for a Z/p-module X put
K_i(X) = ker t  cap  im t^{i-1} = t^{i-1}(ker t^i)   (t = g - 1).
An equivariant f: X -> Y is negligible iff f(K_i(X)) is contained in K_{i+1}(Y)
for i = 1, ..., p-1.

Tensor conventions: H^{(x)n} has basis e_{a1}(x)...(x)e_{an}, stored as numpy
arrays of shape (d,)*n (C order = Kronecker order).
  mu[x,a,b] : mu(e_a (x) e_b) = sum_x mu[x,a,b] e_x
  Delta[a,b,c] : Delta(e_a) = sum Delta[a,b,c] e_b (x) e_c
  S[x,a], g[x,a] : S(e_a) = sum_x S[x,a] e_x
  eps[a], eta[x], Lam[x], lam[a]

Spine invariant (report, Def. 1.2):  Z_H(P) = lam^{(x)n} o W_P o Lam^{(x)n},
where w -> w_H is the homomorphism F_n -> Coalg(H^{(x)n}, H), x_i -> p_i, into
the convolution group.  Run with  python3 -B.
"""
import itertools
import math
import numpy as np

# ----------------------------------------------------------------------------
# mod-p linear algebra
# ----------------------------------------------------------------------------

def rref(A, p):
    """Reduced row echelon form of A mod p.  Returns (R, pivots)."""
    A = np.array(A, dtype=np.int64) % p
    rows, cols = A.shape
    piv = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + int(nz[0])
        if k != r:
            A[[r, k]] = A[[k, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        col = A[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % p
        piv.append(c)
        r += 1
    return A[:r], piv


def rank(A, p):
    A = np.asarray(A)
    if A.size == 0:
        return 0
    return len(rref(A, p)[1])


def nullspace(A, p):
    """Columns spanning {x : A x = 0} mod p."""
    A = np.array(A, dtype=np.int64) % p
    rows, cols = A.shape
    if rows == 0:
        return np.eye(cols, dtype=np.int64)
    R, piv = rref(A, p)
    ps = set(piv)
    free = [c for c in range(cols) if c not in ps]
    N = np.zeros((cols, len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        N[f, j] = 1
        for i, c in enumerate(piv):
            N[c, j] = (-R[i, f]) % p
    return N


def colbasis(A, p):
    """Columns forming a basis of the column space of A."""
    A = np.array(A, dtype=np.int64) % p
    if A.shape[1] == 0:
        return np.zeros((A.shape[0], 0), dtype=np.int64)
    R, piv = rref(A.T, p)
    return R.T.copy()


def inverse(P, p):
    n = P.shape[0]
    R, piv = rref(np.hstack([P % p, np.eye(n, dtype=np.int64)]), p)
    assert piv[:n] == list(range(n)), "matrix not invertible"
    return R[:, n:].copy()


def annihilator(B, p):
    """Rows f with f B = 0 (B given by columns)."""
    if B.shape[1] == 0:
        return np.eye(B.shape[0], dtype=np.int64)
    return nullspace(B.T, p).T.copy()


def matpow(t, k, p):
    R = np.eye(t.shape[0], dtype=np.int64)
    for _ in range(k):
        R = (R @ t) % p
    return R

# ----------------------------------------------------------------------------
# Jordan blocks, Jordan bases, K_i subspaces, negligibility
# ----------------------------------------------------------------------------

def jordan_block(a):
    """g acting on J_a: upper unitriangular with ones on the superdiagonal.
    Basis (t^{a-1}v, ..., t v, v), so the first vector spans the socle."""
    u = np.eye(a, dtype=np.int64)
    for k in range(a - 1):
        u[k, k + 1] = 1
    return u


def jordan_basis(t, p):
    """For nilpotent t (n x n) return (P, sizes): columns of P = union of Jordan
    chains (t^{a-1}v, ..., v); P^{-1} t P = direct sum of nilpotent Jordan blocks
    with ones on the superdiagonal."""
    n = t.shape[0]
    if n == 0:
        return np.zeros((0, 0), dtype=np.int64), []
    pw = [np.eye(n, dtype=np.int64)]
    while pw[-1].any():
        pw.append((pw[-1] @ t) % p)
    m = len(pw) - 1
    W = [nullspace(pw[i], p) for i in range(m + 1)]
    chains = []
    for a in range(m, 0, -1):
        Wn = W[a + 1] if a + 1 <= m else W[m]
        S0 = np.hstack([W[a - 1], (t @ Wn) % p])
        cur = colbasis(S0, p)
        r = cur.shape[1]
        for j in range(W[a].shape[1]):
            v = W[a][:, j:j + 1]
            cand = np.hstack([cur, v])
            if rank(cand, p) > r:
                cur = cand
                r += 1
                chains.append((a, v[:, 0].copy()))
    cols, sizes = [], []
    for a, v in chains:
        seq = [v % p]
        for _ in range(a - 1):
            seq.append((t @ seq[-1]) % p)
        cols.extend(seq[::-1])
        sizes.append(a)
    P = (np.array(cols, dtype=np.int64).T) % p
    assert P.shape == (n, n), (P.shape, n)
    Pi = inverse(P, p)
    T = (Pi @ t @ P) % p
    off = 0
    Jt = np.zeros((n, n), dtype=np.int64)
    for a in sizes:
        Jt[off:off + a, off:off + a] = jordan_block(a) - np.eye(a, dtype=np.int64)
        off += a
    assert (T == Jt).all(), "Jordan basis check failed"
    return P, sizes


def jordan_type(g, p):
    t = (g - np.eye(g.shape[0], dtype=np.int64)) % p
    return sorted(jordan_basis(t, p)[1], reverse=True)


_KCACHE = {}


def nil_bound(gtype, p):
    """t^m = 0 on J_a1 (x) ... (x) J_ak for m = min(p, sum(a_j - 1) + 1)."""
    return min(p, sum(a - 1 for a in gtype) + 1)


def K_sub(gtype, p, i):
    """(column basis of K_i, annihilator rows of K_i) for the block type
    J_a1 (x) ... (x) J_ak; K_i = 0 for i > nil_bound."""
    key = (tuple(gtype), p, i)
    if key in _KCACHE:
        return _KCACHE[key]
    n = 1
    for a in gtype:
        n *= a
    if i > nil_bound(gtype, p):
        out = (np.zeros((n, 0), dtype=np.int64), np.eye(n, dtype=np.int64))
    else:
        g = np.ones((1, 1), dtype=np.int64)
        for a in gtype:
            g = np.kron(g, jordan_block(a))
        t = (g - np.eye(n, dtype=np.int64)) % p
        Wi = nullspace(matpow(t, i, p), p)
        Ki = colbasis((matpow(t, i - 1, p) @ Wi) % p, p)
        out = (Ki, annihilator(Ki, p))
    _KCACHE[key] = out
    return out


def K_subspaces(gtype, p):
    """Backward-compatible dict i -> (K_i, annihilator), i = 1..nil_bound+1."""
    return {i: K_sub(gtype, p, i) for i in range(1, nil_bound(gtype, p) + 2)}


class BlockModule:
    """H^{(x)k} for H in Jordan form with chain sizes `sizes`.  Blocks are the
    tensor products of chains, with their Kronecker index sets."""

    def __init__(self, sizes, k, p):
        self.p = p
        self.k = k
        d = sum(sizes)
        self.d = d
        offs = np.cumsum([0] + list(sizes))[:-1]
        ranges = [np.arange(o, o + a) for o, a in zip(offs, sizes)]
        self.dim = d ** k
        self.blocks = []
        for combo in itertools.product(range(len(sizes)), repeat=k):
            idx = np.zeros(1, dtype=np.int64)
            for s in combo:
                idx = (idx[:, None] * d + ranges[s][None, :]).reshape(-1)
            self.blocks.append((tuple(sizes[s] for s in combo), idx))
        self.trivial = all(a == 1 for a in sizes)



def _negl_blocks(phi, X, Y, collect):
    """Core of the Lemma 4.1 test.  For every source block of type T and every
    i <= min(p-1, nil_bound(T)) the image of K_i(block) must lie in K_{i+1}(Y).
    collect=None: return bool; else append constraint vectors to collect."""
    p = X.p
    for typ, sidx in X.blocks:
        for i in range(1, min(p - 1, nil_bound(typ, p)) + 1):
            Ki = K_sub(typ, p, i)[0]
            if Ki.shape[1] == 0:
                continue
            V = (phi[:, sidx] @ Ki) % p
            if collect is None and not V.any():
                continue
            for ttyp, tidx in Y.blocks:
                A = K_sub(ttyp, p, i + 1)[1]
                if A.shape[0] == 0:
                    continue
                W = (A @ V[tidx, :]) % p
                if collect is None:
                    if W.any():
                        return False
                else:
                    collect.append(W.reshape(-1))
    return True


def is_negligible(phi, X, Y):
    """phi: matrix of shape (Y.dim, X.dim).  Lemma 4.1 criterion, block by block."""
    phi = np.asarray(phi, dtype=np.int64) % X.p
    if not phi.any():
        return True
    if X.trivial and Y.trivial:          # Vec: negligible <=> zero
        return False
    return _negl_blocks(phi, X, Y, None)


def negligible_constraints(phi, X, Y):
    """Flattened linear functionals of phi whose vanishing <=> phi negligible."""
    out = []
    _negl_blocks(np.asarray(phi, dtype=np.int64) % X.p, X, Y, out)
    return np.concatenate(out) if out else np.zeros(0, dtype=np.int64)

# ----------------------------------------------------------------------------
# Hopf algebra lifts
# ----------------------------------------------------------------------------

def kron_maps(*Ms):
    R = np.ones((1, 1), dtype=np.int64)
    for M in Ms:
        R = np.kron(R, M)
    return R


class HopfLift:
    def __init__(self, p, g, mu, eta, Delta, eps, S, name="", Lam=None, lam=None,
                 sizes=None):
        self.p = p
        self.d = g.shape[0]
        self.g = np.asarray(g, dtype=np.int64) % p
        self.mu = np.asarray(mu, dtype=np.int64) % p
        self.eta = np.asarray(eta, dtype=np.int64) % p
        self.Delta = np.asarray(Delta, dtype=np.int64) % p
        self.eps = np.asarray(eps, dtype=np.int64) % p
        self.S = np.asarray(S, dtype=np.int64) % p
        self.name = name
        self.Lam = None if Lam is None else np.asarray(Lam, dtype=np.int64) % p
        self.lam = None if lam is None else np.asarray(lam, dtype=np.int64) % p
        self.sizes = sizes  # Jordan chain sizes if in Jordan form

    # --- matrices
    def mu_mat(self):
        d = self.d
        return self.mu.reshape(d, d * d)

    def Delta_mat(self):
        d = self.d
        return self.Delta.reshape(d, d * d).T.copy()

    def check_equivariance(self):
        p, g = self.p, self.g
        gg = kron_maps(g, g)
        ok = True
        ok &= ((g @ self.mu_mat() - self.mu_mat() @ gg) % p == 0).all()
        ok &= ((gg @ self.Delta_mat() - self.Delta_mat() @ g) % p == 0).all()
        ok &= ((g @ self.S - self.S @ g) % p == 0).all()
        ok &= ((g @ self.eta - self.eta) % p == 0).all()
        ok &= ((self.eps @ g - self.eps) % p == 0).all()
        if self.Lam is not None:
            ok &= ((g @ self.Lam - self.Lam) % p == 0).all()
        if self.lam is not None:
            ok &= ((self.lam @ g - self.lam) % p == 0).all()
        return bool(ok)

    # --- change of basis
    def transformed(self, P):
        p = self.p
        Pi = inverse(P, p)
        td = lambda A, B, ax: np.tensordot(A, B, axes=ax) % p
        g = (Pi @ self.g @ P) % p
        mu = td(Pi, self.mu, ([1], [0]))            # (x, a, b)
        mu = td(mu, P, ([1], [0]))                   # (x, b, i)
        mu = td(mu, P, ([1], [0]))                   # (x, i, j)
        De = td(P, self.Delta, ([0], [0]))           # (i, b, c)
        De = td(De, Pi, ([1], [1]))                  # (i, c, j)
        De = td(De, Pi, ([1], [1]))                  # (i, j, k)
        eps = (self.eps @ P) % p
        eta = (Pi @ self.eta) % p
        S = (Pi @ self.S @ P) % p
        Lam = None if self.Lam is None else (Pi @ self.Lam) % p
        lam = None if self.lam is None else (self.lam @ P) % p
        return HopfLift(p, g, mu, eta, De, eps, S, self.name, Lam, lam)

    def jordanized(self, invariant_blocks=None):
        """Return an isomorphic lift in Jordan form.  invariant_blocks: optional
        list of index arrays of g-stable subspaces (direct sum) to decompose
        separately."""
        p, d = self.p, self.d
        if invariant_blocks is None:
            invariant_blocks = [np.arange(d)]
        t = (self.g - np.eye(d, dtype=np.int64)) % p
        P = np.zeros((d, d), dtype=np.int64)
        sizes = []
        col = 0
        for idx in invariant_blocks:
            idx = np.asarray(idx)
            tb = t[np.ix_(idx, idx)]
            assert not t[np.ix_(np.setdiff1d(np.arange(d), idx), idx)].any(), "block not stable"
            Pb, sz = jordan_basis(tb, p)
            P[np.ix_(idx, np.arange(col, col + len(idx)))] = Pb
            col += len(idx)
            sizes.extend(sz)
        H = self.transformed(P)
        H.sizes = sizes
        return H

    def minimal(self):
        """Drop the projective chains (size p): coordinate inclusion/projection."""
        assert self.sizes is not None
        p = self.p
        sel, sizes = [], []
        off = 0
        for a in self.sizes:
            if a < p:
                sel.extend(range(off, off + a))
                sizes.append(a)
            off += a
        sel = np.array(sel, dtype=np.int64)
        ix2 = np.ix_(sel, sel)
        ix3 = np.ix_(sel, sel, sel)
        H = HopfLift(p, self.g[ix2], self.mu[ix3], self.eta[sel], self.Delta[ix3],
                     self.eps[sel], self.S[ix2], self.name + " (minimal lift)",
                     None if self.Lam is None else self.Lam[sel],
                     None if self.lam is None else self.lam[sel], sizes)
        return H

    # --- block modules
    def modules(self, kmax=3):
        if not hasattr(self, "_mods"):
            self._mods = {}
        for k in range(kmax + 1):
            if k not in self._mods:
                self._mods[k] = BlockModule(self.sizes, k, self.p)
        return self._mods

    # --- integrals
    def find_integrals(self):
        """Solve for two-sided integral Lam and integral form lam modulo
        negligibles; normalize lam(Lam) = 1.  Returns (dimL, dimR, ok)."""
        p, d = self.p, self.d
        M = self.modules(1)
        H1 = M[1]
        H0 = BlockModule([1], 1, p)  # the unit object J_1
        offs = np.cumsum([0] + list(self.sizes))[:-1]
        soc = [int(o) for o in offs]                       # socle vectors
        gens = [int(o + a - 1) for o, a in zip(offs, self.sizes)]  # chain generators
        mu, eps, eta, De = self.mu, self.eps, self.eta, self.Delta
        # integral element: phi_L(h) = mu(h (x) v) - eps(h) v ; phi_R similarly
        cons = []
        for s in soc:
            v = np.zeros(d, dtype=np.int64); v[s] = 1
            phiL = (np.einsum('xab,b->xa', mu, v) - np.outer(v, eps)) % p
            phiR = (np.einsum('xab,a->xb', mu, v) - np.outer(v, eps)) % p
            cons.append(np.concatenate([negligible_constraints(phiL, H1, H1),
                                        negligible_constraints(phiR, H1, H1)]))
        C = np.array(cons, dtype=np.int64).T % p
        solL = nullspace(C, p) if C.size else np.eye(len(soc), dtype=np.int64)
        cons = []
        for s in gens:
            f = np.zeros(d, dtype=np.int64); f[s] = 1
            # (id (x) f) Delta - eta f   and  (f (x) id) Delta - eta f
            phi1 = (np.einsum('abc,c->ba', De, f) - np.outer(eta, f)) % p
            phi2 = (np.einsum('abc,b->ca', De, f) - np.outer(eta, f)) % p
            cons.append(np.concatenate([negligible_constraints(phi1, H1, H1),
                                        negligible_constraints(phi2, H1, H1)]))
        C = np.array(cons, dtype=np.int64).T % p
        solR = nullspace(C, p) if C.size else np.eye(len(gens), dtype=np.int64)
        Lams = []
        for j in range(solL.shape[1]):
            v = np.zeros(d, dtype=np.int64)
            for c, s in zip(solL[:, j], soc):
                v[s] = c
            Lams.append(v % p)
        lams = []
        for j in range(solR.shape[1]):
            f = np.zeros(d, dtype=np.int64)
            for c, s in zip(solR[:, j], gens):
                f[s] = c
            lams.append(f % p)
        # non-negligible parts: coefficients on chains of size 1
        best = None
        for v in Lams:
            for f in lams:
                val = int(f @ v) % p
                if val:
                    best = (v, f, val)
                    break
            if best:
                break
        if best is None:
            return len(Lams), len(lams), False
        v, f, val = best
        inv = pow(val, p - 2, p)
        self.Lam = v % p
        self.lam = (f * inv) % p
        # dimension of solution spaces modulo negligibles (= coefficients on J_1 chains)
        one_chain = [k for k, a in enumerate(self.sizes) if a == 1]
        def mod_negl_dim(vecs, pos):
            if not vecs:
                return 0
            A = np.array([[w[pos[k]] for k in one_chain] for w in vecs], dtype=np.int64)
            return rank(A, p)
        dL = mod_negl_dim(Lams, soc)
        dR = mod_negl_dim(lams, gens)
        return dL, dR, True

    # --- axioms modulo negligibles
    def check_axioms(self, full=True):
        """All bialgebra/Hopf/integral axioms modulo negligible morphisms.
        Every difference map is formed as a tensor and reshaped to a matrix
        (rows = target multi-index, columns = source multi-index)."""
        p, d = self.p, self.d
        M = self.modules(3 if full else 2)
        I = np.eye(d, dtype=np.int64)
        mu, De, S, eps, eta = self.mu, self.Delta, self.S, self.eps, self.eta
        td = lambda A, B, ax: np.tensordot(A, B, axes=ax) % p
        res = {}
        neg = lambda phi, k1, k2: is_negligible(phi % p, M[k1], M[k2])
        if full:
            lhs = np.einsum('xyc,yab->xabc', mu, mu) % p      # mu(mu (x) id)
            rhs = np.einsum('xay,ybc->xabc', mu, mu) % p      # mu(id (x) mu)
            res["associativity"] = neg((lhs - rhs).reshape(d, d ** 3), 3, 1)
            lhs = np.einsum('aye,ybc->bcea', De, De) % p      # (Delta (x) id) Delta
            rhs = np.einsum('aby,yce->bcea', De, De) % p      # (id (x) Delta) Delta
            res["coassociativity"] = neg((lhs - rhs).reshape(d ** 3, d), 1, 3)
        res["unit"] = (neg(np.einsum('xab,a->xb', mu, eta) - I, 1, 1)
                       and neg(np.einsum('xab,b->xa', mu, eta) - I, 1, 1))
        res["counit"] = (neg(np.einsum('abc,b->ca', De, eps) - I, 1, 1)
                         and neg(np.einsum('abc,c->ba', De, eps) - I, 1, 1))
        lhs = np.einsum('zxy,zab->xyab', De, mu) % p
        rhs = np.einsum('auv,bst,xus,yvt->xyab', De, De, mu, mu, optimize=True) % p
        res["bialgebra"] = neg((lhs - rhs).reshape(d * d, d * d), 2, 2)
        res["counit_mult"] = neg((np.einsum('x,xab->ab', eps, mu)
                                  - np.outer(eps, eps)).reshape(1, d * d), 2, 0)
        res["unit_comult"] = neg((np.einsum('abc,a->bc', De, eta)
                                  - np.outer(eta, eta)).reshape(d * d, 1), 0, 2)
        res["eps_eta"] = int(eps @ eta) % p == 1
        a1 = np.einsum('xyc,yb,abc->xa', mu, S, De, optimize=True)  # mu(S (x) id)Delta
        a2 = np.einsum('xby,yc,abc->xa', mu, S, De, optimize=True)  # mu(id (x) S)Delta
        res["antipode"] = (neg(a1 - np.outer(eta, eps), 1, 1)
                           and neg(a2 - np.outer(eta, eps), 1, 1))
        res["cocommutative"] = neg((De.transpose(0, 2, 1) - De).reshape(d, d * d).T, 1, 2)
        res["commutative"] = neg((mu.transpose(0, 2, 1) - mu).reshape(d, d * d), 2, 1)
        if self.Lam is not None:
            Lam, lam = self.Lam, self.lam
            res["integral_left"] = neg(np.einsum('xab,b->xa', mu, Lam) - np.outer(Lam, eps), 1, 1)
            res["integral_right"] = neg(np.einsum('xab,a->xb', mu, Lam) - np.outer(Lam, eps), 1, 1)
            res["cointegral_left"] = neg(np.einsum('abc,c->ba', De, lam) - np.outer(eta, lam), 1, 1)
            res["cointegral_right"] = neg(np.einsum('abc,b->ca', De, lam) - np.outer(eta, lam), 1, 1)
            res["lam_Lam=1"] = int(lam @ Lam) % p == 1
        return res

    # --- spine invariant
    def word_map(self, word, n):
        """word: list of (i, s) with s = +1/-1.  Returns U of shape (d,)+(d,)*n."""
        p, d = self.p, self.d
        U = self.eta.copy()
        for _ in range(n):
            U = np.multiply.outer(U, self.eps) % p
        Deps = np.einsum('abc,c->ba', self.Delta, self.eps) % p  # Deps[b,a]
        Sinv = self.S
        for (i, s) in word:
            # apply (id (x) eps) Delta on all slots j != i
            Up = U
            for j in range(n):
                if j == i:
                    continue
                Up = np.moveaxis(np.tensordot(Up, Deps, axes=([1 + j], [0])) % p, -1, 1 + j)
            Sm = np.eye(d, dtype=np.int64) if s == 1 else Sinv
            Mt = np.einsum('xyc,cb->xyb', self.mu, Sm) % p          # M[x,y,c]
            # T[x,c, ...rest..., b_i] = sum_y M[x,y,c] Up[y, ...]
            T = np.tensordot(Mt, Up, axes=([1], [0])) % p              # (x, c, b_1..b_n)
            # New[x, ..., a_i, ...] = sum_{b_i,c} Delta[a_i,b_i,c] T[x,c,..,b_i,..]
            T = np.moveaxis(T, 2 + i, 2)                                # (x, c, b_i, rest)
            New = np.tensordot(self.Delta, T, axes=([1, 2], [2, 1])) % p  # (a_i, x, rest)
            New = np.moveaxis(New, 0, 1)                                # (x, a_i, rest)
            New = np.moveaxis(New, 1, 1 + i)
            U = New
        return U

    def iterated_coproduct_of_Lam(self, n):
        p = self.p
        T = self.Lam.copy()
        # T[b_1..b_k] -> apply Delta on the last leg
        for _ in range(n - 1):
            T = np.tensordot(T, self.Delta, axes=([T.ndim - 1], [0])) % p
        return T

    def Z(self, pres):
        """pres: (n, [word, ...]) with n relators.  Exact value in F_p."""
        n, rels = pres
        assert len(rels) == n
        p = self.p
        A = []
        for w in rels:
            U = self.word_map(w, n)
            A.append(np.tensordot(self.lam, U, axes=([0], [0])) % p)
        T = self.iterated_coproduct_of_Lam(n)
        # Z = sum prod_k T[b_{k,1..n}] prod_j A_j[b_{1..n,j}]  (explicit contraction order)
        td = lambda X, Y, ax: np.tensordot(X, Y, axes=ax) % p
        if n == 1:
            val = int((A[0] * T).sum())
        elif n == 2:
            val = int((A[0] * ((T @ A[1]) % p @ T.T)).sum())
        elif n == 3:
            A1, A2, A3 = A
            X = td(T, A1, ([0], [0]))            # T[a,b,c]A1[a,d,g] -> (b,c,d,g)
            X = td(X, T, ([2], [0]))             # (b,c,g,e,f)
            X = td(X, A2, ([0, 3], [0, 1]))      # (c,g,f,h)
            X = td(X, T, ([1, 3], [0, 1]))       # (c,f,i)
            val = int((X * A3).sum())
        else:
            raise NotImplementedError("n > 3")
        return val % p

# ----------------------------------------------------------------------------
# Presentations
# ----------------------------------------------------------------------------

LETTERS = 'xyzw'


def parse_word(s):
    out = []
    for ch in s:
        if ch.lower() not in LETTERS:
            raise ValueError(ch)
        out.append((LETTERS.index(ch.lower()), 1 if ch.islower() else -1))
    return out


def pres(*rels, n=None):
    ws = [parse_word(r) for r in rels]
    if n is None:
        n = len(rels)
    return (n, ws)


def exponent_matrix(P):
    n, rels = P
    E = np.zeros((len(rels), n), dtype=np.int64)
    for j, w in enumerate(rels):
        for (i, s) in w:
            E[j, i] += s
    return E


def int_det(E):
    E = [list(map(int, r)) for r in E]
    n = len(E)
    if n == 0:
        return 1
    # Bareiss
    M = [r[:] for r in E]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = None
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    sw = r
                    break
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


TRIVIAL = {
    'std': ('x', 'y'),
    'AK2': ('xxYYY', 'xyxYXY'),
    'AK3': ('xxxYYYY', 'xyxYXY'),
    'AK3_r1inv': ('yyyyXXX', 'xyxYXY'),
    'P1': ('XyyxYYY', 'xYXXyxx'),
    'P2': ('XyyxYYY', 'xyXXyxx'),
    'C4': ('xxxxyXy', 'xyyyxYY'),
    'U17': ('xxxyXYXy', 'xyyyyxYYY'),
    'U18a': ('xxxyXXy', 'xyyyyyyxYYY'),
    'U18b': ('xxxyy', 'xyyyyyyxYYYYY'),
    'R325': ('xxyXYXy', 'xyXyyXYYY'),
    'u066': ('XyyyxYYYY', 'XyxyyyXy'),
    'u102': ('XyyyxYYYY', 'XYxYYYXY'),
}

CONTROLS = {
    'Z2': ('xx',),
    'Z3': ('xxx',),
    'Z5': ('xxxxx',),
    'Z2*Z3': ('xx', 'yyy'),
    'Q8': ('xyxY', 'yxyX'),
    'SL23': ('xyxyXXX', 'xxxYYY'),
    'SL25': ('xyxyXXX', 'xxxYYYYY'),
    'braid33': ('xyxYXY', 'xxxYYY'),
    'free_x': ('x', 'x'),
    'Z^2': ('xyXY', 'xyXY'),
}


def all_presentations():
    out = {}
    for k, v in TRIVIAL.items():
        out[k] = pres(*v)
    for k, v in CONTROLS.items():
        out[k] = pres(*v)
    return out

# ----------------------------------------------------------------------------
# Constructions
# ----------------------------------------------------------------------------

def group_algebra(elements, mul, inv, e, p, name):
    """k Gamma in Vec (trivial Z/p action)."""
    d = len(elements)
    pos = {g: i for i, g in enumerate(elements)}
    mu = np.zeros((d, d, d), dtype=np.int64)
    De = np.zeros((d, d, d), dtype=np.int64)
    S = np.zeros((d, d), dtype=np.int64)
    for a, ga in enumerate(elements):
        De[a, a, a] = 1
        S[pos[inv(ga)], a] = 1
        for b, gb in enumerate(elements):
            mu[pos[mul(ga, gb)], a, b] = 1
    eta = np.zeros(d, dtype=np.int64); eta[pos[e]] = 1
    eps = np.ones(d, dtype=np.int64)
    Lam = np.ones(d, dtype=np.int64)
    lam = np.zeros(d, dtype=np.int64); lam[pos[e]] = 1
    H = HopfLift(p, np.eye(d, dtype=np.int64), mu, eta, De, eps, S, name, Lam, lam,
                 sizes=[1] * d)
    return H


def perm_group(gens):
    """Close a set of permutations (tuples)."""
    n = len(gens[0])
    e = tuple(range(n))
    elems = [e]
    seen = {e}
    frontier = [e]
    while frontier:
        nf = []
        for x in frontier:
            for g in gens:
                y = tuple(g[x[i]] for i in range(n))
                if y not in seen:
                    seen.add(y)
                    elems.append(y)
                    nf.append(y)
        frontier = nf
    mul = lambda a, b: tuple(a[b[i]] for i in range(n))
    def inv(a):
        r = [0] * n
        for i, ai in enumerate(a):
            r[ai] = i
        return tuple(r)
    return elems, mul, inv, e


# --- polynomial helpers (dict monomial-tuple -> coeff mod p)

def monomials(nvars, deg):
    if nvars == 0:
        return [()] if deg == 0 else []
    out = []
    for a in range(deg, -1, -1):
        for rest in monomials(nvars - 1, deg - a):
            out.append((a,) + rest)
    return out


def poly_mul(P1, P2, p):
    out = {}
    for m1, c1 in P1.items():
        for m2, c2 in P2.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            out[m] = (out.get(m, 0) + c1 * c2) % p
    return {m: c for m, c in out.items() if c}


def substitute(mono, lin, p):
    """lin[j] = polynomial (dict) image of variable j; returns image of monomial."""
    nv = len(mono)
    res = {tuple([0] * nv): 1}
    for j, a in enumerate(mono):
        for _ in range(a):
            res = poly_mul(res, lin[j], p)
    return res


def sym_truncated(p, gvars, top, name, extra_group=None):
    """Truncated symmetric algebra S(X)/S^{>top}(X) of the Z/p-module X with
    generator matrix gvars (acting on the variables), as a lift of S(S(X)) in
    Ver_p.  Optional extra_group = (list of matrices on the variables forming a
    finite group, with identity first) -> smash product S(X) # k[Gamma]."""
    nv = gvars.shape[0]
    basis = []
    for k in range(top + 1):
        basis.extend(monomials(nv, k))
    pos = {m: i for i, m in enumerate(basis)}
    D0 = len(basis)
    deg = [sum(m) for m in basis]
    # action of a linear map L (on variables) on the truncated algebra
    def act(L):
        lin = []
        for j in range(nv):
            P = {}
            for l in range(nv):
                if L[l, j] % p:
                    m = [0] * nv; m[l] = 1
                    P[tuple(m)] = int(L[l, j]) % p
            lin.append(P)
        A = np.zeros((D0, D0), dtype=np.int64)
        for i, m in enumerate(basis):
            for mm, c in substitute(m, lin, p).items():
                A[pos[mm], i] = (A[pos[mm], i] + c) % p
        return A
    g0 = act(gvars)
    mu0 = np.zeros((D0, D0, D0), dtype=np.int64)
    De0 = np.zeros((D0, D0, D0), dtype=np.int64)
    for a, ma in enumerate(basis):
        for b, mb in enumerate(basis):
            m = tuple(x + y for x, y in zip(ma, mb))
            if sum(m) <= top:
                mu0[pos[m], a, b] = 1
        # coproduct of monomial
        ranges = [range(x + 1) for x in ma]
        for beta in itertools.product(*ranges):
            c = 1
            for x, y in zip(ma, beta):
                c *= math.comb(x, y)
            gamma = tuple(x - y for x, y in zip(ma, beta))
            De0[a, pos[tuple(beta)], pos[gamma]] = (De0[a, pos[tuple(beta)], pos[gamma]] + c) % p
    eps0 = np.array([1 if dg == 0 else 0 for dg in deg], dtype=np.int64)
    eta0 = eps0.copy()
    S0 = np.diag([(-1) ** dg % p for dg in deg]).astype(np.int64)
    if extra_group is None:
        H = HopfLift(p, g0, mu0, eta0, De0, eps0, S0, name)
        blocks = []
        off = 0
        for k in range(top + 1):
            c = len(monomials(nv, k))
            blocks.append(np.arange(off, off + c))
            off += c
        return H, blocks
    # smash product with k[Gamma]
    mats = extra_group
    G = len(mats)
    acts = [act(L) for L in mats]
    # group multiplication via matrices
    def key(L):
        return tuple((np.asarray(L) % p).reshape(-1))
    gpos = {key(L): i for i, L in enumerate(mats)}
    gmul = [[gpos[key((mats[i] @ mats[j]) % p)] for j in range(G)] for i in range(G)]
    ginv = [[j for j in range(G) if gmul[i][j] == 0][0] for i in range(G)]
    d = D0 * G
    idx = lambda a, i: a * G + i
    g = np.kron(g0, np.eye(G, dtype=np.int64))
    mu = np.zeros((d, d, d), dtype=np.int64)
    for i in range(G):
        # (m1 gamma_i)(m2 gamma_j) = m1 * gamma_i(m2) gamma_{ij}
        for j in range(G):
            k = gmul[i][j]
            # contract mu0[x, a, b'] acts[i][b', b]
            T = np.einsum('xac,cb->xab', mu0, acts[i]) % p
            for x in range(D0):
                for a in range(D0):
                    for b in range(D0):
                        if T[x, a, b]:
                            mu[idx(x, k), idx(a, i), idx(b, j)] = T[x, a, b]
    De = np.zeros((d, d, d), dtype=np.int64)
    for a in range(D0):
        for b in range(D0):
            for c in range(D0):
                if De0[a, b, c]:
                    for i in range(G):
                        De[idx(a, i), idx(b, i), idx(c, i)] = De0[a, b, c]
    eps = np.kron(eps0, np.ones(G, dtype=np.int64))
    eta = np.zeros(d, dtype=np.int64); eta[idx(0, 0)] = 1
    # S(m gamma) = gamma^{-1} S0(m) = act(gamma^{-1})(S0 m) gamma^{-1}
    S = np.zeros((d, d), dtype=np.int64)
    for i in range(G):
        T = (acts[ginv[i]] @ S0) % p
        for x in range(D0):
            for a in range(D0):
                if T[x, a]:
                    S[idx(x, ginv[i]), idx(a, i)] = T[x, a]
    H = HopfLift(p, g, mu, eta, De, eps, S, name)
    blocks = []
    off = 0
    for k in range(top + 1):
        c = len(monomials(nv, k))
        for i in range(G):
            blocks.append(np.array([idx(a, i) for a in range(off, off + c)]))
        off += c
    return H, blocks


# --- U(sl_2) in PBW normal order f^a h^b e^c  (dict (a,b,c) -> coeff)

def U_left(y, elt, p):
    """Left multiplication by a generator y in {'e','h','f'}."""
    out = {}
    def add(m, c):
        c %= p
        if c:
            out[m] = (out.get(m, 0) + c) % p
    for (a, b, c), co in elt.items():
        if y == 'f':
            add((a + 1, b, c), co)
        elif y == 'h':
            add((a, b + 1, c), co)
            add((a, b, c), -2 * a * co)
        elif y == 'e':
            # f^a (h-2)^b e^{c+1}
            for j in range(b + 1):
                add((a, j, c + 1), co * math.comb(b, j) * pow(-2, b - j))
            if a >= 1:
                add((a - 1, b + 1, c), a * co)
                add((a - 1, b, c), -a * (a - 1) * co)
    return {m: c for m, c in out.items() if c}


GEN = ['e', 'h', 'f']


def U_sym(mono, p):
    """sym(e^i h^j f^l) in PBW normal form (requires total degree < p)."""
    word = ['e'] * mono[0] + ['h'] * mono[1] + ['f'] * mono[2]
    k = len(word)
    acc = {}
    words = set(itertools.permutations(word))
    for w in words:
        elt = {(0, 0, 0): 1}
        for y in reversed(w):
            elt = U_left(y, elt, p)
        for m, c in elt.items():
            acc[m] = (acc.get(m, 0) + c) % p
    # (1/k!) sum over S_k = (mult/k!) sum over distinct words, mult = i! j! l!
    mult = math.factorial(mono[0]) * math.factorial(mono[1]) * math.factorial(mono[2])
    fac = (mult * pow(math.factorial(k) % p, p - 2, p)) % p
    return {m: (c * fac) % p for m, c in acc.items() if (c * fac) % p}


def adjoint_u_action(p):
    """Ad(u), u = [[1,1],[0,1]] on sl_2 with variable order (e, h, f):
    e -> e, h -> h - 2e, f -> f + h - e.  Columns = images."""
    return np.array([[1, -2, -1], [0, 1, 1], [0, 0, 1]], dtype=np.int64) % p


def U_sl2_lift(p, top=None):
    """Lift of U(sl(L_2)) = U(L_3) in Ver_p on Ht = sum_{k<=top} sym(S^k(J_3)),
    top = p-3.  Left multiplication by generators is computed in U(sl_2) and
    followed by the projection killing sym(S^{p-2}(J_3)) (negligible)."""
    if top is None:
        top = p - 3
    gvars = adjoint_u_action(p)
    # basis of Ht and of U_{<= top+1} in the sym basis
    basisH = []
    for k in range(top + 1):
        basisH.extend(monomials(3, k))
    basisU = basisH + monomials(3, top + 1)
    posU = {m: i for i, m in enumerate(basisU)}
    D, DU = len(basisH), len(basisU)
    # change of basis: sym(m) in PBW coordinates (PBW monomials f^a h^b e^c)
    pbw = []
    for k in range(top + 2):
        pbw.extend([(a, b, c) for (c, b, a) in monomials(3, k)])
    ppos = {m: i for i, m in enumerate(pbw)}
    Msym = np.zeros((DU, DU), dtype=np.int64)
    for j, m in enumerate(basisU):
        for mm, c in U_sym(m, p).items():
            Msym[ppos[mm], j] = c
    Minv = inverse(Msym, p)
    # left multiplication matrices L_y : Ht -> Ht
    Ls = {}
    symH = [U_sym(m, p) for m in basisH]
    for y in GEN:
        L = np.zeros((D, D), dtype=np.int64)
        for j in range(D):
            v = np.zeros(DU, dtype=np.int64)
            for mm, c in U_left(y, symH[j], p).items():
                v[ppos[mm]] = c
            coords = (Minv @ v) % p
            L[:, j] = coords[:D]          # drop the sym(S^{top+1}) component
        Ls[y] = L
    # mu(sym(m) (x) b) = (1/k!) sum_sigma L_{y_s1} ... L_{y_sk} (b)
    mu = np.zeros((D, D, D), dtype=np.int64)
    for a, m in enumerate(basisH):
        word = ['e'] * m[0] + ['h'] * m[1] + ['f'] * m[2]
        k = len(word)
        acc = np.zeros((D, D), dtype=np.int64)
        for w in set(itertools.permutations(word)):
            T = np.eye(D, dtype=np.int64)
            for y in w:
                T = (T @ Ls[y]) % p
            acc = (acc + T) % p
        mult = math.factorial(m[0]) * math.factorial(m[1]) * math.factorial(m[2])
        fac = (mult * pow(math.factorial(k) % p, p - 2, p)) % p
        mu[:, a, :] = (acc * fac) % p
    # coproduct, counit, antipode: those of S(sl_2) transported by sym (exact)
    Hs, blocks = sym_truncated(p, gvars, top, "S(L_3)")
    # the monomial ordering of sym_truncated is the same as basisH (monomials(3,k))
    H = HopfLift(p, Hs.g, mu, Hs.eta, Hs.Delta, Hs.eps, Hs.S,
                 "U(sl(L_2)) = U(L_3)")
    return H, blocks, Ls
