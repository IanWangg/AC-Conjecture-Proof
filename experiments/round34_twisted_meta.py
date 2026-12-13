#!/usr/bin/env python3
"""Round 34, track twisted: metabelian twisted-conjugacy obstructions for exponent-+-1 halves in fibred one-relator
groups G_W = F x|_phi <x'> (research/round-33-collins.md Lemma 1.1, 1.2).

Question of a half (W, u, t): u ~ t^{+-1} in G_W  <=>  h_t = k h_u phi(k)^-1 for some k in F (normalised h's).

Fox calculus (abelianised, left derivatives) in F = F(b_0..b_{r-1}), b_i = a_{m+i}:
  Magnus map  w -> (ab(w), d(w)),  d(w)_i = (dw/db_i)^ab in Z[Z^r];   d(uv) = d(u) + t^{ab u} d(v).
  Chain rule:  d(phi w)_j = sum_i sigma(d(w)_i) J_ij,   J_ij = (d phi(b_i)/db_j)^ab,  sigma(t^v) = t^{Phi v}.
Twisted conjugacy h_t = k h_u phi(k)^-1 with kappa = ab(k), g = d(k) gives (proved in the report, Prop. 1):
  (1-Phi) kappa = ab(h_t) - ab(h_u)                                  (level 1, unique since det(1-Phi) = +-1)
  g_j - t^{eta_t} sum_i sigma(g_i) J_ij = d(h_t)_j - t^kappa d(h_u)_j   (*)
  sum_i g_i (t_i - 1) = t^kappa - 1                                    (cocycle condition)
Reduction: a Phi-invariant lattice L with A = Z^r/L finite, given by an s x r matrix P over Z/q with P Phi = M P
(mod q), pi(v) = P v mod q; then sigma descends to F_l[A] (t^a -> t^{M a}).  If the reduced linear system over F_l
(unknowns g in F_l[A]^r) is inconsistent, no k exists, so u is conjugate to neither t nor t^-1 in G_W.
This is exactly twisted conjugacy in the finite quotient F/K'K^l (K = ker(F -> A)), i.e. a finite quotient
G -> (F/K'K^l) x| C_N of G (3-step solvable).

Usage:
  round34_twisted_meta.py scan FILE [QMAX] [AMAX] [ELLS]   lines "W u t ..." -> METASEP certificate lines / METANOSEP
                                                            (full system; modules with q <= QMAX, |A| <= AMAX)
  round34_twisted_meta.py scan2 FILE QMAX AMAX ELLS [QMIN]  same with the substitution-reduced system (Lemma 2 of
                                                            the report; needs invertible monodromy: fibred W only)
  round34_twisted_meta.py asc FILE QMAX AMAX ELLS           ascending HNN relators (W replaced by W^-1 if needed)
  round34_twisted_meta.py tof FILE                          old "P=" certificate lines -> canonical "f=" lines
  round34_twisted_meta.py selftest                          chain rule on random words
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round33_collins_fbc import FBC, finv, freered
import numpy as np

# ---------------- fibre data ----------------

class Fibre:
    def __init__(self, W):
        G = FBC(W)
        self.G = G; self.W = W
        # ascending case (Lemma 1.1(b) mirrored): a_M occurs once, H = F(a_m..a_{M-1}), phi injective endomorphism
        self.asc = (not G.ok) and G.asc_up
        self.ok = G.ok or self.asc
        if not self.ok:
            return
        self.r = G.rank; self.m = G.m
        r, m = self.r, self.m
        self.img = [[(i - m, e) for (i, e) in G.phi([(m + j, 1)])] for j in range(r)]
        self.Phi = np.zeros((r, r), dtype=object)
        for j in range(r):
            for (i, e) in self.img[j]:
                self.Phi[i, j] += e

    def elt(self, w):
        h, n = self.G.elt(w)
        assert n in (1, -1), (w, n)
        h = h if n == 1 else finv(h)
        return [(i - self.m, e) for (i, e) in h]

    def raw(self, w):
        """normalised raw expression of w = h x'^{+-1}: list of (height - m, exp), heights unrestricted"""
        from round33_collins_fbc import raw_elt
        L, n = raw_elt(self.G, w)
        assert n in (1, -1), (w, n)
        if self.asc and L:
            # conjugate by x'^c so that every height is >= m (then the element lies in H x'^n)
            c = max(0, self.m - min(i for i, _ in L))
            L = [(i + c, e) for (i, e) in L]
        L = L if n == 1 else finv(L)
        return [(i - self.m, e) for (i, e) in L]

    def top(self, j):
        """a_{r+j} (relative heights) as a word in a_j..a_{r+j-1}"""
        return [(i - self.m, e) for (i, e) in self.G.solve_top(j)]

    def bot(self, j):
        """a_j (relative heights) as a word in a_{j+1}..a_{r+j}"""
        return [(i - self.m, e) for (i, e) in self.G.solve_bot(j)]

    def ab_height(self, h):
        """exact abelianisation of a_h (relative height h) in Z^r: Phi^h e_0"""
        if not hasattr(self, '_abh'):
            import sympy
            self._abh = {}
            self._P = sympy.Matrix(self.r, self.r, lambda i, j: int(self.Phi[i, j]))
            self._Pi = self._P.inv()
        if h in self._abh:
            return self._abh[h]
        import sympy
        if 0 <= h < self.r:
            v = tuple(1 if k == h else 0 for k in range(self.r))
        elif h >= self.r:
            v = tuple(int(z) for z in self._P * sympy.Matrix(self.ab_height(h - 1)))
        else:
            v = tuple(int(z) for z in self._Pi * sympy.Matrix(self.ab_height(h + 1)))
        self._abh[h] = v
        return v

    def ab_raw(self, L):
        v = [0] * self.r
        for (h, e) in L:
            a = self.ab_height(h)
            for k in range(self.r):
                v[k] += e * a[k]
        return tuple(v)


