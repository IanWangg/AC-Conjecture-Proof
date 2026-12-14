#!/usr/bin/env python3
"""Norm-ball arithmetic for 3x3 complex matrices with first-order jets.
An NB holds mid m (complex, shape (n+1,3,3)) and rad r (real, shape (n+1,)): the true value (index 0) and the
true partial derivatives (index p >= 1) lie in {m[p] + D : ||D||_2 <= r[p]}.  Rounding of every floating-point
matrix product/sum is covered by EPS * || |X||Y| ||_F (EPS = 1e-15 > 8 u for 3-term complex dot products);
radius arithmetic is inflated by GROW = 1 + 1e-12."""
import numpy as np
EPS = 1e-15
GROW = 1.0 + 1e-12
TINY = 1e-300

def fro(M):  # Frobenius norms over the last two axes -> rigorous upper bound of the 2-norm (up to rounding)
    return np.sqrt((np.abs(M) ** 2).sum(axis=(-1, -2))) * (1 + 1e-14)

def n2(M):
    """rigorous upper bound of ||M||_2 for a (...,3,3) float matrix: min(Frobenius, sqrt(||M^H M||_inf + err))"""
    H = np.swapaxes(M, -1, -2).conj() @ M
    err = EPS * (np.swapaxes(np.abs(M), -1, -2) @ np.abs(M))
    inf = (np.abs(H) + err).sum(axis=-1).max(axis=-1)
    return np.minimum(fro(M), np.sqrt(inf) * (1 + 1e-14))

class NB:
    __slots__ = ('m', 'r', 'nm')
    def __init__(self, m, r, nm=None):
        self.m = m; self.r = r; self.nm = nm
    def norms(self):
        if self.nm is None:
            nm = fro(self.m)
            nm[0] = n2(self.m[0])
            self.nm = nm
        return self.nm
    @staticmethod
    def const(M, n, rad=0.0):
        m = np.zeros((n + 1, 3, 3), complex); m[0] = M
        r = np.zeros(n + 1); r[0] = rad
        return NB(m, r)
    def __add__(self, o):
        m = self.m + o.m
        return NB(m, (self.r + o.r + EPS * fro(m)) * GROW + TINY)
    def conj(self):
        return NB(self.m.conj(), self.r, self.nm)
    def H(self):
        return NB(np.swapaxes(self.m, -1, -2).conj(), self.r, self.nm)
    def div(self, k):
        m = self.m / k
        return NB(m, (self.r / k + EPS * fro(m)) * GROW + TINY)
    def matmul(self, o):
        A, B = self.m, o.m
        rA, rB = self.r, o.r
        nA, nB = self.norms(), o.norms()
        aA, aB = np.abs(A), np.abs(B)
        m = np.empty_like(A if A.shape[0] >= B.shape[0] else B)
        r = np.empty(m.shape[0])
        m[0] = A[0] @ B[0]
        r[0] = nA[0] * rB[0] + rA[0] * nB[0] + rA[0] * rB[0] + EPS * fro(aA[0] @ aB[0])
        m1 = A[1:] @ B[0]; m2 = A[0] @ B[1:]
        m[1:] = m1 + m2
        r[1:] = (nA[1:] * rB[0] + rA[1:] * nB[0] + rA[1:] * rB[0] + nA[0] * rB[1:] + rA[0] * nB[1:] + rA[0] * rB[1:]
                 + EPS * (fro(aA[1:] @ aB[0]) + fro(aA[0] @ aB[1:]) + fro(m[1:])))
        return NB(m, r * GROW + TINY)

def expi_diag(idx, mids, rads, n):
    """diag(e^{i t1}, e^{i t2}, e^{-i(t1+t2)}); t_j in [mids[j] +- rads[j]], partial w.r.t. jet index idx[j]"""
    t = [mids[0], mids[1], -mids[0] - mids[1]]
    e = np.exp(1j * np.array(t))
    rad = max(rads[0], rads[1], rads[0] + rads[1]) + 1e-15 + 4e-16 * max(abs(x) for x in t)
    m = np.zeros((n + 1, 3, 3), complex); r = np.zeros(n + 1)
    m[0] = np.diag(e); r[0] = rad
    for j in range(2):
        if idx[j] is not None:
            coeff = [1, 0, -1] if j == 0 else [0, 1, -1]
            m[idx[j]] = np.diag(1j * e * np.array(coeff)); r[idx[j]] = rad
    return NB(m, r * GROW + TINY)

def nb_expm(S, N=None):
    n = S.m.shape[0] - 1
    nS = S.norms()
    rho = float(nS[0] + S.r[0]) * GROW
    if N is None:
        N = 6
        while True:
            fact = 1.0
            for k in range(1, N + 2):
                fact *= k
            if rho ** (N + 1) / fact < 1e-18 and rho < (N + 1) / 2:
                break
            N += 1
    I = NB.const(np.eye(3), n)
    R = I; Tk = I
    for k in range(1, N + 1):
        Tk = Tk.matmul(S).div(k)
        R = R + Tk
    fN = 1.0
    for k in range(1, N + 1):
        fN *= k
    remv = rho ** (N + 1) / (fN * (N + 1)) / (1 - rho / (N + 2))
    remd = rho ** N / fN / (1 - rho / (N + 1))
    r = R.r.copy()
    r[0] += remv * GROW
    for p in range(1, n + 1):
        dn = float(nS[p] + S.r[p]) * GROW
        if dn > 0:
            r[p] += remd * dn * GROW
    return NB(R.m, r)
