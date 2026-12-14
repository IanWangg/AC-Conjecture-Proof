#!/usr/bin/env python3
"""Krawczyk certification of SU(3) representations, affine-jet arithmetic (aj.py).
Generic affine parametrisation by box variables d (|d_q| <= rq):
  theta = thc + TH d,  phi = phc + PH d,  s = sc + SL d  (TH: 2xP, PH: 2xP, SL: 8xP exact float matrices),
  x -> A = diag(e^{i theta1}, e^{i theta2}, e^{-i(theta1+theta2)}),  z -> C (same with phi),
  y -> Y = exp(S0) exp(sum_k s_k G_k)  (exactly in SU(3); exp(S0) enclosed by the chart).
Equations F (10): 8 coordinates of the traceless anti-Hermitian part of W(A, C, Y), and 2 gauge rows t . s."""
import numpy as np, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round42_kfree_aj import AJ, aj_expi_diag, aj_linear, aj_expm, EPS, GROW, TINY, fro
import round42_kfree_s3num as S
GB = S.G

def build(q, ch, par, rq, words, cerr=(0.0, 0.0)):
    thc, TH, phc, PH, sc, SL = par
    A = aj_expi_diag(thc, TH, rq)
    Cm = aj_expi_diag(phc, PH, rq, cerr)
    Sc = np.tensordot(sc, GB, 1)
    Sq = np.tensordot(SL.T, GB, 1)          # (P,3,3)
    Sa = aj_linear(Sc, Sq, rq)
    Sa.e0 = EPS * 4 * (fro(Sc) + fro(Sq) @ rq) + TINY
    Sa.e1 = EPS * 4 * fro(Sq) + TINY
    E = aj_expm(Sa)
    Y = AJ.const(ch.Y0m, rq, e0=ch.Y0r).mul(E)
    L = {'x': A, 'X': A.conj(), 'z': Cm, 'Z': Cm.conj(), 't': Y, 'T': Y.H()}
    out = {}
    for w in words:
        R = None
        for c in q[w]:
            R = L[c] if R is None else R.mul(L[c])
        out[w] = R
    return out

def Faff(Wa, ch, par, rq):
    thc, TH, phc, PH, sc, SL = par
    P = len(rq)
    F0 = np.zeros(10); F1 = np.zeros((10, P)); F2 = np.zeros((10, P, P)); E0 = np.zeros(10); E1 = np.zeros((10, P))
    k = 0
    ent = lambda i, j: (Wa.c0[i, j], Wa.c1[:, i, j], Wa.c2[:, :, i, j])
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        a0, a1, a2 = ent(i, j); b0, b1, b2 = ent(j, i)
        p0, p1, p2 = (a0 - np.conj(b0)) / 2, (a1 - np.conj(b1)) / 2, (a2 - np.conj(b2)) / 2
        for part in (np.real, np.imag):
            F0[k] = part(p0); F1[k] = part(p1); F2[k] = part(p2); E0[k] = Wa.e0; E1[k] = Wa.e1; k += 1
    for (i, j) in ((0, 1), (1, 2)):
        a0, a1, a2 = ent(i, i); b0, b1, b2 = ent(j, j)
        F0[k] = np.imag(a0 - b0); F1[k] = np.imag(a1 - b1); F2[k] = np.imag(a2 - b2)
        E0[k] = 2 * Wa.e0; E1[k] = 2 * Wa.e1; k += 1
    E0 += EPS * (np.abs(F0) + np.abs(F1) @ rq + 0.5 * ((np.abs(F2) @ rq) @ rq))
    E1 += EPS * (np.abs(F1) + np.abs(F2) @ rq)
    t = ch.t
    for a in range(2):
        F0[8 + a] = t[a] @ sc
        F1[8 + a] = t[a] @ SL
        E0[8 + a] = 1e-15 * (np.abs(t[a]) @ np.abs(sc) + (np.abs(t[a]) @ np.abs(SL)) @ rq) + TINY
        E1[8 + a] = 1e-15 * (np.abs(t[a]) @ np.abs(SL)) + TINY
    return F0, F1, F2, E0 * GROW, E1 * GROW

def tr_enclose(Wa, rq):
    c = np.trace(Wa.c0)
    rad = (np.abs(np.trace(Wa.c1, axis1=1, axis2=2)) @ rq + 0.5 * ((np.abs(np.trace(Wa.c2, axis1=2, axis2=3)) @ rq) @ rq)
           + 3 * Wa.e0 + 3e-15 * (np.abs(Wa.c0).sum() + 1))
    return c, rad * GROW