def ab(L, r):
    v = [0] * r
    for (i, e) in L:
        v[i] += e
    return tuple(v)


def fox(L, r):
    """abelianised left Fox derivatives of the word L (list of (i,e), any exponents) -> list of r dicts"""
    d = [dict() for _ in range(r)]
    pos = [0] * r
    for (i, e) in L:
        if e > 0:
            for _ in range(e):
                key = tuple(pos); d[i][key] = d[i].get(key, 0) + 1
                pos[i] += 1
        else:
            for _ in range(-e):
                pos[i] -= 1
                key = tuple(pos); d[i][key] = d[i].get(key, 0) - 1
    for i in range(r):
        d[i] = {k: c for k, c in d[i].items() if c}
    return d, tuple(pos)


def apply_word_phi(F, L):
    res = []
    for (i, e) in L:
        g = list(F.img[i])
        if e < 0:
            g = finv(g); e = -e
        for _ in range(e):
            res = freered(res + g)
    return res


def matvec(M, v):
    return tuple(int(sum(M[i, j] * v[j] for j in range(len(v)))) for i in range(M.shape[0]))


def solve_kappa(F, eu, et):
    """(1-Phi) kappa = et - eu over Z (exact, via sympy)"""
    import sympy
    r = F.r
    A = sympy.Matrix(r, r, lambda i, j: (1 if i == j else 0) - int(F.Phi[i, j]))
    b = sympy.Matrix([et[i] - eu[i] for i in range(r)])
    x = A.LUsolve(b)
    if any(not xi.is_integer for xi in x):
        return None
    return tuple(int(xi) for xi in x)

# ---------------- finite Phi-module quotients A = F_q^s ----------------

def charpoly_mod(F, q):
    import sympy
    s = sympy.Symbol('s')
    M = sympy.Matrix(F.r, F.r, lambda i, j: int(F.Phi[i, j]))
    cp = M.charpoly(s).as_expr()
    fl = sympy.factor_list(cp, s, modulus=q)
    return s, M, fl


def nullspace_mod(Mat, q):
    """left null space of Mat (n x n numpy int) mod q: rows w with w Mat = 0"""
    A = (Mat.T % q).astype(np.int64)  # solve A w^T = 0
    n = A.shape[1]
    A = A.copy(); rows, cols = A.shape
    piv = []; rr = 0
    for c in range(cols):
        p = None
        for i in range(rr, rows):
            if A[i, c] % q:
                p = i; break
        if p is None:
            continue
        A[[rr, p]] = A[[p, rr]]
        A[rr] = (A[rr] * pow(int(A[rr, c]), q - 2, q)) % q
        for i in range(rows):
            if i != rr and A[i, c] % q:
                A[i] = (A[i] - A[i, c] * A[rr]) % q
        piv.append(c); rr += 1
        if rr == rows:
            break
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * cols; v[f] = 1
        for k, c in enumerate(piv):
            v[c] = int((-A[k, f]) % q)
        basis.append(v)
    return basis


