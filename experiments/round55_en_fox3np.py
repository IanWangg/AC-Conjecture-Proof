#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.6, §3): the level-3 test of round55_en_foxlevel3.py, re-implemented
independently with numpy (larger bases, several relators).  Same criterion (proved in §1.6):
    t ~ s' in Q = G/K'K^l  iff  some g in M with g m_t g^-1 = m_s' has
    D_g = v_s' - g.v_t - (1 - m_s') u_g  in  S = (1 - m_s) Z + sum_i R.gradW_i
(S is the same for s' = s and s' = s^-1 because Z and R.gradW are left M-invariant and (1 - m^-1) = (1 - m)(-m^-1)).
Differences from round55_en_foxlevel3.py: Z is spanned explicitly by the Schreier vectors u_g + g.e_a - u_{g m_a}
(g in M, a in {x, y}) instead of a null space; u_g comes from a breadth-first search with positive letters only; S is put
in reduced row echelon form by numpy, membership is one matrix-vector product.
usage: round55_en_fox3np.py W1[,W2,...] s t1,t2,... BASES primes [maxM]
prints 'FOX3NP base i deg d |M| n l l rankS r sep k STRING' ('K' separated in Q, 'M' already in M, '-' not)."""
import sys, re
import numpy as np

def closure(gx, gy, maxn):
    d = len(gx); e = tuple(range(d)); elts = [e]; idx = {e: 0}; par = [None]; i = 0
    while i < len(elts):
        g = elts[i]
        for a, h in enumerate((gx, gy)):
            gh = tuple(h[j] for j in g)                 # apply g then h
            if gh not in idx:
                idx[gh] = len(elts); elts.append(gh); par.append((i, a))
        i += 1
        if len(elts) > maxn: return None
    return elts, idx, par

def rref(A, l):
    A = A % l; rows, cols = A.shape; r = 0; piv = []
    for c in range(cols):
        if r == rows: break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        p = r + nz[0]
        if p != r: A[[r, p]] = A[[p, r]]
        A[r] = (A[r] * pow(int(A[r, c]), l - 2, l)) % l
        oth = np.nonzero(A[:, c])[0]; oth = oth[oth != r]
        if len(oth): A[oth] = (A[oth] - np.outer(A[oth, c], A[r])) % l
        piv.append(c); r += 1
    return A[:r], np.array(piv, dtype=np.int64)

def run(Ws, s, ts, gx, gy, l, maxn):
    cl = closure(gx, gy, maxn)
    if cl is None: return None
    elts, idx, par = cl; n = len(elts)
    E = np.array(elts, dtype=np.int64)
    keys = {el.tobytes(): i for i, el in enumerate(E)}
    mul = np.empty((n, n), dtype=np.int64)              # mul[g, h] = index of g.h (apply g then h)
    for g in range(n):
        comp = E[:, E[g]]                               # row h = h[g[.]] = compose(g, h)
        mul[g] = [keys[row.tobytes()] for row in comp]
    gens = [idx[tuple(gx)], idx[tuple(gy)]]
    inv = np.empty(n, dtype=np.int64)
    for g in range(n): inv[g] = int(np.nonzero(mul[g] == 0)[0][0])
    def lmul(g, v):                                     # g.(v1, v2): e_h -> e_{g h}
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
        mW, gW = grad(W)
        assert mW == 0, 'relator does not die in M'
        rows += [lmul(h, gW) for h in range(n)]
    ms, vs = grad(s); msi, vsi = grad(''.join(c.swapcase() for c in reversed(s)))
    for g in range(n):
        for a in range(2):
            z = u[g].copy(); z[a * n + g] += 1; z -= u[mul[g, gens[a]]]
            rows.append((z - lmul(ms, z)) % l)
    S, piv = rref(np.array(rows, dtype=np.int64), l)
    def member(D):
        D = D % l
        return not np.any((D - D[piv] @ S) % l) if len(piv) else not np.any(D)
    res = ''
    for t in ts:
        mt, vt = grad(t); inM = False; conj = False
        for msp, vsp in ((ms, vs), (msi, vsi)):
            for g in range(n):
                if mul[mul[g, mt], inv[g]] != msp: continue
                inM = True
                ug = u[g]; D = vsp - lmul(g, vt) - (ug - lmul(msp, ug))
                if member(D): conj = True; break
            if conj: break
        res += 'M' if not inM else ('-' if conj else 'K')
    return n, len(piv), res

if __name__ == '__main__':
    Ws, s, ts = sys.argv[1].split(','), sys.argv[2], sys.argv[3].split(',')
    txt = open(sys.argv[4]).read().replace('\\\n', '').replace('\n', ' ')
    primes = [int(p) for p in sys.argv[5].split(',')]
    maxn = int(sys.argv[6]) if len(sys.argv) > 6 else 2000
    bases = re.findall(r'\bx\s*\[([^\]]*)\]\s*y\s*\[([^\]]*)\]', txt)
    for bi, (xs, ys) in enumerate(bases):
        gx = tuple(int(v) for v in xs.split(',')); gy = tuple(int(v) for v in ys.split(','))
        for l in primes:
            r = run(Ws, s, ts, gx, gy, l, maxn)
            if r is None: print('FOX3NP base', bi, 'deg', len(gx), '|M| >', maxn, 'skipped', flush=True); break
            n, rk, res = r
            print('FOX3NP base', bi, 'deg', len(gx), '|M|', n, 'l', l, 'rankS', rk, 'sep', sum(c in 'KM' for c in res), res, flush=True)
