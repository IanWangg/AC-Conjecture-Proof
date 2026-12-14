#!/usr/bin/env python3
"""Replay a K-free grid certificate: re-run every parametric Krawczyk box (cert3.kfree_box, ball/affine
arithmetic), check the gluing of neighbouring boxes and apply Poincare-Miranda; prints K0 such that for every
K >= K0 there is rho: G_K -> SU(3) with tr rho(u) not in {tr rho(v), conj tr rho(v)} (so u is not conjugate to
v^{+-1} in G_K).  Usage: pmcheck.py CERT.json"""
import sys, json, math, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round42_kfree_cert3 as C3
from round42_kfree_chart import Chart

TWO_PI_UP = 6.283185307179587  # >= 2 pi (2 pi = 6.28318530717958647692...)

def main():
    D = json.load(open(sys.argv[1]))
    q = {'W': D['W'], 'u': D['u'], 'v': D['v']}
    ch = Chart(D['s0'], D['t'])
    print('question %s: W = %s, u = %s, v = %s (tokens z = x^K, Z = x^-K, t = y, T = y^-1)' % (D.get('qi'), D['W'], D['u'], D['v']))
    e1, e2, nb = D['e1'], D['e2'], D['nb']
    B = {}
    bad = 0
    mind = 1e9
    for b in D['boxes']:
        i, j = b['i'], b['j']
        thc, h = np.array(b['thc']), b['h']
        assert thc[0] - h <= e1[i] and thc[0] + h >= e1[i + 1] and thc[1] - h <= e2[j] and thc[1] + h >= e2[j + 1]
        ok, info = C3.kfree_box(q, ch, thc, h, np.array(b['xic']), np.array(b['V']), np.array(b['r']))
        if not ok:
            bad += 1
        mind = min(mind, info['d1'], info['d2'])
        B[(i, j)] = (thc, np.array(b['xic']), np.array(b['V']), np.array(b['r']), info['Km'], info['Kr'])
    print('boxes', len(B), 'failed', bad, 'min trace-separation lower bound %.4f' % mind)
    assert len(B) == nb * nb
    # gluing: solution of box a on the shared edge lies in box b
    def glue(a, b, edge):
        tha, xa, Va, ra, Kma, Kra = B[a]; thb, xb, Vb, rb, _, _ = B[b]
        worst = 0.0
        for th in edge:
            th = np.array(th)
            Dv = (xa - xb) + Va @ (th - tha) - Vb @ (th - thb)
            slack = 1e-12 * (1 + np.abs(xa) + np.abs(xb))
            worst = max(worst, float(((np.abs(Dv + Kma) + Kra + slack) / rb).max()))
        return worst
    gw = 0.0
    for i in range(nb):
        for j in range(nb):
            if i + 1 < nb:
                ed = [(e1[i + 1], e2[j]), (e1[i + 1], e2[j + 1])]
                gw = max(gw, min(glue((i, j), (i + 1, j), ed), glue((i + 1, j), (i, j), ed)))
            if j + 1 < nb:
                ed = [(e1[i], e2[j + 1]), (e1[i + 1], e2[j + 1])]
                gw = max(gw, min(glue((i, j), (i, j + 1), ed), glue((i, j + 1), (i, j), ed)))
    print('gluing (either direction): worst ratio %.4f (must be < 1)' % gw)
    # Poincare-Miranda on [e1[0], e1[nb]] x [e2[0], e2[nb]]
    def phirange(a, comp, pts):
        th0, x, V, r, Km, Kr = B[a]
        lo, hi = 1e9, -1e9
        for th in pts:
            c = x[comp] + V[comp] @ (np.array(th) - th0) + Km[comp]
            s = Kr[comp] + 1e-12 * (1 + abs(x[comp]))
            lo = min(lo, c - s); hi = max(hi, c + s)
        return lo, hi
    lo1 = min(phirange((0, j), 0, [(e1[0], e2[j]), (e1[0], e2[j + 1])])[0] for j in range(nb))
    hi1 = max(phirange((nb - 1, j), 0, [(e1[nb], e2[j]), (e1[nb], e2[j + 1])])[1] for j in range(nb))
    lo2 = min(phirange((i, 0), 1, [(e1[i], e2[0]), (e1[i + 1], e2[0])])[0] for i in range(nb))
    hi2 = max(phirange((i, nb - 1), 1, [(e1[i], e2[nb]), (e1[i + 1], e2[nb])])[1] for i in range(nb))
    w1 = (e1[nb] - e1[0]) * (1 - 1e-12); w2 = (e2[nb] - e2[0]) * (1 - 1e-12)
    K01 = math.ceil((TWO_PI_UP + hi1 - lo1) / w1 * (1 + 1e-12))
    K02 = math.ceil((TWO_PI_UP + hi2 - lo2) / w2 * (1 + 1e-12))
    K0 = max(K01, K02, 2)
    ok = bad == 0 and gw < 1 and mind > 0
    print('phi1: min on left face %.6f, max on right face %.6f; phi2: min bottom %.6f, max top %.6f' % (lo1, hi1, lo2, hi2))
    print('rectangle widths %.6f %.6f -> K0 = %d' % (w1, w2, K0))
    print(('CERTIFIED: for every K >= %d, u is not conjugate to v or v^-1 in G_K' % K0) if ok else 'NOT CERTIFIED')

main()