def cyclic_module(F, w0, q):
    """rows w0, w0 Phi, ..., until dependence; returns P (s x r), M (s x s) with P Phi = M P mod q"""
    r = F.r
    Phi = np.array([[int(F.Phi[i, j]) for j in range(r)] for i in range(r)], dtype=np.int64)
    rows = [np.array(w0, dtype=np.int64) % q]
    while True:
        nxt = (rows[-1] @ Phi) % q
        # express nxt in span of rows?
        coeffs = in_span(rows, nxt, q)
        if coeffs is not None:
            s = len(rows)
            M = np.zeros((s, s), dtype=np.int64)
            for k in range(s - 1):
                M[k, k + 1] = 1          # row k * Phi = row k+1
            M[s - 1, :] = coeffs
            P = np.array(rows)
            assert np.all(((P @ Phi) - (M @ P)) % q == 0)
            return P, M
        rows.append(nxt)
        if len(rows) > r:
            raise Exception('cyclic module overflow')


def in_span(rows, v, q):
    """solve sum c_k rows_k = v mod q; return c or None"""
    s = len(rows); r = len(v)
    A = np.zeros((r, s + 1), dtype=np.int64)
    for k in range(s):
        A[:, k] = rows[k]
    A[:, s] = v
    A %= q
    piv = []; rr = 0
    for c in range(s):
        p = None
        for i in range(rr, r):
            if A[i, c]:
                p = i; break
        if p is None:
            continue
        A[[rr, p]] = A[[p, rr]]
        A[rr] = (A[rr] * pow(int(A[rr, c]), q - 2, q)) % q
        for i in range(r):
            if i != rr and A[i, c]:
                A[i] = (A[i] - A[i, c] * A[rr]) % q
        piv.append(c); rr += 1
    for i in range(rr, r):
        if A[i, s]:
            return None
    c = [0] * s
    for k, col in enumerate(piv):
        c[col] = int(A[k, s])
    return c


def module_candidates(F, q, amax, rng, extra_random=2):
    """list of (P, M) for Phi-invariant quotients A = F_q^s with q^s <= amax: cyclic modules generated by vectors in
    ker f(Phi^T) for irreducible factors f of the characteristic polynomial mod q (plus a few products)"""
    import sympy
    s_, Msym, fl = charpoly_mod(F, q)
    r = F.r
    out = []; seen = set()
    facs = [(sympy.Poly(f, s_, modulus=q), mult) for f, mult in fl[1]]
    Phi = np.array([[int(F.Phi[i, j]) for j in range(r)] for i in range(r)], dtype=np.int64)
    def polyeval(fpoly):
        coeffs = [int(c) % q for c in fpoly.all_coeffs()]
        R = np.zeros((r, r), dtype=np.int64)
        for c in coeffs:
            R = (R @ Phi + c * np.eye(r, dtype=np.int64)) % q
        return R
    kers = []
    for fpoly, mult in facs:
        d = fpoly.degree()
        if q ** d > amax:
            continue
        for e in range(1, mult + 1):
            if q ** (d * e) > amax:
                break
            fe = fpoly ** e
            N = nullspace_mod(polyeval(fe), q)
            kers.append((d * e, N))
    for (dim, N) in kers:
        if not N:
            continue
        cand = [N[0]] + [ [sum(rng.randrange(q) * N[k][i] for k in range(len(N))) % q for i in range(r)] for _ in range(extra_random)]
        for w0 in cand:
            if not any(w0):
                continue
            P, M = cyclic_module(F, w0, q)
            if q ** P.shape[0] > amax:
                continue
            key = (P.shape[0], tuple(map(tuple, P.tolist())))
            if key in seen:
                continue
            seen.add(key); out.append((P, M))
    return out

# ---------------- the reduced linear system ----------------

