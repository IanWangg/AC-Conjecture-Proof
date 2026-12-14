#!/usr/bin/env python3
"""Round 40, track kfree: K-free SL(2) curves on the real torus locus (numerics; heuristic until certified).

Setting (research/round-40-kfree.md §1).  Token words over x X z Z t T (z = x^K, t = y, canonical frame).
  A = diag(e^{i th}, e^{-i th})   (image of x)
  C = diag(e^{i ph}, e^{-i ph})   (replaces x^K; a representation of G_K needs e^{i ph} = e^{i K th})
  T = (b 1; |b|^2 - 1  conj(b))   (image of y)
For real th, ph and complex b, (A, C, T) is conjugate by a real diagonal matrix into SU(2) (|b| < 1) or SU(1,1)
(|b| > 1).  So W(A, C, T) = I  <=>  w12 = 0, Im w11 = 0 and Re w11 > 0: three real equations in the three real
unknowns (ph, Re b, Im b) at fixed th: the real K-free curve is a real curve in (th, ph, b).
All traces are real on this locus.
"""
import numpy as np

TWO_PI = 2 * np.pi


def mats_batch(th, ph, b):
    """th, ph real arrays (N,), b complex (N,) -> dict letter -> (N,2,2)"""
    N = len(b)
    ea, ec = np.exp(1j * th), np.exp(1j * ph)
    A = np.zeros((N, 2, 2), complex); A[:, 0, 0] = ea; A[:, 1, 1] = 1 / ea
    Ai = np.zeros((N, 2, 2), complex); Ai[:, 0, 0] = 1 / ea; Ai[:, 1, 1] = ea
    C = np.zeros((N, 2, 2), complex); C[:, 0, 0] = ec; C[:, 1, 1] = 1 / ec
    Ci = np.zeros((N, 2, 2), complex); Ci[:, 0, 0] = 1 / ec; Ci[:, 1, 1] = ec
    bb = np.conj(b)
    T = np.zeros((N, 2, 2), complex); T[:, 0, 0] = b; T[:, 0, 1] = 1; T[:, 1, 0] = b * bb - 1; T[:, 1, 1] = bb
    Ti = np.zeros((N, 2, 2), complex); Ti[:, 0, 0] = bb; Ti[:, 0, 1] = -1; Ti[:, 1, 0] = -(b * bb - 1); Ti[:, 1, 1] = b
    return {'x': A, 'X': Ai, 'z': C, 'Z': Ci, 't': T, 'T': Ti}


def word_batch(w, M):
    N = M['x'].shape[0]
    R = np.broadcast_to(np.eye(2, dtype=complex), (N, 2, 2)).copy()
    for ch in w:
        R = R @ M[ch]
    return R


def resid(W, th, p):
    """p (N,3) = (ph, br, bi); returns (N,3) residual and W matrices"""
    b = p[:, 1] + 1j * p[:, 2]
    R = word_batch(W, mats_batch(th, p[:, 0], b))
    return np.stack([R[:, 0, 1].real, R[:, 0, 1].imag, R[:, 0, 0].imag], axis=1), R


def newton_batch(W, th, p, it=40, tol=1e-12):
    """batched Newton for fixed th (scalar or (N,)), unknowns p (N,3)"""
    p = p.copy()
    N = len(p)
    th = np.broadcast_to(np.asarray(th, float), (N,)).copy()
    alive = np.ones(N, bool)
    for _ in range(it):
        f, _ = resid(W, th, p)
        h = 1e-7
        J = np.zeros((N, 3, 3))
        for j in range(3):
            q = p.copy(); q[:, j] += h
            fj, _ = resid(W, th, q)
            J[:, :, j] = (fj - f) / h
        det = np.linalg.det(J)
        ok = np.abs(det) > 1e-14
        step = np.zeros_like(p)
        step[ok] = np.linalg.solve(J[ok], -f[ok][..., None])[..., 0]
        # damp large steps
        nrm = np.linalg.norm(step, axis=1)
        fac = np.minimum(1.0, 1.0 / np.maximum(nrm, 1e-300))
        p = p + step * fac[:, None]
        alive &= ok & (np.abs(p[:, 1]) + np.abs(p[:, 2]) < 1e4)
    f, R = resid(W, th, p)
    conv = alive & (np.linalg.norm(f, axis=1) < tol) & (R[:, 0, 0].real > 0)
    return p, conv


def traces(words, th, ph, b):
    M = mats_batch(np.atleast_1d(th), np.atleast_1d(ph), np.atleast_1d(b))
    return [np.trace(word_batch(w, M), axis1=1, axis2=2) for w in words]


