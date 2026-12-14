#!/usr/bin/env python3
"""Driver: from a numerical SU(3) K-free point, build the chart, explore the theta-rectangle, certify boxes."""
import sys, json, time, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_s3num as S
import round42_kfree_chart as C

def logsu3(Y):
    w, U = np.linalg.eig(Y)
    lam = np.angle(w)
    while lam.sum() > 1e-9:
        lam[np.argmax(lam)] -= 2 * np.pi
    while lam.sum() < -1e-9:
        lam[np.argmin(lam)] += 2 * np.pi
    L = U @ np.diag(1j * lam) @ np.linalg.inv(U)
    L = (L - L.conj().T) / 2
    L = L - np.trace(L) / 3 * np.eye(3)
    return L

class NumChart:
    def __init__(self, ch):
        self.ch = ch
        self.Y0 = ch.Y0m
        self.t = ch.t
    def Y(self, s):
        return self.Y0 @ S.expm(np.tensordot(s, S.G, 1))

def make_chart(Y):
    L = logsu3(Y)
    s0 = S.Chart.coords(L)
    Yc = S.expm(np.tensordot(s0, S.G, 1))
    t = S.Chart(Yc).t
    return C.Chart(s0, t)

def solve_at(q, nch, th, xi):
    return S.newton(q, nch, np.array(th), np.array(xi))

def explore(q, nch, th0, xi0, L, nb):
    """continuation on an nb x nb grid of box centers covering th0 + [-L, L]^2; returns dict of centers"""
    h = L / nb
    cs = {}
    # spiral-free: row by row with continuation from previous
    for i in range(nb):
        for j in range(nb):
            th = th0 + np.array([-L + (2 * i + 1) * h, -L + (2 * j + 1) * h])
            if (i, j - 1) in cs:
                g = cs[(i, j - 1)][0]
            elif (i - 1, j) in cs:
                g = cs[(i - 1, j)][0]
            else:
                g = xi0
            xi = solve_at(q, nch, th, g)
            if xi is None:
                return None, (i, j)
            f, Jx, Jt = S.jac(q, nch, th, xi)
            V = -np.linalg.solve(Jx, Jt)
            cs[(i, j)] = (xi, V, th)
    return cs, h