class Quot:
    def __init__(self, P, M, q):
        self.P = P; self.M = M; self.q = q; self.s = P.shape[0]
        self.N = q ** self.s
    def enc(self, a):
        x = 0
        for c in a:
            x = x * self.q + int(c) % self.q
        return x
    def dec(self, x):
        a = []
        for _ in range(self.s):
            a.append(x % self.q); x //= self.q
        return a[::-1]
    def pi(self, v):
        return self.enc((self.P @ np.array(v, dtype=np.int64)) % self.q)
    def add(self, x, y):
        a = self.dec(x); b = self.dec(y)
        return self.enc([(i + j) % self.q for i, j in zip(a, b)])


def reduce_dict(dct, Qt):
    out = {}
    for k, c in dct.items():
        a = Qt.pi(k)
        out[a] = out.get(a, 0) + c
    return out


class RedMagnus:
    """reduced Magnus map F -> A x| F_ell[A]^r on raw words (images of a_h computed through the recurrences)"""
    def __init__(self, F, Qt, ell, addt, neg):
        self.F = F; self.Qt = Qt; self.ell = ell; self.addt = addt; self.neg = neg
        r, N = F.r, Qt.N
        self.r = r; self.N = N
        self.memo = {}
        for i in range(r):
            g = np.zeros((r, N), dtype=np.int64); g[i, 0] = 1
            self.memo[i] = (Qt.pi(tuple(1 if k == i else 0 for k in range(r))), g)
        # sub[a][c] = c - a
        self.sub = np.array([[addt[c, neg[a]] for c in range(N)] for a in range(N)], dtype=np.int64)
    def mul(self, X, Y):
        a, g = X; b, h = Y
        return (self.addt[a, b], (g + h[:, self.sub[a]]) % self.ell)
    def inv(self, X):
        a, g = X
        na = self.neg[a]
        return (na, (-g[:, self.sub[na]]) % self.ell)
    def ident(self):
        return (0, np.zeros((self.r, self.N), dtype=np.int64))
    def word(self, L):
        res = self.ident()
        for (h, e) in L:
            X = self.height(h)
            if e < 0:
                X = self.inv(X); e = -e
            for _ in range(e):
                res = self.mul(res, X)
        return res
    def height(self, h):
        if h in self.memo:
            return self.memo[h]
        r = self.r
        if h >= r:
            for k in range(r, h + 1):
                if k not in self.memo:
                    self.memo[k] = self.word(self.F.top(k - r))
        else:
            for k in range(-1, h - 1, -1):
                if k not in self.memo:
                    self.memo[k] = self.word(self.F.bot(k))
        return self.memo[h]


def build_system(F, hu, ht, Qt, ell, raw=False):
    """returns (A, b) over F_ell, unknowns X[i*N + a]"""
    r = F.r; N = Qt.N; q = Qt.q
    if raw:
        eu = F.ab_raw(hu); et = F.ab_raw(ht)
    else:
        eu = ab(hu, r); et = ab(ht, r)
    kappa = solve_kappa(F, eu, et)
    if kappa is None:
        return None
    if not raw:
        du, _ = fox(hu, r); dt, _ = fox(ht, r)
    J = []
    for i in range(r):
        di, _ = fox(F.img[i], r)
        J.append([reduce_dict(di[j], Qt) for j in range(r)])
    # tables on A
    addt = np.zeros((N, N), dtype=np.int64)
    dec = [np.array(Qt.dec(x), dtype=np.int64) for x in range(N)]
    for x in range(N):
        for y in range(N):
            addt[x, y] = Qt.enc((dec[x] + dec[y]) % q)
    Mact = [Qt.enc((Qt.M @ dec[x]) % q) for x in range(N)]
    eta = Qt.pi(et); kap = Qt.pi(kappa)
    ei = [Qt.pi(tuple(1 if k == i else 0 for k in range(r))) for i in range(r)]
    neg = [Qt.enc((-dec[x]) % q) for x in range(N)]
    nunk = r * N
    if raw:
        RM = RedMagnus(F, Qt, ell, addt, neg)
        au, DU = RM.word(hu); at, DT = RM.word(ht)
        assert au == Qt.pi(eu) and at == Qt.pi(et)
    # (*) component j, monomial c:  X[j][c] - sum_{i,a,b: eta + M a + b = c} J_ij[b] X[i][a] = dt_j[c] - (t^kappa du_j)[c]
    Aeq = np.zeros((r * N + N, nunk), dtype=np.int64)
    beq = np.zeros(r * N + N, dtype=np.int64)
    for j in range(r):
        for c in range(N):
            Aeq[j * N + c, j * N + c] += 1
        for i in range(r):
            for bb, coef in J[i][j].items():
                if coef % ell == 0:
                    continue
                for a in range(N):
                    c = addt[addt[eta, Mact[a]], bb]
                    Aeq[j * N + c, i * N + a] -= coef
        if raw:
            for c in range(N):
                beq[j * N + c] += DT[j, c]
                beq[j * N + addt[kap, c]] -= DU[j, c]
        else:
            rd = reduce_dict(dt[j], Qt)
            for c, co in rd.items():
                beq[j * N + c] += co
            ru = reduce_dict(du[j], Qt)
            for c, co in ru.items():
                beq[j * N + addt[kap, c]] -= co
    # cocycle: sum_i X[i][c - e_i] - X[i][c] = [c = kappa] - [c = 0]
    base = r * N
    for i in range(r):
        for a in range(N):
            Aeq[base + addt[a, ei[i]], i * N + a] += 1
            Aeq[base + a, i * N + a] -= 1
    beq[base + kap] += 1
    beq[base + 0] -= 1
    return Aeq % ell, beq % ell


