#!/usr/bin/env python3
"""Independent check of SU(3) point certificates (mpmath interval arithmetic, separate code path from cert3/aj).
Each JSON line: K, s0 (chart: Y0 = exp(sum s0_k G_k)), t (gauge rows), thc, sc (centre), r (box radii), W, u, v.
Unknowns x = (theta1, theta2, s_0..s_7) in X = centre + [-r, r]; rho(x) = diag(e^{i th1}, e^{i th2}, e^{-i(th1+th2)}),
rho(y) = Y0 exp(sum s_k G_k) (exactly in SU(3)), rho(x^K) = rho(x)^K.  Equations: 8 coordinates of the traceless
anti-Hermitian part of W, and t . s = 0.  Krawczyk: K(X) = c - C F(c) + (I - C J(X))(X - c) inside int X proves a
unique zero in X; then |tr u - tr v| > 0, |tr u - conj tr v| > 0 and Re tr W > 2.5 (so W = I) on X prove that
u is conjugate neither to v nor to v^-1 in G_K.  Usage: ivcheck.py FILE.jsonl"""
import sys, json
from mpmath import iv, mpf
iv.prec = 120

def G_list():
    Z = lambda: [[iv.mpc(0), iv.mpc(0), iv.mpc(0)] for _ in range(3)]
    G = []
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        M = Z(); M[i][j] = iv.mpc(1); M[j][i] = iv.mpc(-1); G.append(M)
        M = Z(); M[i][j] = iv.mpc(0, 1); M[j][i] = iv.mpc(0, 1); G.append(M)
    M = Z(); M[0][0] = iv.mpc(0, 1); M[1][1] = iv.mpc(0, -1); G.append(M)
    M = Z(); M[1][1] = iv.mpc(0, 1); M[2][2] = iv.mpc(0, -1); G.append(M)
    return G
GL = G_list()

def cj(z):
    return iv.mpc(z.real, -z.imag)

def mm(A, B):
    return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j] for j in range(3)] for i in range(3)]
def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
def msc(A, c):
    return [[A[i][j] * c for j in range(3)] for i in range(3)]
def mH(A):
    return [[cj(A[j][i]) for j in range(3)] for i in range(3)]
def eye():
    return [[iv.mpc(1 if i == j else 0) for j in range(3)] for i in range(3)]
def zero():
    return [[iv.mpc(0) for j in range(3)] for i in range(3)]
def ball(rad):  # complex interval of modulus <= rad (square)
    return iv.mpc(iv.mpf([-rad, rad]), iv.mpf([-rad, rad]))
def mabs(z):  # upper bound of |z|
    return float(iv.sqrt(z.real ** 2 + z.imag ** 2).b)
def norm_inf(A):
    return max(sum(mabs(A[i][j]) for j in range(3)) for i in range(3))

def expm_iv(S, N=60):
    """exp of an interval matrix with ||S||_inf <= rho: Taylor + remainder (entrywise <= norm)"""
    rho = norm_inf(S)
    R = eye(); T = eye()
    for k in range(1, N + 1):
        T = msc(mm(T, S), iv.mpf(1) / k)
        R = madd(R, T)
    fac = mpf(1)
    for k in range(1, N + 2):
        fac *= k
    assert rho < (N + 2) / 2
    rem = float(mpf(rho) ** (N + 1) / fac * 2)
    return [[R[i][j] + ball(rem) for j in range(3)] for i in range(3)]

def Smat(s):
    S = zero()
    for k in range(8):
        S = madd(S, msc(GL[k], s[k]))
    return S

