#!/usr/bin/env python3
"""Round 34, track twisted: INDEPENDENT checker for metabelian twisted-conjugacy certificates (METASEP lines).

Shares no code with the search (round34_twisted_meta.py) or with Round 33's modules.  From the line
    METASEP W u t q=<prime> f=<c_0,...,c_d> ell=<prime> [...]
it proves "u is conjugate to neither t nor t^-1 in G_W = <x,y | W>" as follows.
 1. chi = (b,-a)/gcd for ab(W) = (a,b); a free basis (X1,Y1) of F(x,y) with chi(X1) = 1, chi(Y1) = 0 is built by
    Nielsen moves (Euclid on the chi-values), together with the inverse substitution.
 2. W is rewritten over z_i = X1^i Y1 X1^-i (cyclically).  The lowest and highest index must occur once each with
    exponent +-1 (Magnus-Moldavanskii / Brown: G_W = F x| <X1>, F free on z_lo..z_{hi-1}, phi(z_i) = z_{i+1}).
 3. u, t are rewritten as (product of z's) X1^{+-1}; an element with X1-exponent -1 is inverted (h X1^-1 is conjugate
    to the inverse of h^-1 X1).  u ~ t^{+-1} in G_W  iff  h_t = k h_u phi(k)^-1 for some k in F.
 4. A = F_q[s]/(f) with e_i -> s^i (e_i = class of z_{lo+i}); the checker verifies that this is a homomorphism of
    Z[Phi]-modules (Phi(e_i) maps to s * image(e_i)), so K = ker(F -> A) is phi-invariant.
 5. The reduced Magnus homomorphism F -> A x| F_ell[A]^r (Fox calculus) turns twisted conjugacy in the finite
    group F/K'K^ell into a linear system over F_ell (equations (*) and the cocycle condition of the report).
    The checker builds it from scratch and verifies by Gaussian elimination that it is INCONSISTENT.
Exit code 0 iff every line is valid.
"""
import sys
import numpy as np
from fractions import Fraction

INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def frred(w):
    st = []
    for c in w:
        if st and st[-1] == INVL[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def winv(w):
    return ''.join(INVL[c] for c in reversed(w))


def subst(w, img):
    return frred(''.join(img[c] for c in w))


def full_img(xw, yw):
    return {'x': xw, 'X': winv(xw), 'y': yw, 'Y': winv(yw)}


def chi_vec(W):
    a = W.count('x') - W.count('X'); b = W.count('y') - W.count('Y')
    import math
    g = math.gcd(a, b)
    return (b // g, -a // g)


def nielsen_basis(cx, cy):
    """returns (E1, E2, back): E1, E2 words in x,y forming a basis with chi(E1)=1, chi(E2)=0, and back = images of
    x, y as words in the letters x (=E1), y (=E2)."""
    E = ['x', 'y']; c = [cx, cy]
    back = {'x': 'x', 'y': 'y'}        # x, y as words in current basis letters (x = E[0], y = E[1])
    guard = 0
    while not (abs(c[0]) == 1 and c[1] == 0):
        guard += 1
        assert guard < 10000
        if c[0] == 0:
            # swap
            E = [E[1], E[0]]; c = [c[1], c[0]]
            back = {k: subst(v, full_img('y', 'x')) for k, v in back.items()}
            continue
        if c[1] == 0:
            assert abs(c[0]) == 1
            break
        if abs(c[0]) >= abs(c[1]):
            s = 1 if c[0] * c[1] > 0 else -1          # E0 <- E0 E1^{-s}
            E[0] = frred(E[0] + (winv(E[1]) if s == 1 else E[1])); c[0] -= s * c[1]
            # old E0 = new E0 * E1^s  -> in back, replace letter x by x y^s
            back = {k: subst(v, full_img('x' + ('y' if s == 1 else 'Y'), 'y')) for k, v in back.items()}
        else:
            s = 1 if c[0] * c[1] > 0 else -1          # E1 <- E1 E0^{-s}
            E[1] = frred(E[1] + (winv(E[0]) if s == 1 else E[0])); c[1] -= s * c[0]
            back = {k: subst(v, full_img('x', 'y' + ('x' if s == 1 else 'X'))) for k, v in back.items()}
    if c[0] == -1:
        E[0] = winv(E[0]); c[0] = 1
        back = {k: subst(v, full_img('X', 'y')) for k, v in back.items()}
    return E[0], E[1], back


def heights(w):
    """w in letters x (=X1), y (=Y1): list of (i, e) with z_i^e (merged), final X1-exponent"""
    h = 0; out = []
    for c in w:
        if c == 'x':
            h += 1
        elif c == 'X':
            h -= 1
        else:
            e = 1 if c == 'y' else -1
            if out and out[-1][0] == h:
                ne = out[-1][1] + e
                out.pop()
                if ne:
                    out.append((h, ne))
            else:
                out.append((h, e))
    return out, h


def inv_list(L):
    return [(i, -e) for (i, e) in reversed(L)]


class Structure:
    def __init__(self, W):
        cx, cy = chi_vec(W)
        E1, E2, back = nielsen_basis(cx, cy)
        # sanity: back substituted with E1, E2 gives x, y
        assert subst(back['x'], full_img(E1, E2)) == 'x' and subst(back['y'], full_img(E1, E2)) == 'y'
        self.back = full_img(back['x'], back['y'])
        W1 = subst(W, self.back)
        # cyclic reduction
        while len(W1) > 1 and W1[0] == INVL[W1[-1]]:
            W1 = W1[1:-1]
        R, h = heights(W1)
        assert h == 0
        while len(R) > 1 and R[0][0] == R[-1][0]:
            i = R[0][0]; e = R[0][1] + R[-1][1]; R = R[1:-1]
            if e:
                R = [(i, e)] + R
        idx = [i for i, _ in R]
        lo, hi = min(idx), max(idx)
        cl = [k for k, (i, e) in enumerate(R) if i == lo]; ch = [k for k, (i, e) in enumerate(R) if i == hi]
        self.fibred = len(cl) == 1 and abs(R[cl[0]][1]) == 1 and len(ch) == 1 and abs(R[ch[0]][1]) == 1
        # ascending case: only the highest index is unique; then H = F(z_lo..z_{hi-1}) and conjugation by X1 is an
        # injective endomorphism phi of H; G_W = <H, X1 | X1 h X1^-1 = phi(h)> (ascending HNN extension), and
        # h X1 ~ h' X1 iff h' = k h phi(k)^-1 for some k in H (proved in the report, Lemma 2.1).
        self.asc = (not self.fibred) and len(ch) == 1 and abs(R[ch[0]][1]) == 1
        self.R = R; self.lo = lo; self.hi = hi; self.r = hi - lo

    def solve(self, which, shift):
        """z_{which+shift} as a word: 'hi' -> in lower indices, 'lo' -> in higher indices (shifted relator)"""
        R = [(i + shift, e) for (i, e) in self.R]
        target = (self.hi if which == 'hi' else self.lo) + shift
        k = [j for j, (i, e) in enumerate(R) if i == target][0]
        e = R[k][1]
        rest = inv_list(R[k + 1:]) + inv_list(R[:k])   # before*z^e*after = 1  ->  z^e = before^-1 after^-1 ...
        # careful: z^e = before^{-1} * after^{-1}
        sol = inv_list(R[:k]) + inv_list(R[k + 1:])
        if e == -1:
            sol = inv_list(sol)
        return sol

    def element(self, w):
        L, n = heights(subst(w, self.back))
        assert n in (1, -1)
        if self.asc and L:
            c = max(0, self.lo - min(i for i, _ in L))     # conjugate by X1^c: all indices >= lo
            L = [(i + c, e) for (i, e) in L]
        if n == -1:
            L = inv_list(L)
        return L


# ---------- A = F_q[s]/(f) ----------

class QuotRing:
    def __init__(self, q, f):
        self.q = q; self.f = f; self.d = len(f) - 1
        assert f[-1] % q == 1
        self.N = q ** self.d
        self.elems = []
        for x in range(self.N):
            v = []; y = x
            for _ in range(self.d):
                v.append(y % q); y //= q
            self.elems.append(tuple(v))
        self.index = {v: i for i, v in enumerate(self.elems)}

    def times_s(self, v):
        # v = sum v_i s^i, multiply by s, reduce by f (monic)
        top = v[-1] if self.d else 0
        w = [0] + list(v[:-1])
        return tuple((w[i] - top * self.f[i]) % self.q for i in range(self.d))

    def spow(self, i):
        v = tuple([1] + [0] * (self.d - 1)) if self.d else tuple()
        for _ in range(i):
            v = self.times_s(v)
        return v


def check_line(line):
    f = line.split()
    assert f[0] == 'METASEP'
    W, u, t = f[1], f[2], f[3]
    kv = dict(z.split('=', 1) for z in f[4:] if '=' in z)
    q = int(kv['q']); ell = int(kv['ell']); fco = [int(c) for c in kv['f'].split(',')]
    S = Structure(W)
    if not (S.fibred or S.asc):
        return False, 'neither fibred nor ascending'
    r, lo = S.r, S.lo
    Aq = QuotRing(q, fco)
    N = Aq.N; d = Aq.d
    # basis images e_i -> s^i ; top relation: z_hi = word in z_lo..z_{hi-1}
    top0 = S.solve('hi', 0)
    abtop = [0] * r
    for (i, e) in top0:
        abtop[i - lo] += e
    img_e = [Aq.spow(i) for i in range(r)]
    # module map check: Phi(e_i) = e_{i+1} (i<r-1), Phi(e_{r-1}) = ab(top); need image(Phi e_i) = s*image(e_i)
    def img_vec(v):
        acc = [0] * d
        for i, c in enumerate(v):
            for k in range(d):
                acc[k] = (acc[k] + c * img_e[i][k]) % q
        return tuple(acc)
    for i in range(r - 1):
        if Aq.times_s(img_e[i]) != img_e[i + 1]:
            return False, 'module map'
    if Aq.times_s(img_e[r - 1]) != img_vec(abtop):
        return False, 'f does not divide the Alexander polynomial mod q'
    # integer Phi (companion) and abelianisations of z_h
    Phi = [[0] * r for _ in range(r)]
    for i in range(r - 1):
        Phi[i + 1][i] = 1
    for i in range(r):
        Phi[i][r - 1] = abtop[i]
    abz = {}
    for i in range(r):
        abz[lo + i] = tuple(1 if k == i else 0 for k in range(r))
    def ab_z(h):
        if h in abz:
            return abz[h]
        if h >= lo + r:
            prev = ab_z(h - 1)
            v = tuple(sum(Phi[a][b] * prev[b] for b in range(r)) for a in range(r))
        else:
            assert not S.asc
            # z_h from the bottom relation (in higher indices)
            v = [0] * r
            for (i, e) in S.solve('lo', h - lo):
                w = ab_z(i)
                for k in range(r):
                    v[k] += e * w[k]
            v = tuple(v)
        abz[h] = v
        return v
    # reduced Magnus images
    add = [[Aq.index[tuple((a + b) % q for a, b in zip(Aq.elems[x], Aq.elems[y]))] for y in range(N)] for x in range(N)]
    neg = [Aq.index[tuple((-a) % q for a in Aq.elems[x])] for x in range(N)]
    shift_idx = [[add[c][neg[a]] for c in range(N)] for a in range(N)]   # (t^a g)[c] = g[c-a]
    def mul(X, Y):
        a, g = X; b, h = Y
        hh = h[:, shift_idx[a]]
        return (add[a][b], (g + hh) % ell)
    def minv(X):
        a, g = X
        na = neg[a]
        return (na, (-g[:, shift_idx[na]]) % ell)
    zimg = {}
    for i in range(r):
        g = np.zeros((r, N), dtype=np.int64); g[i, 0] = 1
        zimg[lo + i] = (Aq.index[img_e[i]], g)
    def zim(h):
        if h in zimg:
            return zimg[h]
        if h >= lo + r:
            for k in range(lo + r, h + 1):
                if k not in zimg:
                    zimg[k] = word_img(S.solve('hi', k - S.hi))
        else:
            assert not S.asc
            for k in range(lo - 1, h - 1, -1):
                if k not in zimg:
                    zimg[k] = word_img(S.solve('lo', k - lo))
        return zimg[h]
    def word_img(L):
        res = (0, np.zeros((r, N), dtype=np.int64))
        for (i, e) in L:
            X = zim(i)
            if e < 0:
                X = minv(X); e = -e
            for _ in range(e):
                res = mul(res, X)
        return res
    hu = S.element(u); ht = S.element(t)
    eu = [0] * r; et = [0] * r
    for (i, e) in hu:
        w = ab_z(i)
        for k in range(r):
            eu[k] += e * w[k]
    for (i, e) in ht:
        w = ab_z(i)
        for k in range(r):
            et[k] += e * w[k]
    # kappa: (I - Phi) kappa = et - eu, exact rational elimination
    Mx = [[Fraction((1 if a == b else 0) - Phi[a][b]) for b in range(r)] + [Fraction(et[a] - eu[a])] for a in range(r)]
    for c in range(r):
        p = next(i for i in range(c, r) if Mx[i][c] != 0)
        Mx[c], Mx[p] = Mx[p], Mx[c]
        pv = Mx[c][c]
        Mx[c] = [z / pv for z in Mx[c]]
        for i in range(r):
            if i != c and Mx[i][c] != 0:
                fct = Mx[i][c]
                Mx[i] = [a - fct * b for a, b in zip(Mx[i], Mx[c])]
    kappa = [Mx[i][r] for i in range(r)]
    if any(k.denominator != 1 for k in kappa):
        return True, 'level-1 obstruction (kappa not integral)'
    kappa = [int(k) for k in kappa]
    au, DU = word_img(hu); at, DT = word_img(ht)
    pik = Aq.index[img_vec([k % q for k in kappa])]
    pet = Aq.index[img_vec([k % q for k in et])]
    assert at == pet and au == Aq.index[img_vec([k % q for k in eu])]
    # Jacobian of phi in the fibre basis: phi(z_{lo+i}) = z_{lo+i+1}, phi(z_{hi-1}) = top0
    def fox_red(L):
        """reduced Fox derivatives of a word in the basis z_lo..z_{hi-1} (indices lo..hi-1 only)"""
        D = np.zeros((r, N), dtype=np.int64)
        pos = 0   # index in A of the prefix image
        for (i, e) in L:
            k = i - lo
            assert 0 <= k < r
            for _ in range(abs(e)):
                if e > 0:
                    D[k, pos] += 1
                    pos = add[pos][Aq.index[img_e[k]]]
                else:
                    pos = add[pos][neg[Aq.index[img_e[k]]]]
                    D[k, pos] -= 1
        return D % ell
    J = []
    for i in range(r):
        if i < r - 1:
            Ji = np.zeros((r, N), dtype=np.int64); Ji[i + 1, 0] = 1
        else:
            Ji = fox_red(top0)
        J.append(Ji)
    sA = [Aq.index[Aq.times_s(Aq.elems[a])] for a in range(N)]   # sigma on A: multiplication by s
    want_full = MODE in ('full', 'both') or (MODE == 'auto' and (r + 1) * N <= 3000)
    want_red = MODE in ('reduced', 'both') or (MODE == 'auto' and (r + 1) * N > 3000)
    res_red = None
    if want_red:
        res_red = reduced_inconsistent(r, N, ell, add, sA, pet, pik, J, DU, DT, [Aq.index[img_e[i]] for i in range(r)])
        if not want_full:
            return res_red[0], res_red[1]
    nun = r * N; neq = r * N + N
    A = np.zeros((neq, nun), dtype=np.int64); b = np.zeros(neq, dtype=np.int64)
    # equation (*): g_j - t^{eta_t} sum_i sigma(g_i) J_ij = DT_j - t^kappa DU_j
    for j in range(r):
        for c in range(N):
            A[j * N + c, j * N + c] += 1
            b[j * N + c] += DT[j, c]
            b[j * N + add[pik][c]] -= DU[j, c]
        for i in range(r):
            for bb in range(N):
                co = J[i][j, bb]
                if co == 0:
                    continue
                for a in range(N):
                    c = add[add[pet][sA[a]]][bb]
                    A[j * N + c, i * N + a] -= co
    # cocycle: sum_i g_i (t^{e_i} - 1) = t^kappa - 1
    for i in range(r):
        ei = Aq.index[img_e[i]]
        for a in range(N):
            A[r * N + add[a][ei], i * N + a] += 1
            A[r * N + a, i * N + a] -= 1
    b[r * N + pik] += 1
    b[r * N + 0] -= 1
    A %= ell; b %= ell
    rk_A = rank_mod(A, ell); rk_Ab = rank_mod(np.concatenate([A, b.reshape(-1, 1)], axis=1), ell)
    full = (rk_Ab > rk_A)
    if res_red is not None and res_red[0] != full:
        return False, 'full and reduced systems disagree'
    return full, 'ranks %d %d (r=%d, |A|=%d)%s' % (rk_A, rk_Ab, r, N, '' if res_red is None else ' reduced agrees')


def reduced_inconsistent(r, N, ell, add, sA, pet, pik, J, DU, DT, eidx):
    """The equations (*)_j for j = 0..r-2 express g_j uniquely through X = g_{r-1}:
         g_j = rhs_j + t^eta sigma(g_{j-1}) + t^eta sigma(X) J_{r-1,j}   (g_{-1} := 0),
    because J_ij = delta_{j,i+1} for i < r-1.  Substituting into (*)_{r-1} and the cocycle condition leaves
    2N equations in the N unknowns X; the full system is solvable iff this one is.  Operators are built as
    explicit N x N matrices (float64 BLAS products, exact since all entries are < 2^53), reduced mod ell."""
    def perm_matrix(images):        # column a -> row images[a]
        Pm = np.zeros((N, N)); Pm[images, np.arange(N)] = 1.0
        return Pm
    Tm = lambda c: perm_matrix([add[a][c] for a in range(N)])
    S = perm_matrix(sA)
    Teta = Tm(pet)
    def multJ(row):                 # multiplication by sum_b row[b] t^b
        Mm = np.zeros((N, N))
        for bb in range(N):
            if row[bb] % ell:
                Mm += (row[bb] % ell) * Tm(bb)
        return Mm
    mod = lambda Mm: np.mod(np.rint(Mm), ell)
    rhs = []
    for j in range(r):
        v = np.array(DT[j] % ell, dtype=float)
        v = v - Tm(pik) @ np.array(DU[j] % ell, dtype=float)
        rhs.append(np.mod(v, ell))
    TS = mod(Teta @ S)
    Cs = []; ds = []
    C = np.zeros((N, N)); dvec = np.zeros(N)
    for j in range(r):
        SX = mod(Teta @ multJ(J[r - 1][j]) @ S)
        if j == 0:
            C = SX; dvec = rhs[0]
        else:
            C = mod(TS @ C + SX); dvec = np.mod(rhs[j] + TS @ dvec, ell)
        Cs.append(C); ds.append(dvec)
    # (*)_{r-1}: X = C_{r-1} X + d_{r-1};  cocycle: sum_j (T_{e_j} - 1) g_j = d_kappa - d_0 with g_{r-1} = X
    A1 = mod(np.eye(N) - Cs[r - 1]); b1 = np.mod(ds[r - 1], ell)
    A2 = np.zeros((N, N)); b2 = np.zeros(N)
    for j in range(r):
        Te = Tm(eidx[j]) - np.eye(N)
        Cj = np.eye(N) if j == r - 1 else Cs[j]
        dj = np.zeros(N) if j == r - 1 else ds[j]
        A2 = A2 + Te @ Cj
        b2 = b2 - Te @ dj
    b2[pik] += 1; b2[0] -= 1
    A2 = mod(A2); b2 = np.mod(np.rint(b2), ell)
    A = np.concatenate([A1, A2]).astype(np.int64); b = np.concatenate([b1, b2]).astype(np.int64)
    rk_A = rank_mod(A, ell); rk_Ab = rank_mod(np.concatenate([A, b.reshape(-1, 1)], axis=1), ell)
    return rk_Ab > rk_A, 'reduced ranks %d %d (r=%d, |A|=%d)' % (rk_A, rk_Ab, r, N)


def rank_mod(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    rk = 0
    for c in range(cols):
        if rk == rows:
            break
        piv = np.nonzero(M[rk:, c])[0]
        if len(piv) == 0:
            continue
        pr = rk + piv[0]
        if pr != rk:
            M[[rk, pr]] = M[[pr, rk]]
        M[rk] = (M[rk] * pow(int(M[rk, c]), p - 2, p)) % p
        below = np.nonzero(M[rk + 1:, c])[0] + rk + 1
        if len(below):
            M[below] = (M[below] - np.outer(M[below, c], M[rk])) % p
        rk += 1
    return rk


MODE = 'auto'

if __name__ == '__main__':
    if len(sys.argv) > 2:
        MODE = sys.argv[2]          # auto | full | reduced | both
    good = bad = 0
    for line in open(sys.argv[1]):
        if not line.startswith('METASEP'):
            continue
        ok, info = check_line(line.strip())
        fs = line.split()
        print('VALID' if ok else 'INVALID', fs[1], fs[2], fs[3], info, flush=True)
        if ok:
            good += 1
        else:
            bad += 1
    print('# METACHECK valid', good, 'invalid', bad)
    sys.exit(0 if bad == 0 else 1)