def krawczyk(q, ch, par_seg, rq_seg, par, rq, unk, cerr=(0.0, 0.0)):
    """unk: indices of the unknown box variables (others are parameters).  G enclosure from the parameter-only
    evaluation (par_seg/rq_seg: unknown radii 0); Jacobian enclosure from the full box.  Returns (ok, info)."""
    seg = build(q, ch, par_seg, rq_seg, ('W',), cerr)
    F0, F1, F2, E0, E1 = Faff(seg['W'], ch, par_seg, rq_seg)
    prm = [i for i in range(len(rq)) if i not in unk]
    Gm = F0
    Gr = E0.copy()
    if prm:
        Gr = Gr + np.abs(F1[:, prm]) @ rq_seg[prm] + 0.5 * ((np.abs(F2[:, prm][:, :, prm]) @ rq_seg[prm]) @ rq_seg[prm])
    full = build(q, ch, par, rq, ('W', 'u', 'v'), cerr)
    F0f, F1f, F2f, E0f, E1f = Faff(full['W'], ch, par, rq)
    Jm = F1f[:, unk]
    Jr = np.abs(F2f[:, unk, :]) @ rq + E1f[:, unk]
    r = rq[unk]
    Cp = np.linalg.inv(Jm)
    aC = np.abs(Cp)
    Km = -(Cp @ Gm)
    Kr = aC @ Gr + EPS * (aC @ np.abs(Gm)) + TINY
    Bm = np.eye(10) - Cp @ Jm
    Br = aC @ Jr + EPS * (aC @ np.abs(Jm) + 1)
    Kr = (Kr + (np.abs(Bm) + Br) @ r) * GROW
    incl = bool(np.all(np.abs(Km) + Kr < r))
    tu, tur = tr_enclose(full['u'], rq); tv, tvr = tr_enclose(full['v'], rq); tw, twr = tr_enclose(full['W'], rq)
    d1 = abs(tu - tv) - tur - tvr
    d2 = abs(tu - np.conj(tv)) - tur - tvr
    w = tw.real - twr
    info = dict(contr=float(((np.abs(Km) + Kr) / r).max()), d1=float(d1), d2=float(d2), trW=float(w), Km=Km, Kr=Kr,
                normB=float(((np.abs(Bm) + Br).sum(1)).max()), tu=tu, tv=tv)
    return incl and d1 > 0 and d2 > 0 and w > 2.5, info

def kfree_par(thc, xic, V):
    """K-free box: d = (dth1, dth2, eta0..eta9); theta = thc + dth, xi = xic + V dth + eta"""
    P = 12
    TH = np.zeros((2, P)); TH[0, 0] = TH[1, 1] = 1
    PH = np.zeros((2, P)); PH[:, :2] = V[:2]; PH[0, 2] = PH[1, 3] = 1
    SL = np.zeros((8, P)); SL[:, :2] = V[2:]; SL[:, 4:] = np.eye(8)
    return (np.array(thc, float), TH, np.array(xic[:2], float), PH, np.array(xic[2:], float), SL)

def kfree_box(q, ch, thc, h, xic, V, r):
    par = kfree_par(thc, xic, V)
    rq_seg = np.concatenate([[h, h], np.zeros(10)])
    rq = np.concatenate([[h, h], r])
    return krawczyk(q, ch, par, rq_seg, par, rq, list(range(2, 12)))

def point_par(K, thc, sc):
    """K-specific system: d = (dth1, dth2, eta_s0..eta_s7); phi = K theta (mod 2 pi: phc reduced exactly is not
    needed, e^{i phi} only depends on phi mod 2 pi; we use phc = K*thc computed in floats; its rounding is passed to aj_expi_diag as cerr)."""
    P = 10
    TH = np.zeros((2, P)); TH[0, 0] = TH[1, 1] = 1
    PH = np.zeros((2, P)); PH[0, 0] = PH[1, 1] = K
    SL = np.zeros((8, P)); SL[:, 2:] = np.eye(8)
    return (np.array(thc, float), TH, K * np.array(thc, float), PH, np.array(sc, float), SL)

def point_box(q, ch, K, thc, sc, r):
    par = point_par(K, thc, sc)
    rq = np.array(r, float)
    cerr = 1.2e-16 * np.abs(par[2])   # phc = fl(K * thc): |phc - K thc| <= 2^-53 |phc|
    return krawczyk(q, ch, par, np.zeros(10), par, rq, list(range(10)), cerr)