def check(rec):
    K = rec['K']
    s0 = [iv.mpf(v) for v in rec['s0']]
    Y0 = expm_iv(Smat(s0))
    c = [mpf(v) for v in rec['thc'] + rec['sc']]
    r = [mpf(v) for v in rec['r']]
    X = [iv.mpf([c[k] - r[k], c[k] + r[k]]) for k in range(10)]
    t = [[iv.mpf(v) for v in row] for row in rec['t']]

    def evalF(xs, deriv):
        th1, th2 = xs[0], xs[1]
        s = xs[2:]
        angs = [th1, th2, -th1 - th2]
        dang = [[1, 0], [0, 1], [-1, -1]]
        ea = [iv.mpc(iv.cos(a), iv.sin(a)) for a in angs]
        ec = [iv.mpc(iv.cos(K * a), iv.sin(K * a)) for a in angs]
        diag = lambda v: [[v[i] if i == j else iv.mpc(0) for j in range(3)] for i in range(3)]
        A, Ai, C, Ci = diag(ea), diag([cj(z) for z in ea]), diag(ec), diag([cj(z) for z in ec])
        S = Smat(s)
        rho = norm_inf(S)
        assert rho < 1e-3
        E = madd(madd(eye(), S), [[ball(rho * rho) for j in range(3)] for i in range(3)])   # ||e^S - I - S|| <= rho^2
        Y = mm(Y0, E); Yi = mH(Y)
        L = {'x': A, 'X': Ai, 'z': C, 'Z': Ci, 't': Y, 'T': Yi}
        def word(w):
            R = eye()
            for ch in w:
                R = mm(R, L[ch])
            return R
        W = word(rec['W'])
        out = {'W': W, 'u': word(rec['u']), 'v': word(rec['v'])}
        if not deriv:
            return out
        # derivatives of letters w.r.t. the 10 unknowns
        dL = {}
        for a in range(2):
            dA = diag([iv.mpc(0, 1) * ea[d] * dang[d][a] for d in range(3)])
            dC = diag([iv.mpc(0, K) * ec[d] * dang[d][a] for d in range(3)])
            dL[a] = {'x': dA, 'X': mH(dA), 'z': dC, 'Z': mH(dC), 't': zero(), 'T': zero()}
        for k in range(8):
            dE = madd(GL[k], [[ball(2 * rho) for j in range(3)] for i in range(3)])  # ||d e^S/ds_k - G_k|| <= e^rho - 1
            dY = mm(Y0, dE)
            dL[2 + k] = {'x': zero(), 'X': zero(), 'z': zero(), 'Z': zero(), 't': dY, 'T': mH(dY)}
        w = rec['W']
        pre = [eye()]
        for ch in w:
            pre.append(mm(pre[-1], L[ch]))
        suf = [eye()]
        for ch in reversed(w):
            suf.append(mm(L[ch], suf[-1]))
        suf = suf[::-1]
        dW = []
        for p in range(10):
            D = zero()
            for pos, ch in enumerate(w):
                D = madd(D, mm(mm(pre[pos], dL[p][ch]), suf[pos + 1]))
            dW.append(D)
        out['dW'] = dW
        return out

    def Fvec(W, s):
        P = [[(W[i][j] - cj(W[j][i])) * iv.mpf(0.5) for j in range(3)] for i in range(3)]
        v = []
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            v += [P[i][j].real, P[i][j].imag]
        v += [P[0][0].imag - P[1][1].imag, P[1][1].imag - P[2][2].imag]
        v += [sum((t[a][k] * s[k] for k in range(8)), iv.mpf(0)) for a in range(2)]
        return v
    def Jcol(dWp, p):
        v = Fvec(dWp, [iv.mpf(1 if k + 2 == p else 0) for k in range(8)])
        return v
    cpt = [iv.mpf(v) for v in c]
    o0 = evalF(cpt, False)
    F0 = Fvec(o0['W'], cpt[2:])
    oX = evalF(X, True)
    J = [[None] * 10 for _ in range(10)]
    for p in range(10):
        col = Jcol(oX['dW'][p], p)
        for i in range(10):
            J[i][p] = col[i]
    # preconditioner: float inverse of the midpoint (exact floats, used as exact numbers)
    import numpy as np
    Jm = np.array([[float(J[i][p].mid) for p in range(10)] for i in range(10)])
    Cp = np.linalg.inv(Jm)
    ok = True
    worst = 0.0
    for i in range(10):
        acc = iv.mpf(0)
        for k in range(10):
            acc += -iv.mpf(Cp[i, k]) * F0[k]
        for p in range(10):
            bip = iv.mpf(1 if i == p else 0)
            for k in range(10):
                bip -= iv.mpf(Cp[i, k]) * J[k][p]
            acc += bip * iv.mpf([-r[p], r[p]])
        # need acc inside (-r_i, r_i)
        rat = max(abs(float(acc.a)), abs(float(acc.b))) / float(r[i])
        worst = max(worst, rat)
        if not (acc.a > -r[i] and acc.b < r[i]):
            ok = False
    tu = sum((oX['u'][i][i] for i in range(3)), iv.mpc(0)); tv = sum((oX['v'][i][i] for i in range(3)), iv.mpc(0))
    tW = sum((oX['W'][i][i] for i in range(3)), iv.mpc(0))
    d1 = tu - tv; d2 = tu - cj(tv)
    sep1 = not (d1.real.a <= 0 <= d1.real.b and d1.imag.a <= 0 <= d1.imag.b)
    sep2 = not (d2.real.a <= 0 <= d2.real.b and d2.imag.a <= 0 <= d2.imag.b)
    wok = tW.real.a > 2.5
    return ok and sep1 and sep2 and wok, worst, sep1, sep2, wok

def main():
    nok = nbad = 0
    for line in open(sys.argv[1]):
        if not line.strip():
            continue
        rec = json.loads(line)
        ok, worst, s1, s2, w = check(rec)
        print('Q%d K=%d %s (Krawczyk ratio %.3g, sep %s %s, W=I %s)' % (rec['qi'], rec['K'], 'OK' if ok else 'FAIL', worst, s1, s2, w))
        nok += ok; nbad += (not ok)
    print('ALL OK' if nbad == 0 else 'FAILURES %d' % nbad, '(%d lines)' % (nok + nbad))

if __name__ == '__main__':
    main()
