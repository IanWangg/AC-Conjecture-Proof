#!/usr/bin/env python3
"""Round 43, track kfree: INDEPENDENT replay of the Round 42 SU(3) K-free grid certificates.

Written from scratch in Round 43.  It reads only the certificate data (token words W, u, v; chart coefficients s0;
gauge rows t; cell edges e1, e2; per box: i, j, thc, xic, V, r) and imports NO round42 module.

The system (Round 42 kfree section 1.1, re-implemented): x -> A(theta) = diag(e^{i theta1}, e^{i theta2},
e^{-i(theta1+theta2)}), z -> C(phi) (same form), y -> Y = exp(S0) exp(S(s)), S(c) = sum_k c_k G_k with the basis
G_0 = E01-E10, G_1 = i(E01+E10), G_2 = E02-E20, G_3 = i(E02+E20), G_4 = E12-E21, G_5 = i(E12+E21),
G_6 = diag(i,-i,0), G_7 = diag(0,i,-i); unknowns xi = (phi1, phi2, s0..s7); equations F (10): Re/Im of P01, P02,
P12 with P = (W - W^*)/2, Im(W00 - W11), Im(W11 - W22), and the gauge rows t_a . s.  If F = 0 and Re tr W > 2.5
then W = I (all eigenvalues of the unitary W have the same imaginary part and real part > 1/2; det W = 1).

What is verified (for each certificate):
  Every cell [e1[i], e1[i+1]] x [e2[j], e2[j+1]] is covered by S x S theta-sub-boxes Theta_k = theta_k + [-h_k, h_k]^2
  (covering checked in exact rational arithmetic).  For each sub-box, with box variables
  d = (dtheta1, dtheta2, eta0..eta9), theta = theta_k + dtheta, xi = xic + V (theta - thc) + eta, |eta| <= r:
   (K) parametric Krawczyk test with the sub-box's own preconditioner C_k = inv(mid Jacobian at the centre):
       Km +- Kr  :=  -C_k G_k + (I - C_k J_k) [-r, r]   must lie strictly inside (-r, r), where
       G_k encloses g(theta) = F(theta, xic + V (theta - thc)) on Theta_k by a second-order Taylor form
           (centre value and gradient as tight balls, Hessian enclosed over the box), and
       J_k encloses dF/deta on Theta_k x [-r, r] by a mean-value form (centre Jacobian as a tight ball, second
           derivatives enclosed over the box).
       => for every theta in Theta_k there is exactly one zero of F(theta, .) in the slanted box
          E(theta) = xic + V (theta - thc) + [-r, r]; it lies in xic + V (theta - thc) + (Km +- Kr).
   (S) |tr u - tr v| > 0, |tr u - conj tr v| > 0, Re tr W > 2.5 on the whole sub-box x [-r, r] (mean-value form).
  (G) gluing: on every interior edge, for every sub-box of one side touching the edge, its solution enclosure lies
      strictly inside the slanted box of the other side (exact rational arithmetic at the end points of each edge
      piece; the expression is affine in theta).  Uniqueness glues the local solutions into one continuous branch
      over R = [e1[0], e1[nb]] x [e2[0], e2[nb]] (implicit function theorem for continuity).
  (PM) lo_1 = min phi_1 on theta_1 = e1[0], hi_1 = max phi_1 on theta_1 = e1[nb], lo_2, hi_2 likewise (exact
      rationals), K0 = max_j ceil((2 pi + hi_j - lo_j) / w_j) with a rational upper bound of 2 pi.
  For every K >= K0 the Poincare-Miranda lemma (Round 42 kfree 1.2) gives theta* with K theta* - phi(theta*) in
  2 pi Z^2, so x -> A(theta*), y -> Y(s(theta*)) is a representation of G_K into SU(3) with
  tr rho(u) not in {tr rho(v), conj tr rho(v)}; Lean KFreeTrace.not_QC_tokens gives: u is not conjugate to v^{+-1}.

Arithmetic (own implementation):
  * 3x3 complex matrices as balls (float midpoint M, spectral-norm radius rho) with second-order jets (value,
    first and second partial derivatives in the box variables; each component is a ball valid on the whole box,
    midpoints = values at the centre), product rule in ball form.  True values of all word factors are exactly
    unitary (used for value products: ||B|| = 1, ||M_A|| <= 1 + rho_A); other norms: rigorous upper bounds.
  * rounding: IEEE double, round to nearest.  A 3x3 complex product (numpy, any summation order, with or without
    FMA) satisfies |fl(AB) - AB| <= GD |A||B| entrywise, GD = 1e-15 >= sqrt(2) gamma_5 (Higham, Accuracy and
    Stability of Numerical Algorithms, Lemma 3.5, Thm 3.4); real dot products of length <= 11: G11 = 4e-15 >=
    gamma_12; every computed radius is multiplied by GROW = 1 + 1e-12.
  * e^{i c} at the float centres: mpmath (100 bits), rounded to double (error <= EX = 3e-16).  Chart
    Y0 = exp(S0): mpmath interval arithmetic (mpmath.iv, 200 bits) with the series tail.  exp(S(s)): series of
    jets with the standard tail bounds for value, first and second derivatives.
  * gluing, face ranges and K0: exact rational arithmetic (fractions.Fraction) on the float data.

Usage: python3 round43_kfree_ballcheck.py CERT.json [--sub S] [--retry 2,3,4] [--boxes a:b] [--perbox OUT.jsonl]
                                         [--rect i0:i1,j0:j1]   (certify only that sub-rectangle of cells)
"""
import sys, json, math, time, argparse
from collections import Counter
from fractions import Fraction
import numpy as np
import mpmath

