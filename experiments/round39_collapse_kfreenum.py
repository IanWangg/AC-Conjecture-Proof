#!/usr/bin/env python3
"""Round 39, track collapse: numerical look at the K-free curve for the remaining questions of shapes 1 and 2
(research/round-39-collapse.md §4.4).  Heuristic / numerical only: nothing here is a proof.

Words are token strings: z = x^K, Z = x^-K, x, X = x^-1, t = y, T = y^-1 (the canonical frame of the shape).
  torus  W u v      for theta on a grid, solve W(A, B, C) = I with A = diag(e^{i theta}, e^{-i theta}),
                    C = diag(nu, 1/nu) (C replaces x^K), B = (b1 1; b1 b4 - 1 b4), by Newton from random starts; print
                    the solutions with |nu| = 1 (arg nu = phi) and tr u - tr v there
  perK   W u v K1-K2  for each K, Newton on W(A, B, A^K) = I in (mu, b1, b4) from random starts; print the number of
                    irreducible solutions and max |tr u - tr v| (a numerical SL(2,C) representation of G_K)
Usage: python3 experiments/round39_collapse_kfreenum.py torus|perK W u v [K1-K2] [--seed S]
"""
import sys
import numpy as np


def word_mat(w, A, Ai, B, Bi, C, Ci):
    M = np.eye(2, dtype=complex)
    for ch in w:
        M = M @ {'x': A, 'X': Ai, 't': B, 'T': Bi, 'z': C, 'Z': Ci}[ch]
    return M


def mats(mu, nu, b1, b4):
    A = np.array([[mu, 0], [0, 1 / mu]], dtype=complex)
    Ai = np.array([[1 / mu, 0], [0, mu]], dtype=complex)
    C = np.array([[nu, 0], [0, 1 / nu]], dtype=complex)
    Ci = np.array([[1 / nu, 0], [0, nu]], dtype=complex)
    B = np.array([[b1, 1], [b1 * b4 - 1, b4]], dtype=complex)
    Bi = np.array([[b4, -1], [-(b1 * b4 - 1), b1]], dtype=complex)
    return A, Ai, B, Bi, C, Ci


def newton(F, z, it=80):
    for _ in range(it):
        f = F(z)
        if np.linalg.norm(f) < 1e-13:
            return z, True
        J = np.zeros((3, 3), complex)
        h = 1e-7
        for j in range(3):
            dz = np.zeros(3, complex)
            dz[j] = h
            J[:, j] = (F(z + dz) - f) / h
        try:
            z = z + np.linalg.solve(J, -f)
        except np.linalg.LinAlgError:
            return z, False
        if np.max(np.abs(z)) > 1e6:
            return z, False
    return z, np.linalg.norm(F(z)) < 1e-11


def main():
    mode, W, u, v = sys.argv[1:5]
    seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 1
    rng = np.random.default_rng(seed)
    if mode == 'torus':
        for th in np.linspace(0.05, np.pi - 0.05, 40):
            mu = np.exp(1j * th)

            def F(z):
                M = word_mat(W, *mats(mu, *z))
                return np.array([M[0, 1], M[1, 0], M[0, 0] - 1])
            sols = []
            for _ in range(300):
                z, ok = newton(F, rng.normal(size=3) + 1j * rng.normal(size=3))
                if not ok or abs(z[1] * z[2] - 1) < 1e-6 or abs(z[0] ** 2 - 1) < 1e-6:
                    continue
                if any(np.abs(z - s).max() < 1e-6 for s in sols):
                    continue
                sols.append(z)
            out = []
            for z in sols:
                if abs(abs(z[0]) - 1) < 1e-8:
                    m = mats(mu, *z)
                    d = np.trace(word_mat(u, *m)) - np.trace(word_mat(v, *m))
                    out.append(f'{np.angle(z[0]) / np.pi:+.4f}:{d.real:+.3f}{d.imag:+.3f}i')
            print(f'theta={th:.3f} solutions={len(sols)} on torus (phi/pi : tr u - tr v): {" ".join(sorted(out))}')
            sys.stdout.flush()
    else:
        k1, k2 = map(int, sys.argv[5].split('-'))
        for K in range(k1, k2 + 1):
            Wk, uk, vk = (s.replace('z', 'x' * K).replace('Z', 'X' * K) for s in (W, u, v))

            def F(z):
                M = word_mat(Wk, *mats(z[0], 1, z[1], z[2]))
                return np.array([M[0, 1], M[1, 0], M[0, 0] - 1])
            sols = []
            for _ in range(400):
                z, ok = newton(F, rng.normal(size=3) + 1j * rng.normal(size=3))
                if not ok or abs(z[1] * z[2] - 1) < 1e-6 or abs(z[0] ** 2 - 1) < 1e-6:
                    continue
                if any(np.abs(z - s).max() < 1e-6 for s in sols):
                    continue
                sols.append(z)
            best = 0.0
            for z in sols:
                m = mats(z[0], 1, z[1], z[2])
                best = max(best, abs(np.trace(word_mat(uk, *m)) - np.trace(word_mat(vk, *m))))
            print(f'K={K}: {len(sols)} irreducible numerical solutions of W_K = I; max |tr u - tr v| = {best:.4f}')
            sys.stdout.flush()


if __name__ == '__main__':
    main()