def consistent_mod(A, b, ell):
    """Gaussian elimination over F_ell on [A|b]; returns True if consistent"""
    M = np.concatenate([A, b.reshape(-1, 1)], axis=1).astype(np.int64) % ell
    rows, cols = M.shape
    ncol = cols - 1
    rr = 0
    for c in range(ncol):
        nz = np.nonzero(M[rr:, c])[0]
        if len(nz) == 0:
            continue
        p = rr + nz[0]
        if p != rr:
            M[[rr, p]] = M[[p, rr]]
        inv = pow(int(M[rr, c]), ell - 2, ell)
        M[rr] = (M[rr] * inv) % ell
        col = M[:, c].copy(); col[rr] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            M[nzr] = (M[nzr] - np.outer(col[nzr], M[rr])) % ell
        rr += 1
        if rr == rows:
            break
    # inconsistent iff some row has zero A-part and nonzero b
    zero_rows = ~np.any(M[:, :ncol], axis=1)
    return not np.any(M[zero_rows, ncol])


def test_half(W, u, t, qs=(2, 3, 5, 7, 11, 13), amax=64, ells=(2, 3, 5, 7), seed=1, F=None, maxunk=2500):
    if F is None:
        F = Fibre(W)
    if not F.ok:
        return 'NOTFIB', None
    hu = F.raw(u); ht = F.raw(t)
    rng = random.Random(seed)
    tried = 0
    for q in qs:
        for (P, M) in module_candidates(F, q, amax, rng):
            Qt = Quot(P, M, q)
            if F.r * Qt.N > maxunk:
                continue
            for ell in ells:
                sysm = build_system(F, hu, ht, Qt, ell, raw=True)
                if sysm is None:
                    return 'L1OBS', None
                tried += 1
                if not consistent_mod(sysm[0], sysm[1], ell):
                    return 'SEP', (q, P, M, ell)
    return 'NOSEP', tried