U = 2.0 ** -53
GD = 1e-15
G11 = 4e-15
GROW = 1.0 + 1e-12
EX = 3e-16
TWO_PI_UP = Fraction(6283185307179586477, 10 ** 18)   # 2 pi = 6.283185307179586476925... < this


# ---------------------------------------------------------------- rigorous helpers
def fro(M):
    """upper bound of the Frobenius norm (>= spectral norm) over the last two axes of a complex array"""
    return np.sqrt((M.real ** 2 + M.imag ** 2).sum(axis=(-1, -2))) * (1 + 1e-13)


def fron(E):
    return np.sqrt((E ** 2).sum(axis=(-1, -2))) * (1 + 1e-13)


def n2(M):
    """upper bound of the spectral norm: ||M||_2^2 = lambda_max(M^H M) <= ||M^H M||_inf"""
    aM = np.abs(M) * (1 + 1e-15)
    H = np.conj(np.swapaxes(M, -1, -2)) @ M
    err = GD * (np.swapaxes(aM, -1, -2) @ aM) * (1 + 1e-13)
    inf = ((np.abs(H) * (1 + 1e-15) + err).sum(axis=-1)).max(axis=-1) * (1 + 1e-13)
    return np.minimum(fro(M), np.sqrt(inf) * (1 + 1e-13))


def mm(A, B):
    """float product (broadcast over leading axes) and a bound of the spectral norm of its rounding error"""
    return A @ B, GD * fron(np.abs(A) @ np.abs(B)) * (1 + 1e-13)


def sym(X):
    return np.swapaxes(X, 1, 2)


class Jet:
    """N points of a batch, P box variables.  m0 (N,3,3), m1 (N,P,3,3), m2 (N,P,P,3,3) or None (first order);
    radii r0 (N,), r1 (N,P), r2 (N,P,P): for every point of the box the true value / partial derivatives lie in the
    spectral-norm balls around the midpoints.  unit: the true value is unitary everywhere on the box."""
    __slots__ = ('m0', 'm1', 'm2', 'r0', 'r1', 'r2', 'unit')

    def __init__(self, m0, m1, m2, r0, r1, r2, unit):
        self.m0, self.m1, self.m2, self.r0, self.r1, self.r2, self.unit = m0, m1, m2, r0, r1, r2, unit

    def H(self):
        t = lambda M: None if M is None else np.conj(np.swapaxes(M, -1, -2))
        return Jet(t(self.m0), t(self.m1), t(self.m2), self.r0, self.r1, self.r2, self.unit)

    def cj(self):
        c = lambda M: None if M is None else np.conj(M)
        return Jet(c(self.m0), c(self.m1), c(self.m2), self.r0, self.r1, self.r2, self.unit)


def jmul(A, B):
    a0, b0 = A.m0, B.m0
    c0, e0 = mm(a0, b0)
    nA0 = n2(a0)
    if A.unit:
        nA0 = np.minimum(nA0, (1.0 + A.r0) * (1 + 1e-15))
    nB = np.ones_like(B.r0) if B.unit else (n2(b0) + B.r0) * (1 + 1e-15)
    r0 = (A.r0 * nB + nA0 * B.r0 + e0) * GROW
    x1, f1 = mm(A.m1, b0[:, None])
    x2, f2 = mm(a0[:, None], B.m1)
    c1 = x1 + x2
    nA1, nB1 = n2(A.m1), n2(B.m1)
    r1 = (A.r1 * nB[:, None] + nA1 * B.r0[:, None] + A.r0[:, None] * (nB1 + B.r1) + nA0[:, None] * B.r1
          + f1 + f2 + U * fro(c1) * 1.01) * GROW
    c2 = r2 = None
    if A.m2 is not None:
        y1, g1 = mm(A.m2, b0[:, None, None])                     # A_pq B_0
        y4, g4 = mm(a0[:, None, None], B.m2)                     # A_0 B_pq
        x, gx = mm(A.m1[:, :, None], B.m1[:, None, :])           # A_p B_q
        s1 = y1 + y4
        s2 = x + sym(x)
        c2 = s1 + s2
        nA2, nB2 = n2(A.m2), n2(B.m2)
        rnd = g1 + g4 + gx + sym(gx) + U * (fro(s1) + fro(s2) + fro(c2)) * 1.01
        t2 = A.r1[:, :, None] * (nB1 + B.r1)[:, None, :] + nA1[:, :, None] * B.r1[:, None, :]
        r2 = (A.r2 * nB[:, None, None] + nA2 * B.r0[:, None, None] + t2 + sym(t2)
              + A.r0[:, None, None] * (nB2 + B.r2) + nA0[:, None, None] * B.r2 + rnd) * GROW
    return Jet(c0, c1, c2, r0, r1, r2, A.unit and B.unit)


def jadd(A, B):
    m0, m1 = A.m0 + B.m0, A.m1 + B.m1
    r0 = (A.r0 + B.r0 + U * fro(m0) * 1.01) * GROW
    r1 = (A.r1 + B.r1 + U * fro(m1) * 1.01) * GROW
    m2 = r2 = None
    if A.m2 is not None:
        m2 = A.m2 + B.m2
        r2 = (A.r2 + B.r2 + U * fro(m2) * 1.01) * GROW
    return Jet(m0, m1, m2, r0, r1, r2, False)


def jdiv(A, k):
    m0, m1 = A.m0 / k, A.m1 / k
    r0 = (A.r0 / k + U * fro(m0) * 1.01) * GROW
    r1 = (A.r1 / k + U * fro(m1) * 1.01) * GROW
    m2 = r2 = None
    if A.m2 is not None:
        m2 = A.m2 / k
        r2 = (A.r2 / k + U * fro(m2) * 1.01) * GROW
    return Jet(m0, m1, m2, r0, r1, r2, False)


