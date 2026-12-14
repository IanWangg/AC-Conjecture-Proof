#!/usr/bin/env python3
"""Round 41, track en: numerical search for 4-dimensional representations of H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4> with
rho(q) not semisimple (research/round-41-en.md, section 3; HEURISTIC: a failed search proves nothing).
Unknown Q = rho(q) (4x4 complex), X = rho(p^-1 q) = diag(i^e) fixed (all multisets e up to a common shift), P = Q X^-1.
Equations: X^-1 Q X^-1 Q - Q^2 X^-1 Q X^-1 = 0 (16), tr(Q^k) = target power sums (k = 1..4; spectrum (A) {1,1,w,w^2},
(B) {w,w,w^2,w^2}), and <m(Q), V> = 1 for a fixed random V (forces m(Q) != 0, i.e. Q not semisimple; m = (x-1)(x^2+x+1) for (A),
x^2+x+1 for (B)).  Levenberg-Marquardt on the real form, random starts.
usage: python3 -B experiments/round41_en_h4num.py STARTS SEED
"""
import itertools
import sys

import numpy as np

STARTS, SEED = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(SEED)
w = np.exp(2j * np.pi / 3)
E = np.eye(4)


def residual(z, Xi, ps, mfun, V):
    Q = (z[:16] + 1j * z[16:]).reshape(4, 4)
    R = Xi @ Q @ Xi @ Q - Q @ Q @ Xi @ Q @ Xi
    Qk = E.copy()
    tr = []
    for k in range(4):
        Qk = Qk @ Q
        tr.append(np.trace(Qk) - ps[k])
    m = mfun(Q)
    res = np.concatenate([R.ravel(), np.array(tr), [np.sum(m * V) - 1]])
    return np.concatenate([res.real, res.imag])


def lm(z, f, iters=300):
    lam = 1e-3
    r = f(z)
    for _ in range(iters):
        J = np.empty((len(r), len(z)))
        h = 1e-7
        for j in range(len(z)):
            dz = np.zeros_like(z)
            dz[j] = h
            J[:, j] = (f(z + dz) - r) / h
        A = J.T @ J
        g = J.T @ r
        while True:
            step = np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-12), -g)
            r2 = f(z + step)
            if r2 @ r2 < r @ r:
                z, r = z + step, r2
                lam = max(lam / 3, 1e-12)
                break
            lam *= 4
            if lam > 1e12:
                return z, r
        if r @ r < 1e-26:
            break
    return z, r


reps = sorted({min(tuple(sorted((x + s) % 4 for x in e)) for s in range(4)) for e in itertools.combinations_with_replacement(range(4), 4)})
cases = {'A': ([1, 1, 4, 1], lambda Q: (Q - E) @ (Q @ Q + Q + E)), 'B': ([-2, -2, 4, -2], lambda Q: Q @ Q + Q + E)}
best = {}
for case, (ps, mfun) in cases.items():
    for e in reps:
        Xi = np.diag([(1j) ** (-k) for k in e])
        V = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        f = lambda z: residual(z, Xi, ps, mfun, V)
        bmin = np.inf
        for _ in range(STARTS):
            z0 = rng.normal(size=32) * 1.5
            z, r = lm(z0, f, 200)
            bmin = min(bmin, float(np.sqrt(r @ r)))
            if bmin < 1e-10:
                break
        best[(case, e)] = bmin
        print(f'case {case} e = {e}: smallest residual {bmin:.3e}', flush=True)
print('cases with residual < 1e-8:', [k for k, v in best.items() if v < 1e-8])
