#!/usr/bin/env python3
"""Round 41, track kfree: SL(3, C) representations of G_K for the SL(2)-blind questions (numerical; heuristic).

x -> X = diag(a1, a2, 1/(a1 a2)), y -> Y (3x3, det 1, gauge Y[0,1] = Y[0,2] = 1 fixes the diagonal torus).  Damped
complex Gauss-Newton on (W(X, Y) - I, det Y - 1) from random starts, with z = x^K taken as the K-th power of X.  For
every converged point: |W - I|, tr u, tr v, tr v^-1 (in SL(3), tr M^-1 != tr M in general).  A point with
tr u != tr v and tr u != tr v^-1 separates u from v^{+-1} in G_K (numerically).
Usage: python3 experiments/round41_kfree_sl3scan.py QUESTIONS.json q:K,q:K,... [--starts 300] [--seed 1]
"""
import sys, json
import numpy as np


def mats(p, K):
    a1, a2 = p[0], p[1]
    X = np.diag([a1, a2, 1 / (a1 * a2)])
    Y = np.array([[p[2], 1, 1], [p[3], p[4], p[5]], [p[6], p[7], p[8]]], dtype=complex)
    Xi = np.diag([1 / a1, 1 / a2, a1 * a2])
    Yi = np.linalg.inv(Y)
    Z = np.linalg.matrix_power(X, K)
    Zi = np.linalg.matrix_power(Xi, K)
    return {'x': X, 'X': Xi, 'y': Y, 'Y': Yi, 't': Y, 'T': Yi, 'z': Z, 'Z': Zi}


def word(w, M):
    R = np.eye(3, dtype=complex)
    for ch in w:
        R = R @ M[ch]
    return R


def resid(Wt, p, K):
    M = mats(p, K)
    R = word(Wt, M) - np.eye(3)
    return np.concatenate([R.ravel(), [np.linalg.det(M['y']) - 1]])


def solve(Wt, p, K, it=80):
    for _ in range(it):
        f = resid(Wt, p, K)
        if not np.all(np.isfinite(f)):
            return None
        if np.abs(f).max() < 1e-12:
            return p
        J = np.zeros((len(f), len(p)), complex)
        h = 1e-7
        for j in range(len(p)):
            q = p.copy(); q[j] += h
            J[:, j] = (resid(Wt, q, K) - f) / h
        step = np.linalg.lstsq(J, -f, rcond=None)[0]
        n = np.abs(step).max()
        if n > 1:
            step /= n
        p = p + step
        if np.abs(p).max() > 1e4 or abs(p[0]) < 1e-4 or abs(p[1]) < 1e-4:
            return None
    return p if np.abs(resid(Wt, p, K)).max() < 1e-10 else None


def main():
    qs = json.load(open(sys.argv[1]))
    starts = int(sys.argv[sys.argv.index('--starts') + 1]) if '--starts' in sys.argv else 300
    seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 1
    rng = np.random.default_rng(seed)
    for item in sys.argv[2].split(','):
        qi, K = map(int, item.split(':'))
        q = qs[qi]
        pts, best, nsep = 0, 0.0, 0
        ex = None
        for s in range(starts):
            p0 = rng.normal(0, 1, 9) + 1j * rng.normal(0, 1, 9)
            p0[0] = np.exp(1j * rng.uniform(0, 2 * np.pi)) * np.exp(rng.normal(0, .3))
            p0[1] = np.exp(1j * rng.uniform(0, 2 * np.pi)) * np.exp(rng.normal(0, .3))
            p = solve(q['W'], p0, K)
            if p is None:
                continue
            M = mats(p, K)
            # discard X scalar-like
            ev = [p[0], p[1], 1 / (p[0] * p[1])]
            if max(abs(ev[i] - ev[j]) for i in range(3) for j in range(3)) < 1e-6:
                continue
            pts += 1
            U, V = word(q['u'], M), word(q['v'], M)
            tu, tv, tvi = np.trace(U), np.trace(V), np.trace(np.linalg.inv(V))
            d = min(abs(tu - tv), abs(tu - tvi))
            if d > 1e-6:
                nsep += 1
            if d > best:
                best = d; ex = (p, tu, tv, tvi)
        print('Q%d K=%d: %d SL(3) points, %d separating (min(|tr u - tr v|, |tr u - tr v^-1|) > 1e-6), best %.3e'
              % (qi, K, pts, nsep, best))
        if ex is not None:
            p, tu, tv, tvi = ex
            print('   example a1=%s a2=%s  tr u=%s tr v=%s tr v^-1=%s' % (np.round(p[0], 6), np.round(p[1], 6),
                                                                    np.round(tu, 6), np.round(tv, 6), np.round(tvi, 6)))


if __name__ == '__main__':
    main()