def jconst(M, rad, N, P, second, unit):
    m0 = np.broadcast_to(M, (N, 3, 3)).astype(complex)
    m2 = np.zeros((N, P, P, 3, 3), complex) if second else None
    r2 = np.zeros((N, P, P)) if second else None
    return Jet(m0, np.zeros((N, P, 3, 3), complex), m2, np.full(N, float(rad)), np.zeros((N, P)), r2, unit)


def jexp(S):
    """S: jet of a traceless anti-Hermitian, affine (S_pq = 0) matrix function; returns the jet of exp(S)"""
    N, P = S.m1.shape[:2]
    second = S.m2 is not None
    rho = float(((n2(S.m0) + S.r0) * (1 + 1e-15)).max()) * GROW
    sig = (n2(S.m1) + S.r1) * (1 + 1e-15)                       # >= ||dS/dd_q|| on the box
    n = 4
    while not (rho ** (n + 1) / math.factorial(n + 1) < 1e-19 and rho < n / 2.0):
        n += 1
    R = jconst(np.eye(3), 0.0, N, P, second, False)
    T = jconst(np.eye(3), 0.0, N, P, second, False)
    for k in range(1, n + 1):
        T = jdiv(jmul(T, S), k)
        R = jadd(R, T)
    remv = rho ** (n + 1) / math.factorial(n + 1) / (1 - rho / (n + 2))
    remd = rho ** n / math.factorial(n) / (1 - rho / (n + 1))
    remdd = rho ** (n - 1) / math.factorial(n - 1) / (1 - rho / n)
    R.r0 = (R.r0 + remv) * GROW
    R.r1 = (R.r1 + remd * sig) * GROW
    if second:
        R.r2 = (R.r2 + remdd * sig[:, :, None] * sig[:, None, :]) * GROW
    R.unit = True
    return R


# ---------------------------------------------------------------- building blocks
def expi_mp(c):
    """float approximations of e^{i c} for a float array c (mpmath, 100 bits): |result - e^{ic}| <= EX"""
    out = np.empty(c.shape, complex)
    o = out.reshape(-1)
    with mpmath.workprec(100):
        for k, x in enumerate(c.reshape(-1)):
            xm = mpmath.mpf(float(x))
            o[k] = complex(float(mpmath.cos(xm)), float(mpmath.sin(xm)))
    return out


def jdiag(ct, ce, ee, L, Le, w, second):
    """diag(e^{i f_1}, e^{i f_2}, e^{i f_3}), f_j(d) = c_j + sum_q L_jq d_q, |d_q| <= w_q.  ct (N,3) float centres,
    ce (N,3) bounds of |c_j - ct_j|, ee (N,3) float values of e^{i ct} (error <= EX), L (N,3,P) float coefficients
    with |L_true - L| <= Le, w (N,P)."""
    N, P = L.shape[0], L.shape[2]
    aL = np.abs(L)
    delta = (((aL + Le) * w[:, None, :]).sum(axis=2)) * (1 + 1e-13)
    rad = (ce + delta + EX) * (1 + 1e-13)               # >= |e^{i f_j(d)} - ee_j| on the box
    m0 = np.zeros((N, 3, 3), complex)
    m1 = np.zeros((N, P, 3, 3), complex)
    for jj in range(3):
        m0[:, jj, jj] = ee[:, jj]
        m1[:, :, jj, jj] = (1j * L[:, jj, :]) * ee[:, jj][:, None]
    r0 = rad.max(axis=1) * GROW
    dev1 = Le + aL * rad[:, :, None] + 2 * U * aL * 1.01               # (N,3,P)
    r1 = dev1.max(axis=1) * GROW
    m2 = r2 = None
    if second:
        m2 = np.zeros((N, P, P, 3, 3), complex)
        LL = L[:, :, :, None] * L[:, :, None, :]                          # (N,3,P,P)
        aLL = np.abs(LL)
        for jj in range(3):
            m2[:, :, :, jj, jj] = -LL[:, jj] * ee[:, jj][:, None, None]
        dLL = Le[:, :, :, None] * (aL + Le)[:, :, None, :] + aL[:, :, :, None] * Le[:, :, None, :] + 4 * U * aLL
        dev2 = dLL + aLL * (1 + 1e-13) * rad[:, :, None, None] + 2 * U * aLL * 1.01
        r2 = dev2.max(axis=1) * GROW
    return Jet(m0, m1, m2, r0, r1, r2, True)


def smat(c):
    """S(c) = sum_k c_k G_k; c (..., 8) floats; the one rounded entry is (1,1) = i (c7 - c6)"""
    S = np.zeros(c.shape[:-1] + (3, 3), complex)
    S[..., 0, 0] = 1j * c[..., 6]
    S[..., 0, 1] = c[..., 0] + 1j * c[..., 1]
    S[..., 1, 0] = -c[..., 0] + 1j * c[..., 1]
    S[..., 0, 2] = c[..., 2] + 1j * c[..., 3]
    S[..., 2, 0] = -c[..., 2] + 1j * c[..., 3]
    S[..., 1, 2] = c[..., 4] + 1j * c[..., 5]
    S[..., 2, 1] = -c[..., 4] + 1j * c[..., 5]
    S[..., 1, 1] = 1j * (c[..., 7] - c[..., 6])
    S[..., 2, 2] = -1j * c[..., 7]
    return S, U * np.abs(c[..., 7] - c[..., 6]) * 1.01


def gnorm(a):
    """upper bound of ||sum_k c_k G_k||_2 when |c_k| <= a_k"""
    fr = np.sqrt(2 * (a[..., :6] ** 2).sum(axis=-1) + a[..., 6] ** 2 + (a[..., 6] + a[..., 7]) ** 2 + a[..., 7] ** 2)
    return np.minimum(a.sum(axis=-1), fr) * (1 + 1e-13)


