#!/usr/bin/env python3
"""Sampled soundness test of the affine-jet enclosures used by the grid certificates (independent evaluation in
mpmath at 40 digits).  For random boxes of a grid certificate and random points d of each box (including box
corners), the exact values F(d), dF/dd_p(d) (p = 0..11) and tr u(d), tr v(d) are computed in mpmath and compared with
the jet claims:  F(d) in F0 + F1 d + F2[d,d]/2 +- E0,  dF/dd_p(d) in F1[:,p] + F2[:,p,:] d +- E1[:,p],
tr w(d) within the trace enclosure radius.  This tests the arithmetic; it is not a proof.
Usage: jetsample.py CERT.json nboxes nsamples seed"""
import sys, json, numpy as np, mpmath as mp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_cert3 as C3, round42_kfree_s3num as S
from round42_kfree_chart import Chart
mp.mp.dps = 40

def mpm(M):
    return mp.matrix([[mp.mpc(complex(M[i, j])) for j in range(3)] for i in range(3)])

G = [mpm(S.G[k]) for k in range(8)]

def Smat(s):
    R = mp.zeros(3, 3)
    for k in range(8):
        R += mp.mpf(s[k]) * G[k]
    return R

def word(w, L):
    R = mp.eye(3)
    for c in w:
        R = R * L[c]
    return R

def evalall(q, s0, t, thc, xic, V, d):
    """exact (40 digits) F (10), traces of W, u, v at box point d = (dth1, dth2, eta0..9)"""
    d = [mp.mpf(x) for x in d]
    th = [mp.mpf(thc[0]) + d[0], mp.mpf(thc[1]) + d[1]]
    xi = [mp.mpf(xic[k]) + mp.mpf(V[k][0]) * d[0] + mp.mpf(V[k][1]) * d[1] + d[2 + k] for k in range(10)]
    ph = xi[:2]; s = xi[2:]
    A = mp.diag([mp.expj(th[0]), mp.expj(th[1]), mp.expj(-th[0] - th[1])])
    C = mp.diag([mp.expj(ph[0]), mp.expj(ph[1]), mp.expj(-ph[0] - ph[1])])
    Y = mp.expm(Smat(s0)) * mp.expm(Smat(s))
    Yh = Y.H
    L = {'x': A, 'X': A.H, 'z': C, 'Z': C.H, 't': Y, 'T': Yh}
    W = word(q['W'], L)
    P = (W - W.H) / 2
    F = [mp.re(P[0, 1]), mp.im(P[0, 1]), mp.re(P[0, 2]), mp.im(P[0, 2]), mp.re(P[1, 2]), mp.im(P[1, 2]),
         mp.im(P[0, 0]) - mp.im(P[1, 1]), mp.im(P[1, 1]) - mp.im(P[2, 2])]
    F += [sum(mp.mpf(t[a][k]) * s[k] for k in range(8)) for a in range(2)]
    tr = lambda M: M[0, 0] + M[1, 1] + M[2, 2]
    return F, tr(W), tr(word(q['u'], L)), tr(word(q['v'], L))

def main():
    D = json.load(open(sys.argv[1])); nb = int(sys.argv[2]); ns = int(sys.argv[3]); rng = np.random.default_rng(int(sys.argv[4]))
    q = {'W': D['W'], 'u': D['u'], 'v': D['v']}
    ch = Chart(D['s0'], D['t'])
    worst = {'F': 0, 'dF': 0, 'tr': 0}
    nchk = 0
    for bi in rng.choice(len(D['boxes']), nb, replace=False):
        b = D['boxes'][bi]
        thc, h, xic, V, r = np.array(b['thc']), b['h'], np.array(b['xic']), np.array(b['V']), np.array(b['r'])
        par = C3.kfree_par(thc, xic, V)
        rq = np.concatenate([[h, h], r])
        full = C3.build(q, ch, par, rq, ('W', 'u', 'v'))
        F0, F1, F2, E0, E1 = C3.Faff(full['W'], ch, par, rq)
        trs = {w: C3.tr_enclose(full[w], rq) for w in ('W', 'u', 'v')}
        for k in range(ns):
            if k < 4:
                d = rq * rng.choice([-1.0, 1.0], len(rq))
            else:
                d = rq * rng.uniform(-1, 1, len(rq))
            Fx, tW, tu, tv = evalall(q, D['s0'], D['t'], thc, xic, V, d)
            pred = F0 + F1 @ d + 0.5 * (F2 @ d) @ d
            for i in range(10):
                err = abs(float(Fx[i] - mp.mpf(pred[i])))
                worst['F'] = max(worst['F'], err / E0[i])
            for w, tx in (('W', tW), ('u', tu), ('v', tv)):
                c, rad = trs[w]
                worst['tr'] = max(worst['tr'], abs(complex(tx) - c) / rad)
            # derivatives by central differences in 40-digit arithmetic (step 1e-12: error ~1e-24 * third derivative)
            hstep = mp.mpf('1e-12')
            for p in range(len(rq)):
                dp = [mp.mpf(x) for x in d]; dm = list(dp)
                dp[p] += hstep; dm[p] -= hstep
                Fp = evalall(q, D['s0'], D['t'], thc, xic, V, dp)[0]; Fm = evalall(q, D['s0'], D['t'], thc, xic, V, dm)[0]
                predp = F1[:, p] + F2[:, p, :] @ d
                for i in range(10):
                    der = (Fp[i] - Fm[i]) / (2 * hstep)
                    err = abs(float(der - mp.mpf(predp[i])))
                    worst['dF'] = max(worst['dF'], err / E1[i, p])
            nchk += 1
    print('%s: %d points in %d boxes; worst ratio |exact - jet polynomial| / jet remainder: F %.3g, dF %.3g, traces |exact - centre| / radius %.3g  -> %s'
          % (sys.argv[1].split('/')[-1], nchk, nb, worst['F'], worst['dF'], worst['tr'],
             'CONSISTENT' if max(worst.values()) < 1 else 'VIOLATION'))

main()
