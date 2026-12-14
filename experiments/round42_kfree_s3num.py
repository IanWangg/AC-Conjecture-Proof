#!/usr/bin/env python3
"""Numerical core: SU(3) K-free surfaces. Chart Y = Y0 exp(sum s_k G_k), unknowns xi=(ph1,ph2,s0..s7), 10 eqs."""
import numpy as np, json, sys
I3 = np.eye(3, dtype=complex)
G = []
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    M = np.zeros((3, 3), complex); M[i, j] = 1; M[j, i] = -1; G.append(M)
    M = np.zeros((3, 3), complex); M[i, j] = 1j; M[j, i] = 1j; G.append(M)
G.append(np.diag([1j, -1j, 0])); G.append(np.diag([0, 1j, -1j]))
G = np.array(G)

def expm(M, N=30):
    R = I3.copy(); T = I3.copy()
    for k in range(1, N):
        T = T @ M / k; R = R + T
    return R

def amat(th):
    return np.exp(1j * np.array([th[0], th[1], -th[0] - th[1]]))

def mats(th, ph, Y):
    a = amat(th); c = amat(ph)
    return {'x': np.diag(a), 'X': np.diag(a.conj()), 'z': np.diag(c), 'Z': np.diag(c.conj()), 't': Y, 'T': Y.conj().T}

def word(w, M):
    R = I3.copy()
    for ch in w:
        R = R @ M[ch]
    return R

def Pvec(W):
    P = (W - W.conj().T) / 2
    return np.array([P[0, 1].real, P[0, 1].imag, P[0, 2].real, P[0, 2].imag, P[1, 2].real, P[1, 2].imag,
                     P[0, 0].imag - P[1, 1].imag, P[1, 1].imag - P[2, 2].imag])

class Chart:
    def __init__(self, Y0):
        self.Y0 = Y0
        Yi = Y0.conj().T
        T = []
        for H in (np.diag([1j, -1j, 0]), np.diag([0, 1j, -1j])):
            Tm = Yi @ H @ Y0 - H
            T.append(self.coords(Tm))
        self.t = np.array(T)
    @staticmethod
    def coords(S):
        return np.array([S[0, 1].real, S[0, 1].imag, S[0, 2].real, S[0, 2].imag, S[1, 2].real, S[1, 2].imag,
                         S[0, 0].imag, -S[2, 2].imag])
    def Y(self, s):
        return self.Y0 @ expm(np.tensordot(s, G, 1))

def F(q, ch, th, xi):
    Y = ch.Y(xi[2:])
    W = word(q['W'], mats(th, xi[:2], Y))
    return np.concatenate([Pvec(W), ch.t @ xi[2:]])

def jac(q, ch, th, xi, h=1e-7):
    f = F(q, ch, th, xi)
    Jx = np.zeros((10, 10)); Jt = np.zeros((10, 2))
    for j in range(10):
        e = xi.copy(); e[j] += h; Jx[:, j] = (F(q, ch, th, e) - f) / h
    for j in range(2):
        e = th.copy(); e[j] += h; Jt[:, j] = (F(q, ch, e, xi) - f) / h
    return f, Jx, Jt

def newton(q, ch, th, xi, it=30, tol=1e-13):
    for _ in range(it):
        f, Jx, _ = jac(q, ch, th, xi)
        if np.abs(f).max() < tol:
            return xi
        xi = xi - np.linalg.solve(Jx, f)
    f = F(q, ch, th, xi)
    return xi if np.abs(f).max() < 1e-11 else None

def traces(q, ch, th, xi):
    M = mats(th, xi[:2], ch.Y(xi[2:]))
    tu = np.trace(word(q['u'], M)); tv = np.trace(word(q['v'], M)); W = word(q['W'], M)
    return tu, tv, np.trace(W)
