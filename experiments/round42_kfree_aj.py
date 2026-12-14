#!/usr/bin/env python3
"""Affine jets ("second-order Taylor models") for 3x3 complex matrix functions of P box variables d_q, |d_q| <= rq.
An AJ X stores c0 (3,3), c1 (P,3,3), c2 (P,P,3,3) (exact symmetric second partials at the centre, up to rounding),
and remainder radii e0 (scalar), e1 (P,) in the spectral norm, with the meaning: for every d in the box
   X(d)        in  c0 + sum_q c1[q] d_q + (1/2) sum_{q,s} c2[q,s] d_q d_s + B(e0)
   dX/dd_p(d)  in  c1[p] + sum_q c2[p,q] d_q + B(e1[p]).
Floating-point rounding of every coefficient is absorbed into e0/e1 (EPS per product/sum, times the box radii)."""
import numpy as np
EPS = 1e-15
GROW = 1.0 + 1e-12
TINY = 1e-300

def fro(M):
    return np.sqrt((np.abs(M) ** 2).sum(axis=(-1, -2))) * (1 + 1e-14)

def n2(M):
    """rigorous upper bound of the spectral norm of (...,3,3) float matrices: min(Frobenius, sqrt(||M^H M||_inf))
    (the spectral radius of the Hermitian M^H M is bounded by its induced infinity-norm; rounding of the product
    M^H M is covered by EPS * |M^H||M|)."""
    H = np.swapaxes(M, -1, -2).conj() @ M
    aM = np.abs(M)
    err = EPS * (np.swapaxes(aM, -1, -2) @ aM)
    inf = (np.abs(H) + err).sum(axis=-1).max(axis=-1)
    return np.minimum(fro(M), np.sqrt(inf) * (1 + 1e-14))

class AJ:
    __slots__ = ('c0', 'c1', 'c2', 'e0', 'e1', 'rq', '_n')
    def __init__(self, c0, c1, c2, e0, e1, rq):
        self.c0, self.c1, self.c2, self.e0, self.e1, self.rq = c0, c1, c2, e0, e1, rq
        self._n = None
    @staticmethod
    def const(M, rq, e0=0.0):
        P = len(rq)
        return AJ(np.array(M, complex), np.zeros((P, 3, 3), complex), np.zeros((P, P, 3, 3), complex), e0, np.zeros(P), rq)
    def nrm(self):
        """(n0, n1, s1, n2p) with n0 >= ||c0||, n1[q] >= ||c1[q]||, s1 = sum_q n1[q] rq,
        n2p[p] = sum_q ||c2[p,q]|| rq"""
        if self._n is None:
            n0 = n2(self.c0); n1 = n2(self.c1); nn2 = fro(self.c2)
            n2p = nn2 @ self.rq
            self._n = (n0, n1, float(n1 @ self.rq), n2p, float(n2p @ self.rq))
        return self._n
    def boxnorm(self):  # bound of ||X(d)|| over the box
        n0, n1, s1, n2p, s2 = self.nrm()
        return n0 + s1 + 0.5 * s2 + self.e0
    def pboxnorm(self):  # bounds of ||dX/dd_p(d)|| over the box
        n0, n1, s1, n2p, s2 = self.nrm()
        return n1 + n2p + self.e1
    def __add__(self, o):
        c0 = self.c0 + o.c0; c1 = self.c1 + o.c1; c2 = self.c2 + o.c2
        rq = self.rq
        n2q = fro(c2) @ rq
        e0 = self.e0 + o.e0 + EPS * (fro(c0) + fro(c1) @ rq + 0.5 * (n2q @ rq))
        e1 = self.e1 + o.e1 + EPS * (fro(c1) + n2q)
        return AJ(c0, c1, c2, e0 * GROW + TINY, e1 * GROW + TINY, rq)
    def conj(self):
        r = AJ(self.c0.conj(), self.c1.conj(), self.c2.conj(), self.e0, self.e1, self.rq); r._n = self._n; return r
    def H(self):
        t = lambda M: np.swapaxes(M, -1, -2).conj()
        r = AJ(t(self.c0), t(self.c1), t(self.c2), self.e0, self.e1, self.rq); r._n = self._n; return r
    def div(self, k):
        c0 = self.c0 / k; c1 = self.c1 / k; c2 = self.c2 / k; rq = self.rq
        n2q = fro(c2) @ rq
        e0 = self.e0 / k + EPS * (fro(c0) + fro(c1) @ rq + 0.5 * (n2q @ rq))
        e1 = self.e1 / k + EPS * (fro(c1) + n2q)
        return AJ(c0, c1, c2, e0 * GROW + TINY, e1 * GROW + TINY, rq)
    def mul(self, o):
        A, B, rq = self, o, self.rq
        a0, a1, a2 = A.c0, A.c1, A.c2
        b0, b1, b2 = B.c0, B.c1, B.c2
        c0 = a0 @ b0
        c1 = a1 @ b0 + a0 @ b1
        x = np.einsum('pij,qjk->pqik', a1, b1)
        c2 = a2 @ b0 + x + np.swapaxes(x, 0, 1) + a0 @ b2
        nA0, nA1, sA1, nA2p, sA2 = A.nrm(); nB0, nB1, sB1, nB2p, sB2 = B.nrm()
        At = nA0 + sA1 + 0.5 * sA2; Bt = nB0 + sB1 + 0.5 * sB2      # bounds of the quadratic parts over the box
        # value remainder (third order): (a1 d)(b2 dd)/2 + (a2 dd)(b1 d)/2 + (a2 dd)(b2 dd)/4 + At eB + eA Bt + eA eB
        e0 = 0.5 * sA1 * sB2 + 0.5 * sA2 * sB1 + 0.25 * sA2 * sB2 + At * B.e0 + A.e0 * Bt + A.e0 * B.e0
        # partial p: dA_p B + A dB_p, affine parts (a1_p + a2_p d), (b1_p + b2_p d)
        dAt = nA1 + nA2p; dBt = nB1 + nB2p
        e1 = (nA2p * sB1 + dAt * (0.5 * sB2 + B.e0) + A.e1 * Bt + A.e1 * B.e0
              + sA1 * nB2p + (0.5 * sA2 + A.e0) * dBt + At * B.e1 + A.e0 * B.e1)
        # rounding of the coefficient computations (absorbed using the box radii)
        aa0, aa1, aa2, ab0, ab1, ab2 = np.abs(a0), np.abs(a1), np.abs(a2), np.abs(b0), np.abs(b1), np.abs(b2)
        r0 = fro(aa0 @ ab0)
        r1 = fro(aa1 @ ab0) + fro(aa0 @ ab1) + fro(c1)
        xa = np.einsum('pij,qjk->pqik', aa1, ab1)
        r2 = fro(aa2 @ ab0) + 2 * fro(xa) + fro(aa0 @ ab2) + fro(c2)
        r2q = r2 @ rq
        e0 = e0 + EPS * (r0 + r1 @ rq + 0.5 * (r2q @ rq))
        e1 = e1 + EPS * (r1 + r2q)
        return AJ(c0, c1, c2, e0 * GROW + TINY, e1 * GROW + TINY, rq)