def reduced_consistent(F, hu, ht, Qt, ell):
    """same system as build_system(raw=True), solved after eliminating g_0..g_{r-2}: by (*), for j < r-1,
    g_j = rhs_j + t^eta sigma(g_{j-1}) + t^eta sigma(g_{r-1}) J_{r-1,j}, so every g_j is an affine function of
    X = g_{r-1}; what remains is (*) for j = r-1 and the cocycle condition: 2N equations in N unknowns."""
    r = F.r; N = Qt.N; q = Qt.q
    eu = F.ab_raw(hu); et = F.ab_raw(ht)
    kappa = solve_kappa(F, eu, et)
    if kappa is None:
        return None
    dec = [np.array(Qt.dec(x), dtype=np.int64) for x in range(N)]
    pw = np.array([q ** (Qt.s - 1 - k) for k in range(Qt.s)], dtype=np.int64)
    D = np.array(dec)                                    # N x s
    addt = ((D[:, None, :] + D[None, :, :]) % q) @ pw    # N x N
    neg = ((-D) % q) @ pw
    sA = ((D @ Qt.M.T) % q) @ pw                          # index of M a
    sAinv = np.empty(N, dtype=np.int64); sAinv[sA] = np.arange(N)
    sub = addt[:, neg].T if False else np.array([addt[:, neg[c]] for c in range(N)])   # sub[c][b] = b - c
    RM = RedMagnus(F, Qt, ell, addt, neg)
    au, DU = RM.word(hu); at, DT = RM.word(ht)
    eta = Qt.pi(et); kap = Qt.pi(kappa)
    ei = [Qt.pi(tuple(1 if k == i else 0 for k in range(r))) for i in range(r)]
    Jlast = fox(F.img[r - 1], r)[0]
    Jl = [reduce_dict(Jlast[j], Qt) for j in range(r)]
    def T(c, C):       # shift rows by c
        return C[sub[c]]
    def Sig(C):
        return C[sAinv]
    def Mul(Jd, C):
        out = np.zeros_like(C)
        for bb, co in Jd.items():
            if co % ell:
                out = (out + co * C[sub[bb]]) % ell
        return out
    I = np.eye(N, dtype=np.int64)
    rhs = [(DT[j] - DU[j][sub[kap]]) % ell for j in range(r)]
    Cs = []; ds = []
    SX = [T(eta, Mul(Jl[j], Sig(I))) % ell for j in range(r)]
    C = SX[0]; d = rhs[0] % ell
    Cs.append(C); ds.append(d)
    for j in range(1, r):
        C = (T(eta, Sig(C)) + SX[j]) % ell
        d = (rhs[j] + T(eta, Sig(d.reshape(-1, 1))).reshape(-1)) % ell
        Cs.append(C); ds.append(d)
    A1 = (I - Cs[r - 1]) % ell; b1 = ds[r - 1] % ell
    A2 = np.zeros((N, N), dtype=np.int64); b2 = np.zeros(N, dtype=np.int64)
    for j in range(r):
        A2 = (A2 + T(ei[j], Cs[j]) - Cs[j]) % ell
        b2 = (b2 - (T(ei[j], ds[j].reshape(-1, 1)).reshape(-1) - ds[j])) % ell
    b2[kap] += 1; b2[0] -= 1
    A = np.concatenate([A1, A2]) % ell; b = np.concatenate([b1, b2 % ell]) % ell
    return consistent_mod(A, b, ell)


def test_half_fast(W, u, t, qs, amax, ells, seed=1, F=None, maxN=1024, extra_random=2):
    if F is None:
        F = Fibre(W)
    if not F.ok:
        return 'NOTFIB', None
    hu = F.raw(u); ht = F.raw(t)
    rng = random.Random(seed)
    tried = 0
    for q in qs:
        for (P, M) in module_candidates(F, q, amax, rng, extra_random=extra_random):
            Qt = Quot(P, M, q)
            if Qt.N > maxN:
                continue
            for ell in ells:
                res = reduced_consistent(F, hu, ht, Qt, ell)
                if res is None:
                    return 'L1OBS', None
                tried += 1
                if not res:
                    return 'SEP', (q, P, M, ell)
    return 'NOSEP', tried


def fpoly_from_M(M, q):
    """f(s) = s^d - sum_j M[d-1, j] s^j: minimal polynomial of the generating row w0 under w -> w Phi"""
    d = M.shape[0]
    return [int((-M[d - 1, j]) % q) for j in range(d)] + [1]


def cert_line(W, u, t, info):
    q, P, M, ell = info
    f = fpoly_from_M(M, q)
    return 'METASEP %s %s %s q=%d f=%s ell=%d P=%s' % (W, u, t, q, ','.join(map(str, f)), ell,
                                                     ';'.join(','.join(str(int(x)) for x in row) for row in P))


def to_f_line(line, cache):
    """recompute f from the P field of an older METASEP line (rows w0, w0 Phi, ...)"""
    fs = line.split(); W, u, t = fs[1:4]
    kv = dict(z.split('=', 1) for z in fs[4:])
    q = int(kv['q']); ell = int(kv['ell'])
    P = np.array([[int(x) for x in row.split(',')] for row in kv['P'].split(';')], dtype=np.int64)
    if W not in cache:
        cache[W] = Fibre(W)
    F = cache[W]
    P2, M = cyclic_module(F, list(P[0]), q)
    assert np.array_equal(P2 % q, P % q)
    return cert_line(W, u, t, (q, P, M, ell))


