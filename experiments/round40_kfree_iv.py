#!/usr/bin/env python3
"""Round 40, track kfree: rigorous interval Krawczyk certification on the real K-free curve.

Real system (round40_kfree_lib.py): A = diag(e^{i th}, .), C = diag(e^{i ph}, .), T = (b 1; |b|^2-1 conj b),
F = (Re w12, Im w12, Im w11) of W(A, C, T).  A zero of F with Re w11 > 0 and |b| != 1 is a solution of W = I
(lib docstring).  Two modes:
  arc mode:  parameter th in an interval TH, unknowns (ph, br, bi);
  K mode:    ph = K th, unknowns (th, br, bi)   (then C = A^K exactly: a representation of G_K).
Krawczyk: K(X) = m - Y F(m) + (I - Y J(X)) (X - m); K(X) inside int X implies a unique zero in X (for every
parameter value in TH), and all matrices of J(X) are nonsingular (so the zero depends continuously on th).
All arithmetic is mpmath `iv` (outward rounding); floats enter only as exact binary numbers.
"""
from mpmath import iv, mpf
import numpy as np

iv.prec = 60
ZERO = iv.mpf(0)
ONE = iv.mpf(1)


def I(x):
    return iv.mpf(x)


def hull(a, b):
    return iv.mpf([min(a.a, b.a), max(a.b, b.b)])


# complex intervals: (re, im); AD numbers: list of nv+1 complex intervals [val, d_0, ..., d_{nv-1}]
def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def ad_mul(p, q):
    v = cmul(p[0], q[0])
    out = [v]
    for k in range(1, len(p)):
        out.append(cadd(cmul(p[0], q[k]), cmul(p[k], q[0])))
    return out


def ad_add(p, q):
    return [cadd(a, b) for a, b in zip(p, q)]


def mat_mul(M, N):
    return [[ad_add(ad_mul(M[i][0], N[0][j]), ad_mul(M[i][1], N[1][j])) for j in range(2)] for i in range(2)]


def diag_left(e, M):
    """diag(e, e^-1) * M with e = [val, derivs] AD of e^{i alpha} (and e^-1 = conj on the torus)"""
    einv = [(c[0], -c[1]) if k == 0 else None for k, c in enumerate(e)]
    # derivative of e^{-i alpha} is the conjugate of derivative of e^{i alpha} (alpha real)
    einv = [(c[0], -c[1]) for c in e]
    return [[ad_mul(e, M[0][j]) for j in range(2)], [ad_mul(einv, M[1][j]) for j in range(2)]]


def segments(w):
    """split token word into [(a0,c0), s1, (a1,c1), s2, ...]: diagonal exponents (x-count a, z-count c), t/T"""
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


class System:
    """mode 'arc': vars (ph, br, bi), parameter th (interval); mode 'K': vars (th, br, bi), ph = K th"""

    def __init__(self, W, mode, K=None):
        self.W, self.mode, self.K = W, mode, K
        self.segW = segments(W)

    def eval_word(self, seg, th, ph, br, bi):
        """AD evaluation of a word.  Slots: 0 = ph (arc) / th (K mode), 1 = br, 2 = bi, and in arc mode 3 = th."""
        mode, K = self.mode, self.K
        nv = 4 if mode == 'arc' else 3
        zero_c = (ZERO, ZERO)
        z = [zero_c] * nv

        def adconst(c):
            return [c] + z

        def T_entry(val, dbr, dbi):
            e = [val] + z
            e[2], e[3] = dbr, dbi
            return e
        b = (br, bi)
        bb = (br, -bi)
        n2 = br * br + bi * bi - 1
        T = [[T_entry(b, (ONE, ZERO), (ZERO, ONE)), adconst((ONE, ZERO))],
             [T_entry((n2, ZERO), (2 * br, ZERO), (2 * bi, ZERO)), T_entry(bb, (ONE, ZERO), (ZERO, -ONE))]]
        Ti = [[T_entry(bb, (ONE, ZERO), (ZERO, -ONE)), adconst((-ONE, ZERO))],
              [T_entry((-n2, ZERO), (-2 * br, ZERO), (-2 * bi, ZERO)), T_entry(b, (ONE, ZERO), (ZERO, ONE))]]
        M = [[adconst((ONE, ZERO)), adconst(zero_c)], [adconst(zero_c), adconst((ONE, ZERO))]]
        for s in reversed(seg):
            if isinstance(s, tuple):
                a, c = s
                if a == 0 and c == 0:
                    continue
                alpha = a * th + c * ph
                ca, sa = iv.cos(alpha), iv.sin(alpha)
                e = [(ca, sa)] + z
                if mode == 'arc':
                    e[1] = (-c * sa, c * ca)
                    e[4] = (-a * sa, a * ca)
                else:
                    da = a + c * K
                    e[1] = (-da * sa, da * ca)
                M = diag_left(e, M)
            else:
                M = mat_mul(T if s == 't' else Ti, M)
        return M

    def args(self, X, TH=None):
        if self.mode == 'arc':
            return TH, X[0], X[1], X[2]
        th = X[0]
        return th, self.K * th, X[1], X[2]

    def F_J(self, X, TH=None):
        th, ph, br, bi = self.args(X, TH)
        M = self.eval_word(self.segW, th, ph, br, bi)
        w12, w11 = M[0][1], M[0][0]
        F = [w12[0][0], w12[0][1], w11[0][1]]
        nv = len(w12) - 1
        J = [[w12[k + 1][0] for k in range(nv)], [w12[k + 1][1] for k in range(nv)], [w11[k + 1][1] for k in range(nv)]]
        return F, J, M

    def trace(self, w, X, TH=None):
        th, ph, br, bi = self.args(X, TH)
        M = self.eval_word(segments(w), th, ph, br, bi)
        return M[0][0][0][0] + M[1][1][0][0], M[0][0][0][1] + M[1][1][0][1]