def jS(cs, cse, Ls, w, second):
    """jet of S(s(d)), s(d) = c + Ls d (Ls exact floats), true centre c within cse of cs"""
    N, P = Ls.shape[0], Ls.shape[2]
    m0, rnd0 = smat(cs)
    a = (cse + (np.abs(Ls) * w[:, None, :]).sum(axis=2)) * (1 + 1e-13)
    r0 = (gnorm(a) + rnd0) * GROW
    m1, rnd1 = smat(np.swapaxes(Ls, 1, 2))
    r1 = rnd1 * GROW
    m2 = np.zeros((N, P, P, 3, 3), complex) if second else None
    r2 = np.zeros((N, P, P)) if second else None
    return Jet(m0, m1, m2, r0, r1, r2, False)


def chart_Y0(s0):
    """enclosure of Y0 = exp(sum s0_k G_k) by mpmath interval arithmetic; returns (float midpoint, radius)"""
    iv = mpmath.iv
    old = iv.prec
    iv.prec = 200
    try:
        c = [iv.mpf(float(x)) for x in s0]
        j = iv.mpc(0, 1)
        S = [[j * c[6], c[0] + j * c[1], c[2] + j * c[3]],
             [-c[0] + j * c[1], j * (c[7] - c[6]), c[4] + j * c[5]],
             [-c[2] + j * c[3], -c[4] + j * c[5], -j * c[7]]]
        fr2 = iv.mpf(0)
        for a in range(3):
            for b in range(3):
                fr2 += S[a][b].real ** 2 + S[a][b].imag ** 2
        rho = float(iv.sqrt(fr2).b) * (1 + 1e-12)
        n = 4
        while not (rho ** (n + 1) / math.factorial(n + 1) < 1e-40 and rho < (n + 2) / 2.0):
            n += 1
        R = [[iv.mpc(1 if a == b else 0, 0) for b in range(3)] for a in range(3)]
        T = [row[:] for row in R]
        for k in range(1, n + 1):
            T = [[(T[a][0] * S[0][b] + T[a][1] * S[1][b] + T[a][2] * S[2][b]) / k for b in range(3)] for a in range(3)]
            R = [[R[a][b] + T[a][b] for b in range(3)] for a in range(3)]
        tail = rho ** (n + 1) / math.factorial(n + 1) / (1 - rho / (n + 2)) * 2.0 + 1e-300
        M = np.zeros((3, 3), complex)
        dev2 = 0.0
        for a in range(3):
            for b in range(3):
                re, im = R[a][b].real, R[a][b].imag
                mr, mi = float(re.mid), float(im.mid)
                M[a, b] = complex(mr, mi)
                dr = max(abs(float(re.b) - mr), abs(mr - float(re.a))) * (1 + 1e-12) + 4 * U * abs(mr) + 1e-300
                di = max(abs(float(im.b) - mi), abs(mi - float(im.a))) * (1 + 1e-12) + 4 * U * abs(mi) + 1e-300
                dev2 += dr * dr + di * di
        return M, (math.sqrt(dev2) * (1 + 1e-12) + tail) * (1 + 1e-12)
    finally:
        iv.prec = old


def build_tokens(cfg, th_c, xi_c, xi_e, Lth, Lphi, Ls, w, second):
    """token jets.  th_c (N,2) float theta centres (exact), xi_c (N,10) float centres of xi with error bounds xi_e;
    Lth (N,2,P), Lphi (N,2,P), Ls (N,8,P): exact float coefficients of the box variables; w (N,P) radii."""
    N, P = w.shape
    ct = np.empty((N, 3)); ct[:, :2] = th_c; ct[:, 2] = -(th_c[:, 0] + th_c[:, 1])
    ce = np.zeros((N, 3)); ce[:, 2] = U * np.abs(ct[:, 2]) * 1.01
    L3 = np.empty((N, 3, P)); L3[:, :2] = Lth; L3[:, 2] = -(Lth[:, 0] + Lth[:, 1])
    Le = np.zeros((N, 3, P)); Le[:, 2] = U * np.abs(L3[:, 2]) * 1.01
    A = jdiag(ct, ce, cfg['ea'], L3, Le, w, second)
    cp = np.empty((N, 3)); cp[:, :2] = xi_c[:, :2]; cp[:, 2] = -(xi_c[:, 0] + xi_c[:, 1])
    cpe = np.empty((N, 3)); cpe[:, :2] = xi_e[:, :2]
    cpe[:, 2] = (xi_e[:, 0] + xi_e[:, 1]) * (1 + 1e-15) + U * np.abs(cp[:, 2]) * 1.01
    M3 = np.empty((N, 3, P)); M3[:, :2] = Lphi; M3[:, 2] = -(Lphi[:, 0] + Lphi[:, 1])
    Me = np.zeros((N, 3, P)); Me[:, 2] = U * np.abs(M3[:, 2]) * 1.01
    C = jdiag(cp, cpe, cfg['ec'], M3, Me, w, second)
    E = jexp(jS(xi_c[:, 2:], xi_e[:, 2:], Ls, w, second))
    Y0m, Y0r = cfg['Y0']
    Y = jmul(jconst(Y0m, Y0r, N, P, second, True), E)
    return {'x': A, 'X': A.cj(), 'z': C, 'Z': C.cj(), 't': Y, 'T': Y.H()}


def word(tok, w):
    R = tok[w[0]]
    for c in w[1:]:
        R = jmul(R, tok[c])
    return R