def selftest(W='xxxxyXXyxyy', trials=20):
    F = Fibre(W); r = F.r; rng = random.Random(5)
    for _ in range(trials):
        L = [(rng.randrange(r), rng.choice((1, -1))) for _ in range(rng.randrange(1, 12))]
        L = freered(L)
        dL, aL = fox(L, r)
        pL = apply_word_phi(F, L)
        dP, aP = fox(pL, r)
        assert aP == matvec(F.Phi, aL)
        # chain rule
        Jf = [fox(F.img[i], r)[0] for i in range(r)]
        for j in range(r):
            acc = {}
            for i in range(r):
                for k1, c1 in dL[i].items():
                    s1 = matvec(F.Phi, k1)
                    for k2, c2 in Jf[i][j].items():
                        kk = tuple(a + b for a, b in zip(s1, k2))
                        acc[kk] = acc.get(kk, 0) + c1 * c2
            acc = {k: c for k, c in acc.items() if c}
            assert acc == dP[j], ('chain rule fails', j)
    print('selftest ok: chain rule on', trials, 'random words, rank', r)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'selftest':
        selftest()
    elif mode == 'scan2':
        fn = sys.argv[2]
        qmax = int(sys.argv[3]); amax = int(sys.argv[4])
        ells = tuple(int(z) for z in sys.argv[5].split(','))
        qmin = int(sys.argv[6]) if len(sys.argv) > 6 else 2
        import sympy
        qs = [p for p in sympy.primerange(qmin, qmax + 1)]
        cache = {}
        for line in open(fn):
            f = line.split()
            if not f or f[0].startswith('#'):
                continue
            W, u, t = f[:3]
            if W not in cache:
                cache[W] = Fibre(W)
            st, info = test_half_fast(W, u, t, qs=qs, amax=amax, ells=ells, F=cache[W], maxN=amax)
            if st == 'SEP':
                print(cert_line(W, u, t, info), flush=True)
            else:
                print('META' + st, W, u, t, info, flush=True)
    elif mode == 'asc':
        # ascending relators: full system (sigma need not be invertible); W replaced by W^-1 if a_m (not a_M) is unique
        from round33_collins_fbc import inv as winv
        fn = sys.argv[2]; qmax = int(sys.argv[3]); amax = int(sys.argv[4])
        ells = tuple(int(z) for z in sys.argv[5].split(','))
        import sympy
        qs = [p for p in sympy.primerange(2, qmax + 1)]
        for line in open(fn):
            f = line.split()
            if not f or f[0].startswith('#'):
                continue
            W, u, t = f[:3]
            G0 = FBC(W)
            W2 = W if G0.asc_up else winv(W)
            F = Fibre(W2)
            assert F.ok and F.asc, W
            st, info = test_half(W2, u, t, qs=qs, amax=amax, ells=ells, F=F, maxunk=4000)
            if st == 'SEP':
                print(cert_line(W2, u, t, info), 'asc', 'orig=' + W, flush=True)
            else:
                print('META' + st, W2, u, t, info, 'orig=' + W, flush=True)
    elif mode == 'tof':
        cache = {}
        for line in open(sys.argv[2]):
            if line.startswith('METASEP'):
                print(to_f_line(line, cache))
    elif mode == 'scan':
        fn = sys.argv[2]
        qmax = int(sys.argv[3]) if len(sys.argv) > 3 else 13
        amax = int(sys.argv[4]) if len(sys.argv) > 4 else 64
        ells = tuple(int(z) for z in sys.argv[5].split(',')) if len(sys.argv) > 5 else (2, 3, 5, 7)
        import sympy
        qs = [p for p in sympy.primerange(2, qmax + 1)]
        cache = {}
        for line in open(fn):
            f = line.split()
            if not f or f[0].startswith('#'):
                continue
            W, u, t = f[:3]
            if W not in cache:
                cache[W] = Fibre(W)
            st, info = test_half(W, u, t, qs=qs, amax=amax, ells=ells, F=cache[W])
            if st == 'SEP':
                print(cert_line(W, u, t, info), flush=True)
            else:
                print('META' + st, W, u, t, info, flush=True)
