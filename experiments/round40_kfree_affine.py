#!/usr/bin/env python3
"""Round 40, track kfree: rigorous first-order affine arithmetic (complex) with forward AD, for the arc
certification of round40_kfree_cert.py.

A quantity is z = c + sum_k g_k eps_k + D(0, r) with real noise symbols eps_k in [-1, 1], complex c, g_k, and an
error disk of radius r.  Products keep the linear part exactly and put |lin1| |lin2| + ... into r.  Every float
operation adds a rounding allowance EPS * (product of magnitudes), EPS = 1e-15 (> 4 u, u = 2^-53); exp(i a) of a
float a gets an extra absolute allowance 1e-14 (glibc cos/sin are accurate to a few ulp).  Radii are multiplied
by (1 + 1e-12) after each operation.
An AD-affine number is a triple (c[nd], g[nd, n], r[nd]): slot 0 the value, slots 1.. partial derivatives.
"""
import numpy as np

EPS = 1e-15
EXP_ERR = 1e-14
GROW = 1 + 1e-12


def amul(c1, g1, r1, c2, g2, r2):
    c1 = np.asarray(c1); c2 = np.asarray(c2)
    G1 = np.abs(g1).sum(-1); G2 = np.abs(g2).sum(-1)
    c = c1 * c2
    g = c1[..., None] * g2 + c2[..., None] * g1
    a1 = np.abs(c1) + G1; a2 = np.abs(c2) + G2
    r = G1 * G2 + a1 * r2 + a2 * r1 + r1 * r2 + 4 * EPS * (a1 + r1) * (a2 + r2)
    return c, g, r * GROW


def aadd(c1, g1, r1, c2, g2, r2):
    c = c1 + c2
    g = g1 + g2
    r = r1 + r2 + EPS * (np.abs(c1) + np.abs(c2) + np.abs(g1).sum(-1) + np.abs(g2).sum(-1))
    return c, g, r * GROW


def admul(P, Q):
    cP, gP, rP = P
    cQ, gQ, rQ = Q
    c0, g0, r0 = amul(cP[0], gP[0], rP[0], cQ[0], gQ[0], rQ[0])
    if len(cP) == 1:
        return (np.atleast_1d(c0), g0[None, :], np.atleast_1d(r0))
    ca, ga, ra = amul(cP[0], gP[0], rP[0], cQ[1:], gQ[1:], rQ[1:])
    cb, gb, rb = amul(cP[1:], gP[1:], rP[1:], cQ[0], gQ[0], rQ[0])
    cd, gd, rd = aadd(ca, ga, ra, cb, gb, rb)
    return (np.concatenate([np.atleast_1d(c0), cd]), np.vstack([g0[None, :], gd]), np.concatenate([np.atleast_1d(r0), rd]))


def adadd(P, Q):
    return aadd(*P, *Q)


def mat_mul(M, N):
    return [[adadd(admul(M[i][0], N[0][j]), admul(M[i][1], N[1][j])) for j in range(2)] for i in range(2)]


def const(z, nd, n):
    c = np.zeros(nd, complex); c[0] = z
    return (c, np.zeros((nd, n), complex), np.zeros(nd))


def expi(alpha_c, alpha_g, dslot, nd, n, sign=1):
    """AD-affine e^{i sign alpha}, alpha = alpha_c + alpha_g . eps (real); dslot: list of (slot, coefficient) with
    d alpha / d var_slot = coefficient (exact integers)"""
    e0 = np.exp(1j * sign * alpha_c)
    A = np.abs(alpha_g).sum()
    c = np.zeros(nd, complex); g = np.zeros((nd, n), complex); r = np.zeros(nd)
    c[0] = e0
    g[0] = 1j * sign * e0 * alpha_g
    r[0] = A * A / 2 + EXP_ERR + EPS * np.abs(g[0]).sum()
    for (s, k) in dslot:
        if s < nd:
            c[s] = 1j * sign * k * c[0]
            g[s] = 1j * sign * k * g[0]
            r[s] = abs(k) * r[0] * GROW
    return (c, g, r)