def Fcomp(m, r):
    """the 8 su(3)-coordinates of a (N,...,3,3) jet component with spectral radius r (N,...): mid, radius"""
    Fm, Fr = [], []
    for (a, b) in ((0, 1), (0, 2), (1, 2)):
        p = (m[..., a, b] - np.conj(m[..., b, a])) / 2
        for part in (p.real, p.imag):
            Fm.append(part); Fr.append((r + U * np.abs(part) * 1.01) * GROW)
    for (a, b) in ((0, 1), (1, 2)):
        d = (m[..., a, a] - m[..., b, b]).imag
        Fm.append(d); Fr.append((2 * r + U * np.abs(d) * 1.01) * GROW)
    return np.stack(Fm, -1), np.stack(Fr, -1)


def Fjet(Wj, t, xi_c, xi_e, Ls, w):
    """F (10 components): value (N,10), first derivatives (N,P,10), second (N,P,P,10) if present; mid and radius"""
    N, P = Wj.m1.shape[:2]
    v_m, v_r = Fcomp(Wj.m0, Wj.r0)
    d_m, d_r = Fcomp(Wj.m1, Wj.r1)
    out = {}
    s_c, s_e = xi_c[:, 2:], xi_e[:, 2:]
    gv_m = np.zeros((N, 2)); gv_r = np.zeros((N, 2)); gd_m = np.zeros((N, P, 2)); gd_r = np.zeros((N, P, 2))
    for a in range(2):
        gv_m[:, a] = s_c @ t[a]
        err = G11 * (np.abs(s_c) @ np.abs(t[a])) + (s_e @ np.abs(t[a])) * (1 + 1e-13)
        if P > 0:
            coef = np.einsum('k,nkq->nq', t[a], Ls)
            cerr = G11 * np.einsum('k,nkq->nq', np.abs(t[a]), np.abs(Ls))
            gd_m[:, :, a] = coef
            gd_r[:, :, a] = cerr * GROW
            err = err + ((np.abs(coef) + cerr) * w).sum(axis=1)
        gv_r[:, a] = err * GROW
    out['v'] = (np.concatenate([v_m, gv_m], -1), np.concatenate([v_r, gv_r], -1))
    out['d'] = (np.concatenate([d_m, gd_m], -1), np.concatenate([d_r, gd_r], -1))
    if Wj.m2 is not None:
        s_m, s_r = Fcomp(Wj.m2, Wj.r2)
        z = np.zeros((N, P, P, 2))
        out['s'] = (np.concatenate([s_m, z], -1), np.concatenate([s_r, z], -1))
    return out


def trace_ball(m, r):
    tr = m[..., 0, 0] + m[..., 1, 1] + m[..., 2, 2]
    rad = (3 * r + 3 * U * (np.abs(m[..., 0, 0]) + np.abs(m[..., 1, 1]) + np.abs(m[..., 2, 2])) * 1.01) * GROW
    return tr, rad


# ---------------------------------------------------------------- sub-box geometry (exact)
def split_interval(a, b, s):
    """floats a = x_0 < ... < x_s = b; list of (lo, hi, centre, radius), [centre -+ radius] containing [lo, hi]"""
    pts = [a] + [a + (b - a) * k / s for k in range(1, s)] + [b]
    out = []
    for k in range(s):
        lo, hi = pts[k], pts[k + 1]
        assert lo < hi
        c = (lo + hi) / 2
        need = max(Fraction(hi) - Fraction(c), Fraction(c) - Fraction(lo))
        rad = float(need)
        while Fraction(rad) < need:
            rad = float(np.nextafter(rad, np.inf))
        rad = float(np.nextafter(rad, np.inf))
        assert Fraction(c) - Fraction(rad) <= Fraction(lo) and Fraction(c) + Fraction(rad) >= Fraction(hi)
        out.append((lo, hi, c, rad))
    return out


