#!/usr/bin/env python3
"""Round 34 (levels), heuristic: numerical search for long Psi-orbits in PGL(3, C), Psi(A, B) = (B, (A^-1 B)^3)
(K_3 of research/round-33-levels.md, section 1; Lemma Q there).  A non-trivial homomorphism K_3 -> PGL(3, C) with
irreducible frames gives a backward-infinite sequence y_i of elements of order 3 with y_{i+2} = (y_i^-1 y_{i+1})^3,
i.e. pairs (A, B) = (y_i, y_{i+1}) for which y_2, ..., y_N all have order 3 for every N.
Unknowns: B = g D_B g^-1 (g in GL(3, C), 18 real parameters), A = D_A fixed; D_A, D_B in {reg = diag(1,w,w^2),
refl = diag(1,1,w)}.  Residuals: traceless part of M_k^9 / |M_k^9| for M_k = y_{k-2}^-1 y_{k-1} (det normalised),
k = 2..N (M_k^9 scalar <=> y_k = M_k^3 has order dividing 3, M_k diagonalisable).  Levenberg-Marquardt, numpy only.
Prints the smallest residual found for N steps and, for N = 3 solutions, the residual of the next step y_4.
Usage: python3 experiments/round34_levels_pgl3orbit.py SEED TRIALS CLASS_A CLASS_B N
"""
import numpy as np, sys

w = np.exp(2j * np.pi / 3)
D = {'reg': np.diag([1, w, w * w]), 'refl': np.diag([1, 1, w])}


def normdet(M):
    return M / np.linalg.det(M) ** (1 / 3)


def seq(A, B, N):
    ys = [A, B]
    Ms = []
    for k in range(2, N + 1):
        M = normdet(np.linalg.inv(ys[k - 2]) @ ys[k - 1])
        Ms.append(M)
        ys.append(M @ M @ M)
    return ys, Ms


def resid_M(M):
    P = np.linalg.matrix_power(M, 9)
    T = P - np.trace(P) / 3 * np.eye(3)
    return T / max(np.linalg.norm(P), 1e-300)


def F(v, A, DB, N):
    g = (v[:9] + 1j * v[9:]).reshape(3, 3)
    B = g @ DB @ np.linalg.inv(g)
    ys, Ms = seq(A, B, N)
    out = []
    for M in Ms:
        E = resid_M(M)
        out.append(E.real.ravel()); out.append(E.imag.ravel())
    return np.concatenate(out)


def lm(v, A, DB, N, iters=400):
    lam = 1e-3
    f = F(v, A, DB, N); c = f @ f
    n = len(v)
    for _ in range(iters):
        J = np.empty((len(f), n)); h = 1e-7
        for k in range(n):
            dv = np.zeros(n); dv[k] = h
            J[:, k] = (F(v + dv, A, DB, N) - f) / h
        g = J.T @ f; H = J.T @ J
        while True:
            try:
                step = np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-12), -g)
            except np.linalg.LinAlgError:
                lam *= 10; continue
            v2 = v + step
            try:
                f2 = F(v2, A, DB, N)
            except np.linalg.LinAlgError:
                f2 = None
            if f2 is not None and np.all(np.isfinite(f2)) and f2 @ f2 < c:
                v, f, c = v2, f2, f2 @ f2
                lam = max(lam / 3, 1e-12)
                break
            lam *= 4
            if lam > 1e12:
                return v, c
        if c < 1e-26:
            break
    return v, c


def main():
    rng = np.random.default_rng(int(sys.argv[1]))
    trials = int(sys.argv[2]); ca, cb, N = sys.argv[3], sys.argv[4], int(sys.argv[5])
    A, DB = D[ca], D[cb]
    best = []
    for t in range(trials):
        v = rng.normal(size=18)
        v, c = lm(v, A, DB, N)
        g = (v[:9] + 1j * v[9:]).reshape(3, 3)
        B = g @ DB @ np.linalg.inv(g)
        nxt = None
        if c < 1e-16:
            ys, Ms = seq(A, B, N + 1)
            nxt = np.linalg.norm(resid_M(Ms[-1]))
            # irreducibility proxy: commutator far from scalar
            Cm = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)
            irr = np.linalg.norm(Cm - np.trace(Cm) / 3 * np.eye(3))
            trs = [complex(np.round(np.trace(normdet(M)), 6)) for M in Ms]
            best.append((c, nxt, irr, trs))
        print('trial %d residual %.3e next-step residual %s' % (t, c, 'n/a' if nxt is None else '%.3e' % nxt), flush=True)
    print('summary', ca, cb, 'N', N, 'solutions', len(best))
    for b in best:
        print('  resid %.2e next %.3e comm %.3e traces %s' % b)


if __name__ == '__main__':
    main()