def segments(w):
    out = []
    a = c = 0
    for ch in w:
        if ch in 'xX':
            a += 1 if ch == 'x' else -1
        elif ch in 'zZ':
            c += 1 if ch == 'z' else -1
        else:
            out.append((a, c)); out.append(ch); a = c = 0
    out.append((a, c))
    return out


def eval_word(w, th, ph, br, bi, nd):
    """th, ph, br, bi: real affine forms (c, g) with g of length n (exact, no remainder).
    AD slots (nd = 4): 1 = ph, 2 = br, 3 = bi.  Returns the 2x2 matrix of AD-affine numbers."""
    n = len(th[1])
    Z = lambda: (np.zeros(nd, complex), np.zeros((nd, n), complex), np.zeros(nd))
    # b, conj b, |b|^2 - 1 as affine forms (value slot) and their derivatives
    bc = complex(br[0], bi[0]); bg = br[1] + 1j * bi[1]
    bbc = complex(br[0], -bi[0]); bbg = br[1] - 1j * bi[1]
    # n2 = br^2 + bi^2 - 1: linear part 2 br0 br_g + 2 bi0 bi_g, remainder |br_g|^2 + |bi_g|^2
    n2c = br[0] ** 2 + bi[0] ** 2 - 1
    n2g = 2 * br[0] * br[1] + 2 * bi[0] * bi[1]
    n2r = np.abs(br[1]).sum() ** 2 + np.abs(bi[1]).sum() ** 2 + EPS * 8 * (abs(br[0]) + np.abs(br[1]).sum() + abs(bi[0]) + np.abs(bi[1]).sum() + 1) ** 2

    def entry(vc, vg, vr, dbr=None, dbi=None):
        c = np.zeros(nd, complex); g = np.zeros((nd, n), complex); r = np.zeros(nd)
        c[0], g[0], r[0] = vc, vg, vr
        if nd > 1:
            for s, d in ((2, dbr), (3, dbi)):
                if d is not None:
                    c[s], g[s], r[s] = d
        return (c, g, r)
    zero_g = np.zeros(n, complex)
    one = (1.0 + 0j, zero_g, 0.0)
    T = [[entry(bc, bg, 0.0, one, (1j, zero_g, 0.0)), entry(1.0, zero_g, 0.0)],
         [entry(n2c, n2g.astype(complex), n2r, (2 * br[0], (2 * br[1]).astype(complex), 0.0), (2 * bi[0], (2 * bi[1]).astype(complex), 0.0)),
          entry(bbc, bbg, 0.0, one, (-1j, zero_g, 0.0))]]
    Ti = [[entry(bbc, bbg, 0.0, one, (-1j, zero_g, 0.0)), entry(-1.0, zero_g, 0.0)],
          [entry(-n2c, (-n2g).astype(complex), n2r, (-2 * br[0], (-2 * br[1]).astype(complex), 0.0), (-2 * bi[0], (-2 * bi[1]).astype(complex), 0.0)),
           entry(bc, bg, 0.0, one, (1j, zero_g, 0.0))]]
    M = [[const(1.0, nd, n), const(0.0, nd, n)], [const(0.0, nd, n), const(1.0, nd, n)]]
    for s in reversed(segments(w)):
        if isinstance(s, tuple):
            a, c = s
            if a == 0 and c == 0:
                continue
            ac = a * th[0] + c * ph[0]
            ag = a * th[1] + c * ph[1]
            e = expi(ac, ag, [(1, c)], nd, n, 1)
            ei = expi(ac, ag, [(1, c)], nd, n, -1)
            M = [[admul(e, M[0][0]), admul(e, M[0][1])], [admul(ei, M[1][0]), admul(ei, M[1][1])]]
        else:
            M = mat_mul(T if s == 't' else Ti, M)
    return M


def to_interval(c, g, r):
    """real affine (c real, g real) -> (lo, hi) with outward margin"""
    rad = np.abs(g).sum(-1) + r
    rad = rad * (1 + 1e-12) + 1e-300
    return c - rad, c + rad