def aj_expi_diag(cent, lin, rq, cerr=(0.0, 0.0)):
    """diag(e^{i f1}, e^{i f2}, e^{-i(f1+f2)}) where f_j = cent[j] + sum_q lin[j,q] d_q (exact affine).
    Taylor: e^{i(fc + delta)} = e^{ifc}(1 + i delta - delta^2/2 + R3), |R3| <= |delta|^3/6 (value form is
    second order, c2 = -lin lin e^{ifc}); partials: i lin e^{ifc}(1 + i delta + R2), |R2| <= delta^2/2.
    cerr: bounds on |cent[j] - intended exact centre| (e.g. cent = fl(K*theta)); 4e-16*|cent3| covers them for the
    first two angles, and cerr[0] + cerr[1] is added for the third angle -(f1 + f2), where cancellation can occur."""
    P = len(rq)
    cent3 = np.array([cent[0], cent[1], -cent[0] - cent[1]])
    lin3 = np.vstack([lin[0], lin[1], -lin[0] - lin[1]])
    e = np.exp(1j * cent3)
    c0 = np.diag(e)
    c1 = np.zeros((P, 3, 3), complex); c2 = np.zeros((P, P, 3, 3), complex)
    for d in range(3):
        c1[:, d, d] = 1j * e[d] * lin3[d]
        c2[:, :, d, d] = -e[d] * np.outer(lin3[d], lin3[d])
    dmax = np.abs(lin3) @ rq             # |delta_d| <= dmax[d]
    # value: remainder after the linear part = -delta^2/2 + R3: <= dmax^2/2 + dmax^3/6 (+ rounding of e, cent3)
    rnd = 2e-15 + 4e-16 * np.abs(cent3) + np.array([0.0, 0.0, float(cerr[0]) + float(cerr[1])])
    e0 = float(np.max(dmax ** 3 / 6 + rnd * (1 + dmax + dmax ** 2)))
    # partial q: i lin3[d,q] e^{i f} = i lin3 e^{ifc}(1 + i delta + R2), |R2| <= delta^2/2
    e1 = np.zeros(P)
    for q in range(P):
        e1[q] = float(np.max(np.abs(lin3[:, q]) * (dmax ** 2 / 2 + rnd * (1 + dmax))))
    return AJ(c0, c1, c2, e0 * GROW + TINY, e1 * GROW + TINY, rq)

def aj_linear(c0, coeffs, rq):
    """exact affine matrix function c0 + sum_q coeffs[q] d_q (coefficients given as floats; rounding of c0 sums
    must be covered by the caller through e0)"""
    P = len(rq)
    return AJ(np.array(c0, complex), np.array(coeffs, complex), np.zeros((P, P, 3, 3), complex), 0.0, np.zeros(P), rq)

def aj_expm(S, N=None):
    P = len(S.rq)
    nS = S.boxnorm()
    dS = S.pboxnorm()
    rho = float(nS) * GROW
    if N is None:
        N = 6
        while True:
            fact = 1.0
            for k in range(1, N + 2):
                fact *= k
            if rho ** (N + 1) / fact < 1e-18 and rho < (N + 1) / 2:
                break
            N += 1
    I = AJ.const(np.eye(3), S.rq)
    R = I; Tk = I
    for k in range(1, N + 1):
        Tk = Tk.mul(S).div(k)
        R = R + Tk
    fN = 1.0
    for k in range(1, N + 1):
        fN *= k
    remv = rho ** (N + 1) / (fN * (N + 1)) / (1 - rho / (N + 2))
    remd = rho ** N / fN / (1 - rho / (N + 1))
    R.e0 = (R.e0 + remv) * GROW
    R.e1 = (R.e1 + remd * dS) * GROW
    R._n = None
    return R
