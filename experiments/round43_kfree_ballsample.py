#!/usr/bin/env python3
"""Round 43 kfree: sampled soundness test of round43_kfree_ballcheck.py against a direct high-precision evaluation.

For a few boxes of a grid certificate, the checker's sub-box enclosures (G for g(theta) = F(theta, xic + V(theta -
thc)), the Jacobian enclosure J_c +- Jr of dF/deta on the box, the trace ranges) are compared with mpmath at 40
digits at random points of the sub-box (theta in the sub-box, eta in [-r, r]): F, dF/deta (central differences,
step 1e-18) and the traces are evaluated from scratch (mpmath.expm for the chart).  Every sampled value must lie in
its enclosure.  This tests the implementation; it is not a proof.
Usage: python3 round43_kfree_ballsample.py CERT.json NBOXES NPTS [SEED]"""
import sys, json, random
import numpy as np
import mpmath
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round43_kfree_ballcheck as BC

mpmath.mp.dps = 40


def Gbasis():
    j = mpmath.mpc(0, 1)
    G = []
    for (a, b) in ((0, 1), (0, 2), (1, 2)):
        M = mpmath.zeros(3, 3); M[a, b] = 1; M[b, a] = -1; G.append(M)
        M = mpmath.zeros(3, 3); M[a, b] = j; M[b, a] = j; G.append(M)
    M = mpmath.zeros(3, 3); M[0, 0] = j; M[1, 1] = -j; G.append(M)
    M = mpmath.zeros(3, 3); M[1, 1] = j; M[2, 2] = -j; G.append(M)
    return G


GB = Gbasis()


def S_of(c):
    M = mpmath.zeros(3, 3)
    for k in range(8):
        M += c[k] * GB[k]
    return M


def diag3(a, b):
    j = mpmath.mpc(0, 1)
    M = mpmath.zeros(3, 3)
    M[0, 0] = mpmath.exp(j * a); M[1, 1] = mpmath.exp(j * b); M[2, 2] = mpmath.exp(-j * (a + b))
    return M


def evalF(D, Y0, th, xi, words):
    A = diag3(th[0], th[1]); C = diag3(xi[0], xi[1])
    Y = Y0 * mpmath.expm(S_of(xi[2:]))
    Ai = A.H; Ci = C.H; Yi = Y.H
    L = {'x': A, 'X': Ai, 'z': C, 'Z': Ci, 't': Y, 'T': Yi}
    out = {}
    for name in words:
        R = mpmath.eye(3)
        for ch in D[name]:
            R = R * L[ch]
        out[name] = R
    W = out['W']
    P = (W - W.H) / 2
    F = [mpmath.re(P[0, 1]), mpmath.im(P[0, 1]), mpmath.re(P[0, 2]), mpmath.im(P[0, 2]), mpmath.re(P[1, 2]),
         mpmath.im(P[1, 2]), mpmath.im(W[0, 0] - W[1, 1]), mpmath.im(W[1, 1] - W[2, 2])]
    t = D['t']
    for a in range(2):
        F.append(sum(mpmath.mpf(t[a][k]) * xi[2 + k] for k in range(8)))
    return F, out


def main():
    D = json.load(open(sys.argv[1]))
    nbox, npts = int(sys.argv[2]), int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    rnd = random.Random(seed)
    cfg = {'D': D, 'W': D['W'], 'u': D['u'], 'v': D['v'], 'Y0': BC.chart_Y0(D['s0'])}
    Y0 = mpmath.expm(S_of([mpmath.mpf(x) for x in D['s0']]))
    worst = {'G': 0.0, 'J': 0.0, 'tr': 0.0}
    nchk = 0
    for bi in rnd.sample(range(len(D['boxes'])), nbox):
        b = D['boxes'][bi]
        res, I = BC.check_boxes(cfg, [b], 2, want=True)
        thc, xic, V, r = b['thc'], b['xic'], b['V'], b['r']
        for n in range(len(I['rows'])):
            thk, hk = I['th_k'][n], I['hk'][n]
            for _ in range(npts):
                dth = [mpmath.mpf(rnd.uniform(-1, 1)) * hk[0], mpmath.mpf(rnd.uniform(-1, 1)) * hk[1]]
                th = [mpmath.mpf(thk[0]) + dth[0], mpmath.mpf(thk[1]) + dth[1]]
                base = [mpmath.mpf(xic[i]) + mpmath.mpf(V[i][0]) * (th[0] - mpmath.mpf(thc[0]))
                        + mpmath.mpf(V[i][1]) * (th[1] - mpmath.mpf(thc[1])) for i in range(10)]
                # g(theta) in G
                F0, _ = evalF(D, Y0, th, base, ['W'])
                for i in range(10):
                    dev = abs(float(F0[i]) - I['Gm'][n][i]) / I['Gr'][n][i]
                    worst['G'] = max(worst['G'], dev)
                # random eta: Jacobian and traces
                eta = [mpmath.mpf(rnd.uniform(-1, 1)) * r[i] for i in range(10)]
                xi = [base[i] + eta[i] for i in range(10)]
                F1, out = evalF(D, Y0, th, xi, ['W', 'u', 'v'])
                h = mpmath.mpf(10) ** -18
                for jv in range(10):
                    xp = list(xi); xm = list(xi); xp[jv] += h; xm[jv] -= h
                    Fp, _ = evalF(D, Y0, th, xp, ['W']); Fm, _ = evalF(D, Y0, th, xm, ['W'])
                    for i in range(10):
                        dJ = float((Fp[i] - Fm[i]) / (2 * h))
                        dev = abs(dJ - I['Jm'][n][i][jv]) / I['Jr'][n][i][jv] if I['Jr'][n][i][jv] > 0 else (0.0 if abs(dJ - I['Jm'][n][i][jv]) < 1e-12 else 9e9)
                        worst['J'] = max(worst['J'], dev)
                for nm, c, cr in (('u', I['tu'][n], I['tur'][n]), ('v', I['tv'][n], I['tvr'][n]), ('W', I['tw'][n], I['twr'][n])):
                    M = out[nm]
                    tr = complex(M[0, 0] + M[1, 1] + M[2, 2])
                    worst['tr'] = max(worst['tr'], abs(tr - c) / cr)
                nchk += 1
    print('%s: %d boxes, %d sub-boxes each, %d sampled points: worst |exact - mid| / radius: G %.4f, J %.4f, traces %.4f'
          % (sys.argv[1].split('/')[-1], nbox, 4, nchk, worst['G'], worst['J'], worst['tr']))
    print('ALL INSIDE' if max(worst.values()) < 1 else 'OUTSIDE ENCLOSURE')


if __name__ == '__main__':
    main()