def real_parts(z):
    c, g, r = z
    return (c.real, g.real, r), (c.imag, g.imag, r)


def affine_step(W, u, v, th_m, h, m, vt, rq):
    """Parametric Krawczyk on the slanted box {th = th_m + h e0, p = m + vt h e0 + q, |q_k| <= rq_k}.
    Returns dict(rho, d=(lo,hi), ok flags) or None if the Krawczyk inclusion fails."""
    n = 4
    def forms(rq_):
        th = (th_m, np.array([h, 0, 0, 0.]))
        ph = (m[0], np.array([vt[0] * h, rq_[0], 0, 0]))
        br = (m[1], np.array([vt[1] * h, 0, rq_[1], 0]))
        bi = (m[2], np.array([vt[2] * h, 0, 0, rq_[2]]))
        return th, ph, br, bi
    # F on the tangent line (q = 0)
    M0 = eval_word(W, *forms([0.0, 0.0, 0.0]), 4)
    (f1, f2), (_, f3) = real_parts(tuple(x[0] for x in M0[0][1])), real_parts(tuple(x[0] for x in M0[0][0]))
    Fc = np.array([f1[0], f2[0], f3[0]])
    Frad = np.array([np.abs(f[1]).sum() + f[2] for f in (f1, f2, f3)])
    # Jacobian over the full box
    M = eval_word(W, *forms(rq), 4)
    w12, w11 = M[0][1], M[0][0]
    Jc = np.zeros((3, 3)); Jrad = np.zeros((3, 3))
    for j in range(3):
        s = j + 1
        for i, (z, part) in enumerate(((w12, 'r'), (w12, 'i'), (w11, 'i'))):
            c, g, r = z[0][s], z[1][s], z[2][s]
            if part == 'r':
                Jc[i, j] = c.real; Jrad[i, j] = np.abs(g.real).sum() + r
            else:
                Jc[i, j] = c.imag; Jrad[i, j] = np.abs(g.imag).sum() + r
    try:
        Y = np.linalg.inv(Jc)
    except np.linalg.LinAlgError:
        return None
    aY = np.abs(Y)
    E = np.eye(3) - Y @ Jc
    Mx = np.abs(E) + aY @ Jrad + 1e-12 * (aY @ np.abs(Jc) + 1)
    rho = np.abs(Y @ Fc) + 1e-12 * (aY @ np.abs(Fc)) + aY @ Frad + Mx @ np.asarray(rq)
    rho = rho * (1 + 1e-9) + 1e-300
    if not np.all(rho < np.asarray(rq)):
        return None
    # side conditions over the full box
    rew = (w11[0][0].real, w11[1][0].real, w11[2][0])
    rew_lo = rew[0] - (np.abs(rew[1]).sum() + rew[2]) * (1 + 1e-12)
    th, ph, br, bi = forms(rq)
    n2c = br[0] ** 2 + bi[0] ** 2 - 1
    n2rad = (np.abs(2 * br[0] * br[1] + 2 * bi[0] * bi[1]).sum() + np.abs(br[1]).sum() ** 2 + np.abs(bi[1]).sum() ** 2) * (1 + 1e-9) + 1e-12
    Mu = eval_word(u, th, ph, br, bi, 1)
    Mv = eval_word(v, th, ph, br, bi, 1)
    dc = (Mu[0][0][0][0] + Mu[1][1][0][0] - Mv[0][0][0][0] - Mv[1][1][0][0]).real
    dg = (Mu[0][0][1][0] + Mu[1][1][1][0] - Mv[0][0][1][0] - Mv[1][1][1][0]).real
    dr = Mu[0][0][2][0] + Mu[1][1][2][0] + Mv[0][0][2][0] + Mv[1][1][2][0]
    drad = (np.abs(dg).sum() + dr) * (1 + 1e-9) + 1e-12
    return dict(rho=rho, d=(dc - drad, dc + drad), side_ok=bool(rew_lo > 0 and abs(n2c) > n2rad),
                d_ok=bool(abs(dc) > drad))
