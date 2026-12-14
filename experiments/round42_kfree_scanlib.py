#!/usr/bin/env python3
"""Numerical exploration: real K-free surfaces in SU(3) / SU(2,1) for Q8, Q9, Q107.
A = diag(e^{i th1}, e^{i th2}, e^{-i(th1+th2)}), C = diag(e^{i ph1}, ...), Y in SU(J).
For fixed th, solve W(A,C,Y)=I for (ph, Y) by Gauss-Newton on the group (min-norm steps)."""
import sys, json
import numpy as np

def expm(M):
    n = np.abs(M).sum()
    s = 0
    while n > 0.5:
        M = M / 2; n /= 2; s += 1
    R = np.eye(3, dtype=complex); T = np.eye(3, dtype=complex)
    for k in range(1, 18):
        T = T @ M / k; R = R + T
    for _ in range(s):
        R = R @ R
    return R

def basis(J):
    # real basis of su(J) = {X : X^* J + J X = 0, tr X = 0}
    B = []
    for i in range(3):
        for j in range(i + 1, 3):
            for c in (1, 1j):
                X = np.zeros((3, 3), complex)
                X[i, j] = c
                # X^* J + J X = 0  ->  X[j,i] = - conj(X[i,j]) * J[i]/J[j]... solve: (X^*)_{ji} J_i + J_j X_{ji} = 0
                X[j, i] = -np.conj(c) * J[i] / J[j]
                B.append(X)
    B.append(np.diag([1j, -1j, 0]))
    B.append(np.diag([0, 1j, -1j]))
    return B

def proj(W, J):
    # su(J)-part coordinates of W near I: (W - J W^* J)/2, read off in basis coordinates
    Jm = np.diag(J).astype(complex)
    S = (W - Jm @ W.conj().T @ Jm) / 2
    v = []
    for i in range(3):
        for j in range(i + 1, 3):
            v += [S[i, j].real, S[i, j].imag]
    v += [S[0, 0].imag, (S[0, 0] + S[1, 1]).imag]
    return np.array(v)

def mats(th, ph, Y):
    a = np.exp(1j * np.array([th[0], th[1], -th[0] - th[1]]))
    c = np.exp(1j * np.array([ph[0], ph[1], -ph[0] - ph[1]]))
    Yi = np.linalg.inv(Y)
    return {'x': np.diag(a), 'X': np.diag(1 / a), 'z': np.diag(c), 'Z': np.diag(1 / c), 't': Y, 'T': Yi}

def word(w, M):
    R = np.eye(3, dtype=complex)
    for ch in w:
        R = R @ M[ch]
    return R

def solve_free(Wt, th, ph, Y, J, B, it=60):
    for k in range(it):
        f = proj(word(Wt, mats(th, ph, Y)), J)
        if np.abs(f).max() < 1e-13:
            break
        Jac = np.zeros((8, 10))
        h = 1e-7
        for j in range(2):
            q = ph.copy(); q[j] += h
            Jac[:, j] = (proj(word(Wt, mats(th, q, Y)), J) - f) / h
        for j in range(8):
            Jac[:, 2 + j] = (proj(word(Wt, mats(th, ph, Y @ expm(h * B[j]))), J) - f) / h
        st = np.linalg.lstsq(Jac, -f, rcond=None)[0]
        n = np.abs(st).max()
        if n > 0.5:
            st *= 0.5 / n
        ph = ph + st[:2]
        Y = Y @ expm(sum(st[2 + j] * B[j] for j in range(8)))
        if np.abs(Y).max() > 1e3:
            return None
    W = word(Wt, mats(th, ph, Y))
    if np.abs(W - np.eye(3)).max() < 1e-9:
        return ph, Y
    return None