def inside(a, b):
    """interval a strictly inside interval b"""
    return a.a > b.a and a.b < b.b


def krawczyk(sysm, X, TH=None):
    """returns (ok, KX)"""
    m = [I(mpf(x.mid)) for x in X]
    Fm, _, _ = sysm.F_J(m, TH)
    _, JX, _ = sysm.F_J(X, TH)
    # float Jacobian at the midpoint for Y
    Jm = np.array([[float(JX[i][j].mid) for j in range(3)] for i in range(3)])
    try:
        Yf = np.linalg.inv(Jm)
    except np.linalg.LinAlgError:
        return False, None
    Y = [[I(mpf(float(Yf[i][j]))) for j in range(3)] for i in range(3)]
    KX = []
    for i in range(3):
        s = m[i]
        for j in range(3):
            s = s - Y[i][j] * Fm[j]
        for j in range(3):
            c = (ONE if i == j else ZERO)
            for k in range(3):
                c = c - Y[i][k] * JX[k][j]
            s = s + c * (X[j] - m[j])
        KX.append(s)
    ok = all(inside(KX[i], X[i]) for i in range(3))
    return ok, KX


def box(center, rad):
    return [iv.mpf([mpf(float(c)) - mpf(float(r)), mpf(float(c)) + mpf(float(r))]) for c, r in zip(center, rad)]


def check_box(sysm, X, u, v, TH=None):
    """Krawczyk + side conditions on X: Re w11 > 0, |b|^2 != 1, tr u - tr v != 0 (real part; traces are real on
    the locus).  Returns dict or None."""
    ok, KX = krawczyk(sysm, X, TH)
    if not ok:
        return None
    th, ph, br, bi = sysm.args(X, TH)
    _, _, M = sysm.F_J(X, TH)
    rew11 = M[0][0][0][0]
    n2 = br * br + bi * bi - 1
    tu = sysm.trace(u, X, TH)
    tv = sysm.trace(v, X, TH)
    d = tu[0] - tv[0]
    res = dict(K=KX, rew11=rew11, n2=n2, d=d)
    res['side_ok'] = rew11.a > 0 and (n2.a > 0 or n2.b < 0)
    res['d_ok'] = d.a > 0 or d.b < 0
    return res


def slanted_check(sysm, th_m, m, v, TH, Q, u, w):
    """Parametric Krawczyk on a slanted box: for th in TH, p in m + v (th - th_m) + Q.
    m: float center (zero at th_m numerically), v: float tangent dp/dth, Q: list of 3 intervals around 0.
    Returns dict or None.  Mean value form in th:  G(0, th) in G0 + Gth(TH) (th - th_m)."""
    thm = I(mpf(float(th_m)))
    mI = [I(mpf(float(x))) for x in m]
    vI = [I(mpf(float(x))) for x in v]
    dTH = TH - thm
    Pline = [mI[k] + vI[k] * dTH for k in range(3)]
    Pfull = [Pline[k] + Q[k] for k in range(3)]
    G0, J0, _ = sysm.F_J(mI, thm)
    _, Jl, _ = sysm.F_J(Pline, TH)
    Gth = [sum((Jl[i][k] * vI[k] for k in range(3)), ZERO) + Jl[i][3] for i in range(3)]
    Fful, Jf, M = sysm.F_J(Pfull, TH)
    Jm = np.array([[float(J0[i][j].mid) for j in range(3)] for i in range(3)])
    try:
        Yf = np.linalg.inv(Jm)
    except np.linalg.LinAlgError:
        return None
    Y = [[I(mpf(float(Yf[i][j]))) for j in range(3)] for i in range(3)]
    Gc = [G0[i] + Gth[i] * dTH for i in range(3)]
    KQ = []
    for i in range(3):
        s = ZERO
        for j in range(3):
            s = s - Y[i][j] * Gc[j]
        for j in range(3):
            c = (ONE if i == j else ZERO)
            for k in range(3):
                c = c - Y[i][k] * Jf[k][j]
            s = s + c * Q[j]
        KQ.append(s)
    if not all(inside(KQ[i], Q[i]) for i in range(3)):
        return None
    th, ph, br, bi = sysm.args(Pfull, TH)
    rew11 = M[0][0][0][0]
    n2 = br * br + bi * bi - 1
    tu = sysm.trace(u, Pfull, TH)
    tv = sysm.trace(w, Pfull, TH)
    d = tu[0] - tv[0]
    return dict(KQ=KQ, Pfull=Pfull, rew11=rew11, n2=n2, d=d,
                side_ok=(rew11.a > 0 and (n2.a > 0 or n2.b < 0)), d_ok=(d.a > 0 or d.b < 0))


def zero_encl(m, v, th_m, th, KQ):
    """enclosure of the zero at parameter th (a point) from a successful slanted box"""
    t = I(mpf(float(th))) - I(mpf(float(th_m)))
    return [I(mpf(float(m[k]))) + I(mpf(float(v[k]))) * t + KQ[k] for k in range(3)]