def nondeg(th, p):
    b = p[:, 1] + 1j * p[:, 2]
    # |b| = 1: T triangular (reducible); ph = 0 mod pi: C central
    return (np.abs(np.abs(b) ** 2 - 1) > 1e-6) & (np.abs(np.sin(p[:, 0])) > 1e-6)


def seeds(W, th, n=600, rng=None):
    rng = rng or np.random.default_rng(1)
    p = np.zeros((n, 3))
    p[:, 0] = rng.uniform(-np.pi, np.pi, n)
    r = np.exp(rng.normal(0, 0.8, n))
    a = rng.uniform(0, TWO_PI, n)
    p[:, 1] = r * np.cos(a); p[:, 2] = r * np.sin(a)
    q, conv = newton_batch(W, th, p)
    q = q[conv & nondeg(th, q)]
    q[:, 0] = np.mod(q[:, 0] + np.pi, TWO_PI) - np.pi
    out = []
    for s in q:
        if all(np.abs(np.r_[np.angle(np.exp(1j * (s[0] - t[0]))), s[1:] - t[1:]]).max() > 1e-6 for t in out):
            out.append(s)
    return out


def continue_arc(W, th0, p0, direction, h0=0.01, hmin=1e-5, thmin=1e-3, thmax=np.pi - 1e-3, maxpts=4000):
    """track the real solution branch through (th0, p0) in direction +-1; returns list of (th, p)"""
    pts = [(th0, p0.copy())]
    th, p, h = th0, p0.copy(), h0
    prev = None
    while len(pts) < maxpts:
        tn = th + direction * h
        if tn < thmin or tn > thmax:
            break
        pred = p if prev is None else p + (p - prev[1]) * (tn - th) / (th - prev[0])
        q, conv = newton_batch(W, tn, pred[None, :], it=25)
        q = q[0]
        good = bool(conv[0]) and np.linalg.norm(q - pred) < 0.2 + 5 * h and bool(nondeg(np.array([tn]), q[None, :])[0])
        if good:
            prev = (th, p)
            th, p = tn, q
            pts.append((th, p.copy()))
            h = min(h * 1.5, 0.02)
        else:
            h /= 2
            if h < hmin:
                break
    return pts


def residK(W, K, p):
    """K mode: p (N,3) = (th, br, bi), ph = K th"""
    b = p[:, 1] + 1j * p[:, 2]
    R = word_batch(W, mats_batch(p[:, 0], K * p[:, 0], b))
    return np.stack([R[:, 0, 1].real, R[:, 0, 1].imag, R[:, 0, 0].imag], axis=1), R


def newton_batch_K(W, K, p, it=50, tol=1e-12):
    p = p.copy()
    N = len(p)
    alive = np.ones(N, bool)
    for _ in range(it):
        f, _ = residK(W, K, p)
        h = 1e-7
        J = np.zeros((N, 3, 3))
        for j in range(3):
            q = p.copy(); q[:, j] += h
            fj, _ = residK(W, K, q)
            J[:, :, j] = (fj - f) / h
        det = np.linalg.det(J)
        ok = np.abs(det) > 1e-14
        step = np.zeros_like(p)
        step[ok] = np.linalg.solve(J[ok], -f[ok][..., None])[..., 0]
        nrm = np.linalg.norm(step, axis=1)
        fac = np.minimum(1.0, 0.5 / np.maximum(nrm, 1e-300))
        p = p + step * fac[:, None]
        alive &= ok & (np.abs(p[:, 1]) + np.abs(p[:, 2]) < 1e4)
    f, R = residK(W, K, p)
    conv = alive & (np.linalg.norm(f, axis=1) < tol) & (R[:, 0, 0].real > 0)
    return p, conv


def solutions_K(W, K, n=800, rng=None):
    rng = rng or np.random.default_rng(3)
    p = np.zeros((n, 3))
    p[:, 0] = rng.uniform(0.01, np.pi - 0.01, n)
    r = np.exp(rng.normal(0, 0.8, n)); a = rng.uniform(0, TWO_PI, n)
    p[:, 1] = r * np.cos(a); p[:, 2] = r * np.sin(a)
    q, conv = newton_batch_K(W, K, p)
    b = q[:, 1] + 1j * q[:, 2]
    good = conv & (np.abs(np.abs(b) ** 2 - 1) > 1e-6) & (np.abs(np.sin(q[:, 0])) > 1e-6) & (np.abs(np.sin(K * q[:, 0])) > 1e-9)
    q = q[good]
    q[:, 0] = np.mod(q[:, 0], TWO_PI)
    out = []
    for s in q:
        if all(np.abs(s - t).max() > 1e-6 for t in out):
            out.append(s)
    return out
