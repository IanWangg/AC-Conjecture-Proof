#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.6): write functional certificates for level-3 (Fox / Magnus) separations, checked
by round55_en_fox3check.py.  For each target t, s' in {s, s^-1} and every g in M with g m_t g^-1 = m_s': a functional lam on
R^2 (R = F_l[M]) vanishing on (1 - m_s') ker(Phi) + R.gradW with lam(D_g) != 0, and mu with lam o (1 - m_s') = mu o Phi.
Uses the module round55_en_foxlevel3.py (same directory).
usage: round55_en_fox3cert.py W s t1,t2,... BASES base_index l OUT   (BASES as for round55_en_foxlevel3.py)"""
import sys, re
import importlib.util
import os
spec = importlib.util.spec_from_file_location('fl3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round55_en_foxlevel3.py'))
fl3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(fl3)
fl3.MAXM = 400
W, s = sys.argv[1], sys.argv[2]; targets = sys.argv[3].split(','); l = int(sys.argv[6])
txt = open(sys.argv[4]).read().replace('\\\n', '').replace('\n', ' ')
bases = re.findall(r'\bx\s*\[([^\]]*)\]\s*y\s*\[([^\]]*)\]', txt)
xs, ys = bases[int(sys.argv[5])]
gx = tuple(int(v) for v in xs.split(',')); gy = tuple(int(v) for v in ys.split(','))
elts, idx, word = fl3.closure(gx, gy)
Rg = fl3.Ring(elts, idx, l); n = Rg.n
mW, gW = fl3.mu(W, Rg, gx, gy)
def lm(g, v): return Rg.lmul(g, v[:n]) + Rg.lmul(g, v[n:])
RW = [lm(g, gW) for g in range(n)]
Z = fl3.nullspace_Z(Rg, gx, gy)
ug = {g: fl3.mu(word[elts[g]], Rg, gx, gy)[1] for g in range(n)}
sinv = ''.join(c.swapcase() for c in reversed(s))
def solve_left(rows, rhs):
    """find coefficient vector c with sum_i c_i rows[i] = rhs (over F_l), or None"""
    m = len(rows); L = len(rhs)
    # Gaussian elimination on columns: unknowns c (m), equations L
    A = [[rows[i][j] for i in range(m)] + [rhs[j]] for j in range(L)]
    piv = []; r = 0
    for c in range(m):
        pr = next((k for k in range(r, L) if A[k][c]), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]; iv = pow(A[r][c], l - 2, l); A[r] = [x * iv % l for x in A[r]]
        for k in range(L):
            if k != r and A[k][c]:
                f = A[k][c]; A[k] = [(x - f * y) % l for x, y in zip(A[k], A[r])]
        piv.append(c); r += 1
    if any(A[k][m] for k in range(r, L)): return None
    sol = [0] * m
    for k, c in enumerate(piv): sol[c] = A[k][m]
    return sol
def annihilator(vecs, dim):
    """basis of {lam : <lam, v> = 0 for v in vecs}"""
    basis = fl3.rowreduce(vecs, l)
    pivs = [p for p, b in basis]
    free = [c for c in range(dim) if c not in pivs]
    out = []
    for fcol in free:
        lam = [0] * dim; lam[fcol] = 1
        for p, b in basis: lam[p] = (-b[fcol]) % l
        out.append(lam)
    return out
# Phi as functional map: mu o Phi = (mu^x - mu, mu^y - mu) with (mu^x)[h] = mu[h m_x]; rows of Phi^T: for each k in M,
# the functional e_k o Phi on R^2
gxi, gyi = idx[gx], idx[gy]
PhiRows = []
for k in range(n):
    f = [0] * (2 * n)
    # <e_k, Phi(z)> = z1[k m_x^-1] - z1[k] + z2[k m_y^-1] - z2[k]
    kxi = Rg.mul[k][idx[fl3.pinv(gx)]]; kyi = Rg.mul[k][idx[fl3.pinv(gy)]]
    f[kxi] = (f[kxi] + 1) % l; f[k] = (f[k] - 1) % l
    f[n + kyi] = (f[n + kyi] + 1) % l; f[n + k] = (f[n + k] - 1) % l
    PhiRows.append(f)
out = open(sys.argv[7], 'w')
fmt = lambda p: ','.join(map(str, p))
out.write('FOX3CERT %s %s l %d x %s y %s\n' % (W, s, l, fmt(gx), fmt(gy)))
for t in targets:
    mt, vt = fl3.mu(t, Rg, gx, gy)
    for sgn, sw in ((1, s), (-1, sinv)):
        ms, vs = fl3.mu(sw, Rg, gx, gy)
        om = lambda v: [(a - b) % l for a, b in zip(v, lm(ms, v))]
        B = [om(z) for z in Z] + RW
        ann = annihilator(B, 2 * n)
        gs = [g for g in range(n) if Rg.mul[Rg.mul[g][mt]][idx[fl3.pinv(elts[g])]] == ms]
        for g in gs:
            D = [(a - b - c) % l for a, b, c in zip(vs, lm(g, vt), om(ug[g]))]
            lam = next((a for a in ann if sum(x * y for x, y in zip(a, D)) % l), None)
            assert lam is not None, ('not separated', t, sgn)
            # lam o (1 - m_s'): functional v -> <lam, v - m.v>
            lam1 = [(a - b) % l for a, b in zip(lam, [0] * (2 * n))]
            # compute functional lam o (1 - m): coefficient at basis vector e_h (component c): lam[e_h] - lam[m.e_h] = lam[h] - lam[m h]
            comp = []
            for c in range(2):
                for h in range(n):
                    comp.append((lam[c * n + h] - lam[c * n + Rg.mul[ms][h]]) % l)
            muv = solve_left(PhiRows, comp)
            assert muv is not None
            out.write('  %s %d g %s\n' % (t, sgn, fmt(elts[g])))
            for h in range(n):
                out.write('    %s %d %d %d\n' % (fmt(elts[h]), lam[h], lam[n + h], muv[h]))
    print('certified', t, flush=True)
out.close()
