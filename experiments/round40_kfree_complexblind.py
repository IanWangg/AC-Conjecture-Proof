#!/usr/bin/env python3
"""Round 40, track kfree: are tr u and tr v equal on the whole complex K-free variety? (heuristic test)

K-free variety: A = diag(a, 1/a), C = diag(c, 1/c) (in place of x^K), T = (t1 1; t1 t4 - 1 t4) (y), W(A, C, T) = I.
Fix random complex a, solve (w11 - 1, w12, w21) = 0 for (c, t1, t4) by complex Newton from random seeds, and record
max |tr u - tr v| over all converged points (and how many distinct points were found).
Usage: python3 experiments/round40_kfree_complexblind.py QUESTIONS.json i,j,...
"""
import sys, json
import numpy as np


def mats(a, c, t1, t4):
    A = np.array([[a, 0], [0, 1 / a]]); Ai = np.array([[1 / a, 0], [0, a]])
    C = np.array([[c, 0], [0, 1 / c]]); Ci = np.array([[1 / c, 0], [0, c]])
    T = np.array([[t1, 1], [t1 * t4 - 1, t4]]); Ti = np.array([[t4, -1], [1 - t1 * t4, t1]])
    return dict(x=A, X=Ai, z=C, Z=Ci, t=T, T=Ti)


def word(w, M):
    R = np.eye(2, dtype=complex)
    for ch in w:
        R = R @ M[ch]
    return R


def F(W, a, p):
    R = word(W, mats(a, *p))
    return np.array([R[0, 0] - 1, R[0, 1], R[1, 0]])


def newton(W, a, p, it=60):
    for _ in range(it):
        f = F(W, a, p)
        if np.abs(f).max() < 1e-13:
            return p
        J = np.zeros((3, 3), dtype=complex); h = 1e-7
        for j in range(3):
            q = p.copy(); q[j] += h
            J[:, j] = (F(W, a, q) - f) / h
        try:
            p = p - np.linalg.solve(J, f)
        except np.linalg.LinAlgError:
            return None
        if not np.all(np.isfinite(p)) or np.abs(p).max() > 1e6:
            return None
    return p if np.abs(F(W, a, p)).max() < 1e-10 else None


def main():
    qs = json.load(open(sys.argv[1]))
    rng = np.random.default_rng(11)
    for qi in [int(t) for t in sys.argv[2].split(',')]:
        q = qs[qi]
        pts, dmax = 0, 0.0
        for trial in range(400):
            a = np.exp(complex(rng.normal(0, 0.5), rng.uniform(0, 2 * np.pi)))
            p0 = rng.normal(0, 1, 3) + 1j * rng.normal(0, 1, 3)
            p = newton(q['W'], a, p0)
            if p is None or abs(p[0]) < 1e-6:
                continue
            M = mats(a, *p)
            if abs(np.trace(M['x']) ** 2 - 4) < 1e-6 or abs(np.trace(M['t']) ** 2 - 4) < 1e-6:
                continue
            pts += 1
            dmax = max(dmax, abs(np.trace(word(q['u'], M)) - np.trace(word(q['v'], M))))
        print(f"Q{qi} shape {q['shape']} {q['a']}/{q['b']}: {pts} complex points, max |tr u - tr v| = {dmax:.3e}")


if __name__ == '__main__':
    main()