# ---------------------------------------------------------------- per-box verification
def check_boxes(cfg, boxes, S, want=False):
    D = cfg['D']
    e1, e2 = D['e1'], D['e2']
    t = np.array(D['t'], float)
    rows = []
    for bi, b in enumerate(boxes):
        s1 = split_interval(e1[b['i']], e1[b['i'] + 1], S)
        s2 = split_interval(e2[b['j']], e2[b['j'] + 1], S)
        for k1 in range(S):
            for k2 in range(S):
                rows.append((bi, k1, k2, s1[k1], s2[k2]))
    N = len(rows)
    thc = np.array([boxes[r[0]]['thc'] for r in rows], float)
    xic = np.array([boxes[r[0]]['xic'] for r in rows], float)
    V = np.array([boxes[r[0]]['V'] for r in rows], float)            # (N,10,2)
    rr = np.array([boxes[r[0]]['r'] for r in rows], float)           # (N,10)
    assert V.shape[1:] == (10, 2) and rr.shape[1] == 10 and xic.shape[1] == 10 and np.all(rr > 0)
    th_k = np.array([[r[3][2], r[4][2]] for r in rows], float)
    hk = np.array([[r[3][3], r[4][3]] for r in rows], float)
    dth = th_k - thc
    dth_e = U * np.abs(dth) * 1.01
    xi_c = xic + np.einsum('nij,nj->ni', V, dth)
    xi_e = (G11 * (np.abs(xic) + np.einsum('nij,nj->ni', np.abs(V), np.abs(dth)))
            + np.einsum('nij,nj->ni', np.abs(V), dth_e)) * (1 + 1e-13)
    cfg['ea'] = expi_mp(np.concatenate([th_k, -(th_k[:, :1] + th_k[:, 1:])], axis=1))
    cfg['ec'] = expi_mp(np.concatenate([xi_c[:, :2], -(xi_c[:, :1] + xi_c[:, 1:2])], axis=1))
    P = 12
    Lth = np.zeros((N, 2, P)); Lth[:, 0, 0] = 1; Lth[:, 1, 1] = 1
    Lphi = np.zeros((N, 2, P)); Lphi[:, :, :2] = V[:, :2, :]; Lphi[:, 0, 2] = 1; Lphi[:, 1, 3] = 1
    Ls = np.zeros((N, 8, P)); Ls[:, :, :2] = V[:, 2:, :]
    for kk in range(8):
        Ls[:, kk, 4 + kk] = 1
    wbox = np.concatenate([hk, rr], axis=1)
    wpt = np.zeros((N, P))
    # (a) centre point, first order: g(theta_k), grad g(theta_k) (d-components 0,1), J_c (components 2..11), traces
    tok = build_tokens(cfg, th_k, xi_c, xi_e, Lth, Lphi, Ls, wpt, False)
    Wc, uc, vc = word(tok, cfg['W']), word(tok, cfg['u']), word(tok, cfg['v'])
    Fc = Fjet(Wc, t, xi_c, xi_e, Ls, wpt)
    # (b) whole box, second order for W (Hessian of g, d J / d d_q); first order for u, v
    tok2 = build_tokens(cfg, th_k, xi_c, xi_e, Lth, Lphi, Ls, wbox, True)
    Wb = word(tok2, cfg['W'])
    Fb = Fjet(Wb, t, xi_c, xi_e, Ls, wbox)
    tok1 = build_tokens(cfg, th_k, xi_c, xi_e, Lth, Lphi, Ls, wbox, False)
    ub, vb = word(tok1, cfg['u']), word(tok1, cfg['v'])
    # ---- G_k: second-order Taylor form in theta
    g_m, g_r = Fc['v']
    gr_m, gr_r = Fc['d'][0][:, :2], Fc['d'][1][:, :2]                     # (N,2,10)
    H_m, H_r = Fb['s'][0][:, :2, :2], Fb['s'][1][:, :2, :2]               # (N,2,2,10)
    Gm = g_m
    Gr = (g_r + ((np.abs(gr_m) + gr_r) * hk[:, :, None]).sum(axis=1)
          + 0.5 * ((np.abs(H_m) + H_r) * (hk[:, :, None] * hk[:, None, :])[:, :, :, None]).sum(axis=(1, 2))) * GROW
    # ---- J_k: mean-value form
    Jm = np.swapaxes(Fc['d'][0][:, 2:], 1, 2)                             # (N, eq, var)
    Jcr = np.swapaxes(Fc['d'][1][:, 2:], 1, 2)
    d2 = (np.abs(Fb['s'][0][:, :, 2:]) + Fb['s'][1][:, :, 2:])            # (N, q, var, eq)
    Jr = (Jcr + np.swapaxes((d2 * wbox[:, :, None, None]).sum(axis=1), 1, 2)) * GROW
    # ---- Krawczyk
    Cp = np.linalg.inv(Jm)
    aC = np.abs(Cp)
    Km = -np.einsum('nij,nj->ni', Cp, Gm)
    e_cg = G11 * np.einsum('nij,nj->ni', aC, np.abs(Gm))
    Mm = np.eye(10)[None] - Cp @ Jm
    e_M = G11 * (aC @ np.abs(Jm) + np.eye(10)[None])
    Bm = np.abs(Mm) + e_M + aC @ Jr
    Kr = (np.einsum('nij,nj->ni', aC, Gr) + e_cg + np.einsum('nij,nj->ni', Bm, rr)) * (1 + 1e-12) * GROW
    contr = ((np.abs(Km) + Kr) / rr).max(axis=1)
    kok = np.all((np.abs(Km) + Kr) * (1 + 1e-15) < rr, axis=1)
    # ---- traces: centre value + sum_q sup_box |d tr / d d_q| w_q
    def trange(cj, bj):
        tc, tcr = trace_ball(cj.m0, cj.r0)
        td, tdr = trace_ball(bj.m1, bj.r1)
        rad = tcr + ((np.abs(td) + tdr) * wbox).sum(axis=1) * (1 + 1e-13)
        return tc, rad * GROW
    tu, tur = trange(uc, ub)
    tv, tvr = trange(vc, vb)
    tw, twr = trange(Wc, Wb)
    d1 = np.abs(tu - tv) * (1 - 1e-15) - (tur + tvr) * (1 + 1e-15)
    d2s = np.abs(tu - np.conj(tv)) * (1 - 1e-15) - (tur + tvr) * (1 + 1e-15)
    trW = tw.real - twr * (1 + 1e-15) - 1e-15
    subok = kok & (d1 > 0) & (d2s > 0) & (trW > 2.5)
    res = [{'sub': {}, 'ok': True, 'contr': 0.0, 'd1': 1e9, 'd2': 1e9, 'trW': 1e9} for _ in boxes]
    for n, row in enumerate(rows):
        bi, k1, k2, a1, a2 = row
        R = res[bi]
        R['sub'][(k1, k2)] = (a1, a2, Km[n].copy(), Kr[n].copy())
        R['ok'] = R['ok'] and bool(subok[n])
        R['contr'] = max(R['contr'], float(contr[n]))
        R['d1'] = min(R['d1'], float(d1[n])); R['d2'] = min(R['d2'], float(d2s[n]))
        R['trW'] = min(R['trW'], float(trW[n]))
    if want:
        return res, dict(rows=rows, th_k=th_k, hk=hk, Gm=Gm, Gr=Gr, Jm=Jm, Jr=Jr, Km=Km, Kr=Kr, tu=tu, tur=tur,
                         tv=tv, tvr=tvr, tw=tw, twr=twr)
    return res


# ---------------------------------------------------------------- gluing and Poincare-Miranda (exact rationals)
def Fr_(x):
    return Fraction(float(x))


def centre_at(box, theta, comp):
    return Fr_(box['xic'][comp]) + Fr_(box['V'][comp][0]) * (Fr_(theta[0]) - Fr_(box['thc'][0])) \
        + Fr_(box['V'][comp][1]) * (Fr_(theta[1]) - Fr_(box['thc'][1]))


