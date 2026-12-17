#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.6, §3): certificates for level-3 separations found by round55_en_fox3np.py
(numpy; several relators allowed), in the format of round55_en_fox3cert.py, checked by round55_en_fox3check.py.
For every target t, s' in {s, s^-1} and every g in M with g m_t g^-1 = m_s': a functional lam on R^2 that vanishes on
S = (1 - m_s) Z + sum_i R.gradW_i (= (1 - m_s') Z + ..., see round55_en_fox3np.py) with lam(D_g) != 0, read off the
reduced echelon form of S (lam = e_f - sum_p S[p, f] e_p for a free column f with residual(D_g)[f] != 0), and mu on R with
lam o (1 - m_s') = mu o Phi, obtained by integrating along the Cayley graph (mu[e] = 0, mu[h m_x] = mu[h] + c1[h],
mu[h m_y] = mu[h] + c2[h]); the checker verifies every equation.
usage: round55_en_fox3certnp.py W1[,W2,...] s t1,t2,... BASES base_index l OUT"""
import sys, os, re
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round55_en_fox3np import closure, rref

Ws, s, targets = sys.argv[1].split(','), sys.argv[2], sys.argv[3].split(',')
txt = open(sys.argv[4]).read().replace('\\\n', '').replace('\n', ' ')
bases = re.findall(r'\bx\s*\[([^\]]*)\]\s*y\s*\[([^\]]*)\]', txt)
xs, ys = bases[int(sys.argv[5])]; l = int(sys.argv[6])
gx = tuple(int(v) for v in xs.split(',')); gy = tuple(int(v) for v in ys.split(','))
elts, idx, par = closure(gx, gy, 10 ** 6); n = len(elts)
E = np.array(elts, dtype=np.int64); keys = {el.tobytes(): i for i, el in enumerate(E)}
mul = np.empty((n, n), dtype=np.int64)
for g in range(n): mul[g] = [keys[row.tobytes()] for row in E[:, E[g]]]
inv = np.array([int(np.nonzero(mul[g] == 0)[0][0]) for g in range(n)], dtype=np.int64)
gens = [idx[gx], idx[gy]]
def lmul(g, v):
    r = np.zeros(2 * n, dtype=np.int64); r[mul[g]] = v[:n]; r[n + mul[g]] = v[n:]; return r
def grad(w):
    m = 0; v = np.zeros(2 * n, dtype=np.int64)
    for c in w:
        if c == 'x': v[m] += 1; m = mul[m, gens[0]]
        elif c == 'y': v[n + m] += 1; m = mul[m, gens[1]]
        elif c == 'X': m = mul[m, inv[gens[0]]]; v[m] -= 1
        else: m = mul[m, inv[gens[1]]]; v[n + m] -= 1
    return m, v % l
u = np.zeros((n, 2 * n), dtype=np.int64)
for g in range(1, n):
    p, a = par[g]; u[g] = u[p]; u[g, a * n + p] += 1
u %= l
rows = []
for W in Ws:
    mW, gW = grad(W); assert mW == 0
    rows += [lmul(h, gW) for h in range(n)]
ms0, _ = grad(s)
for g in range(n):
    for a in range(2):
        z = u[g].copy(); z[a * n + g] += 1; z -= u[mul[g, gens[a]]]
        rows.append((z - lmul(ms0, z)) % l)
S, piv = rref(np.array(rows, dtype=np.int64), l)
pivset = set(int(p) for p in piv)
sinv = ''.join(c.swapcase() for c in reversed(s))
fmt = lambda p: ','.join(map(str, p))
out = open(sys.argv[7], 'w')
out.write('FOX3CERT %s %s l %d x %s y %s\n' % (','.join(Ws), s, l, fmt(gx), fmt(gy)))
# BFS order (positive letters) for integrating mu
order = list(range(n))   # closure() lists elements in BFS order with parents par[g] = (p, a), g = p * gen_a
for t in targets:
    mt, vt = grad(t); nb = 0
    for sgn, sw in ((1, s), (-1, sinv)):
        msp, vsp = grad(sw)
        for g in range(n):
            if mul[mul[g, mt], inv[g]] != msp: continue
            D = (vsp - lmul(g, vt) - (u[g] - lmul(msp, u[g]))) % l
            resid = (D - D[piv] @ S) % l
            fs = [f for f in np.nonzero(resid)[0] if int(f) not in pivset]
            assert fs, ('not separated', t, sgn)
            f = int(fs[0]); lam = np.zeros(2 * n, dtype=np.int64); lam[f] = 1
            for k, p in enumerate(piv): lam[p] = (-S[k, f]) % l
            assert int(lam @ D) % l != 0
            # c = lam o (1 - m_s'): c[comp, h] = lam[comp, h] - lam[comp, m_s' h]
            c1 = (lam[:n] - lam[mul[msp]]) % l; c2 = (lam[n:] - lam[n + mul[msp]]) % l
            mu = np.zeros(n, dtype=np.int64)
            for gg in order[1:]:
                p, a = par[gg]; mu[gg] = (mu[p] + (c1[p] if a == 0 else c2[p])) % l
            out.write('  %s %d g %s\n' % (t, sgn, fmt(elts[g])))
            for h in range(n):
                out.write('    %s %d %d %d\n' % (fmt(elts[h]), lam[h], lam[n + h], mu[h]))
            nb += 1
    print('certified', t, 'blocks', nb, flush=True)
out.close()