def sol_bounds(box, sub, theta, comp):
    """exact rational interval for component comp of the solution at theta, from a sub-box enclosure"""
    c = centre_at(box, theta, comp) + Fr_(sub[2][comp])
    return c - Fr_(sub[3][comp]), c + Fr_(sub[3][comp])


def glue_ratio(boxA, subA, boxB, theta):
    worst = Fraction(0)
    for comp in range(10):
        lo, hi = sol_bounds(boxA, subA, theta, comp)
        cB = centre_at(boxB, theta, comp)
        worst = max(worst, max(abs(hi - cB), abs(lo - cB)) / Fr_(boxB['r'][comp]))
    return worst


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cert')
    ap.add_argument('--sub', type=int, default=1)
    ap.add_argument('--retry', default='2,3,4,6')
    ap.add_argument('--batch', type=int, default=32)
    ap.add_argument('--boxes', default=None)
    ap.add_argument('--perbox', default=None)
    ap.add_argument('--rect', default=None,
                    help='i0:i1,j0:j1 = certify only the sub-rectangle of cells i0 <= i < i1, j0 <= j < j1')
    a = ap.parse_args()
    D = json.load(open(a.cert))
    if a.rect:   # restrict the certificate to a sub-rectangle of its cells (cells re-indexed from 0)
        (i0, i1), (j0, j1) = [tuple(map(int, part.split(':'))) for part in a.rect.split(',')]
        assert 0 <= i0 < i1 <= D['nb'] and 0 <= j0 < j1 <= D['nb']
        D = dict(D, e1=D['e1'][i0:i1 + 1], e2=D['e2'][j0:j1 + 1], nb1=i1 - i0, nb2=j1 - j0,
                 boxes=[dict(b, i=b['i'] - i0, j=b['j'] - j0) for b in D['boxes']
                        if i0 <= b['i'] < i1 and j0 <= b['j'] < j1])
        print('sub-rectangle of cells i in [%d, %d), j in [%d, %d) of the certificate' % (i0, i1, j0, j1))
    t0 = time.time()
    print('certificate %s: question %s, W = %s, u = %s, v = %s, nb = %d, %d boxes' % (
        a.cert.split('/')[-1], D.get('qi'), D['W'], D['u'], D['v'], D['nb'], len(D['boxes'])))
    for w in (D['W'], D['u'], D['v']):
        assert len(w) > 0 and set(w) <= set('xXzZtT')
    cfg = {'D': D, 'W': D['W'], 'u': D['u'], 'v': D['v'], 'Y0': chart_Y0(D['s0'])}
    assert len(D['s0']) == 8 and np.array(D['t']).shape == (2, 8)
    print('chart Y0 = exp(S0) enclosed (mpmath.iv), radius %.3e' % cfg['Y0'][1])
    boxes, e1, e2 = D['boxes'], D['e1'], D['e2']
    n1, n2 = D.get('nb1', D['nb']), D.get('nb2', D['nb'])
    idx = {(b['i'], b['j']): k for k, b in enumerate(boxes)}
    assert len(idx) == len(boxes) == n1 * n2 and set(idx) == {(i, j) for i in range(n1) for j in range(n2)}
    assert len(e1) == n1 + 1 and len(e2) == n2 + 1
    assert all(e1[k] < e1[k + 1] for k in range(n1)) and all(e2[k] < e2[k + 1] for k in range(n2))
    sel = list(range(len(boxes)))
    if a.boxes:
        lo, hi = map(int, a.boxes.split(':'))
        sel = sel[lo:hi]
    res = {}
    levels = [a.sub] + [int(x) for x in a.retry.split(',') if x and int(x) > a.sub]
    todo = sel
    for S in levels:
        if not todo:
            break
        failed = []
        bs = max(1, a.batch // (S * S))
        for k0 in range(0, len(todo), bs):
            chunk = todo[k0:k0 + bs]
            for k, R in zip(chunk, check_boxes(cfg, [boxes[k] for k in chunk], S)):
                R['S'] = S
                res[k] = R
                if not R['ok']:
                    failed.append(k)
        print('sub-division %d x %d: %d boxes checked, %d failed (%.0f s)' % (S, S, len(todo), len(failed), time.time() - t0))
        sys.stdout.flush()
        todo = failed
    nfail = sum(1 for k in sel if not res[k]['ok'])
    print('boxes verified: %d of %d; failed: %d %s' % (len(sel) - nfail, len(sel), nfail,
                                                       [(boxes[k]['i'], boxes[k]['j']) for k in sel if not res[k]['ok']][:20]))
    worstc = max(res[k]['contr'] for k in sel)
    mind = min(min(res[k]['d1'], res[k]['d2']) for k in sel)
    mintr = min(res[k]['trW'] for k in sel)
    print('worst Krawczyk ratio %.4f (< 1 needed); min trace separation lower bound %.4f; min Re tr W lower bound %.6f' % (
        worstc, mind, mintr))
    print('sub-division used per box: %s' % dict(sorted(Counter(res[k]['S'] for k in sel).items())))
    if a.perbox:
        with open(a.perbox, 'w') as f:
            for k in sel:
                R = res[k]
                f.write(json.dumps({'i': boxes[k]['i'], 'j': boxes[k]['j'], 'S': R['S'], 'ok': R['ok'],
                                    'krawczyk_ratio': round(R['contr'], 6), 'd1': round(R['d1'], 6),
                                    'd2': round(R['d2'], 6), 'reTrW_lo': round(R['trW'], 9)}) + '\n')
    if a.boxes:
        print('partial run (--boxes): gluing and Poincare-Miranda skipped')
        return
    # ---- gluing (exact); boxes next to a failing edge are re-checked with a finer sub-division and the gluing
    # is recomputed (every box result used in the end is a complete re-check of that box at its final level)
    def gluing():
        gw = Fraction(0)
        nglue = 0
        bad = []
        for i in range(n1):
            for j in range(n2):
                for (di, dj) in ((1, 0), (0, 1)):
                    i2, j2 = i + di, j + dj
                    if i2 >= n1 or j2 >= n2:
                        continue
                    A, B = idx[(i, j)], idx[(i2, j2)]
                    best = None
                    for (Pb, Qb, side) in ((A, B, 'last'), (B, A, 'first')):
                        RP = res[Pb]
                        S = RP['S']
                        worst = Fraction(0)
                        for (k1, k2), sub in RP['sub'].items():
                            kk = k1 if di == 1 else k2
                            if (side == 'last' and kk != S - 1) or (side == 'first' and kk != 0):
                                continue
                            if di == 1:
                                pts = [(e1[i + 1], sub[1][0]), (e1[i + 1], sub[1][1])]
                            else:
                                pts = [(sub[0][0], e2[j + 1]), (sub[0][1], e2[j + 1])]
                            for th in pts:
                                worst = max(worst, glue_ratio(boxes[Pb], sub, boxes[Qb], th))
                        if best is None or worst < best:
                            best = worst
                        if best < 1:
                            break
                    nglue += 1
                    if best >= 1:
                        bad.append(((i, j), (i2, j2), float(best)))
                    gw = max(gw, best)
        return gw, nglue, bad
    finer = [4, 6, 8, 12]
    for rnd in range(5):
        gw, nglue, bad = gluing()
        print('gluing pass %d: %d interior edges, worst ratio %.6f (< 1 needed; exact rational check); failing edges: %d %s' % (
            rnd + 1, nglue, float(gw), len(bad), bad[:10]))
        sys.stdout.flush()
        if not bad or rnd == 4:
            break
        redo = sorted({idx[c] for e in bad for c in e[:2]})
        for k in redo:
            nxt = [S for S in finer if S > res[k]['S']]
            if not nxt:
                continue
            R = check_boxes(cfg, [boxes[k]], nxt[0])[0]
            R['S'] = nxt[0]
            if R['ok']:
                res[k] = R
        print('  re-checked %d boxes next to failing edges with a finer sub-division' % len(redo))
    nfail = sum(1 for k in sel if not res[k]['ok'])
    worstc = max(res[k]['contr'] for k in sel)
    mind = min(min(res[k]['d1'], res[k]['d2']) for k in sel)
    mintr = min(res[k]['trW'] for k in sel)
    print('final: boxes verified %d of %d; worst Krawczyk ratio %.4f; min trace separation %.4f; min Re tr W %.6f; '
          'sub-divisions %s' % (len(sel) - nfail, len(sel), worstc, mind, mintr,
                                dict(sorted(Counter(res[k]['S'] for k in sel).items()))))
    if a.perbox:
        with open(a.perbox, 'w') as f:
            for k in sel:
                R = res[k]
                f.write(json.dumps({'i': boxes[k]['i'], 'j': boxes[k]['j'], 'S': R['S'], 'ok': R['ok'],
                                    'krawczyk_ratio': round(R['contr'], 6), 'd1': round(R['d1'], 6),
                                    'd2': round(R['d2'], 6), 'reTrW_lo': round(R['trW'], 9)}) + '\n')
    # ---- Poincare-Miranda face ranges (exact)
    def face(comp, cells, which, fixed):
        lo = hi = None
        for (i, j) in cells:
            R = res[idx[(i, j)]]
            for (k1, k2), sub in R['sub'].items():
                kk = k1 if comp == 0 else k2
                if (which == 'first' and kk != 0) or (which == 'last' and kk != R['S'] - 1):
                    continue
                pts = [(fixed, sub[1][0]), (fixed, sub[1][1])] if comp == 0 else [(sub[0][0], fixed), (sub[0][1], fixed)]
                for th in pts:
                    l, h = sol_bounds(boxes[idx[(i, j)]], sub, th, comp)
                    lo = l if lo is None or l < lo else lo
                    hi = h if hi is None or h > hi else hi
        return lo, hi
    lo1, _ = face(0, [(0, j) for j in range(n2)], 'first', e1[0])
    _, hi1 = face(0, [(n1 - 1, j) for j in range(n2)], 'last', e1[n1])
    lo2, _ = face(1, [(i, 0) for i in range(n1)], 'first', e2[0])
    _, hi2 = face(1, [(i, n2 - 1) for i in range(n1)], 'last', e2[n2])
    w1, w2 = Fr_(e1[n1]) - Fr_(e1[0]), Fr_(e2[n2]) - Fr_(e2[0])
    ceil_frac = lambda x: -((-x.numerator) // x.denominator)
    K01 = ceil_frac((TWO_PI_UP + hi1 - lo1) / w1)
    K02 = ceil_frac((TWO_PI_UP + hi2 - lo2) / w2)
    K0 = max(K01, K02, 2)
    print('phi1: min on left face %.6f, max on right face %.6f; phi2: min on bottom face %.6f, max on top face %.6f' % (
        float(lo1), float(hi1), float(lo2), float(hi2)))
    print('rectangle [%.10f, %.10f] x [%.10f, %.10f], widths %.6f %.6f -> K0 = %d (K01 = %d, K02 = %d)' % (
        e1[0], e1[n1], e2[0], e2[n2], float(w1), float(w2), K0, K01, K02))
    ok = nfail == 0 and gw < 1 and mind > 0 and mintr > 2.5
    print(('INDEPENDENTLY VERIFIED: for every K >= %d, u is not conjugate to v or v^-1 in G_K' % K0) if ok
          else 'NOT VERIFIED')
    print('time %.0f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
