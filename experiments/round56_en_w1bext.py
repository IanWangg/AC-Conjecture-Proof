#!/usr/bin/env python3
"""Round 56 en (research/round-56-en.md §1.4): level-3 extensions mu_N of the h1 > 0 modules of the bases of
Gbar_W1 = <x, y | W1, nu W1> (EPI/MOD files of round56_en_epimods.g / round56_en_limods.g), mu_N(w) = [[rho(w), rho(grad w) N],
[0, I_h]] (row vectors), as built by round56_en_twfox.lev4_mods.
usage:
  round56_en_w1bext.py infl EPIFILE...          order of mu_N(G) for every module with h1 > 0 (= |M|: inflated class, Lemma 2)
  round56_en_w1bext.py xcentral EPIFILE ID MI..  order of x and centrality of x^6, x^30, x^13 in mu_N(G) for modules MI of epi ID
  round56_en_w1bext.py iter EPIFILE ID MI1 MI2   char-l iterated extensions: H1 of mu(MI), tensor products mu(MI1) x mu(MI2),
                                                 mu x m_j, and centrality of x^30 in their extensions
  round56_en_w1bext.py mono EPIFILE ID MI QLIST MAXORB   monomial modules of E = mu(MI)(G) over F_q (q = 1 mod 5): basis e_u,
                                                 u in an orbit of nonzero rows of F_5^d, e_u.g = zeta^(-u.N_g) e_(u X_g); prints h1"""
import sys, re
import numpy as np
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round56_en_twfox import parse, lev4_mods, Rep
Ws = ['xxxxxxxxyXXXXXXXyyyxyyyxYXYYY', 'XXXXXXXXYxxxxxxxYYYXYYYXyxyyy']

def mpow(A, k, l):
    R = np.eye(A.shape[0], dtype=np.int64)
    for _ in range(k): R = (R @ A) % l
    return R
def order(A, l, cap=10**6):
    I = np.eye(A.shape[0], dtype=np.int64); R = A % l; k = 1
    while not np.array_equal(R, I):
        R = (R @ A) % l; k += 1
        if k > cap: return None
    return k
def group_order(l, MX, MY, cap):
    I = np.eye(MX.shape[0], dtype=np.int64); seen = {I.astype(np.uint8).tobytes()}; fr = [I]
    while fr:
        nf = []
        for g in fr:
            for a in (MX % l, MY % l):
                h = (g @ a) % l; k = h.astype(np.uint8).tobytes()
                if k not in seen:
                    seen.add(k); nf.append(h)
                    if len(seen) > cap: return None
        fr = nf
    return len(seen)
def ext(X, Y, l):
    r = Rep(X, Y, l).h1(Ws)
    if r is None: return None
    h, N, Nc = r; d = X.shape[0]; D = d + h
    MX = np.zeros((D, D), dtype=np.int64); MY = np.zeros((D, D), dtype=np.int64)
    MX[:d, :d] = X; MY[:d, :d] = Y; MX[:d, d:] = Nc[:d, :]; MY[:d, d:] = Nc[d:, :]
    MX[d:, d:] = np.eye(h, dtype=np.int64); MY[d:, d:] = np.eye(h, dtype=np.int64)
    return h, MX % l, MY % l
def central(P, X, Y, l):
    return np.array_equal((P @ X) % l, (X @ P) % l) and np.array_equal((P @ Y) % l, (Y @ P) % l)
def nM(ep): return int(re.search(r'order (\d+)', ep['line']).group(1))
def getep(fn, i): return [e for e in parse(fn) if e['id'] == int(i)][0]

def infl(fns):
    for fn in fns:
        for ep in parse(fn):
            for mi, (l, d, X, Y) in enumerate(ep['mods']):
                r = Rep(X, Y, l).h1(Ws)
                if r is None or r[0] == 0: continue
                if d == 1 and int(X[0, 0]) % l == 1 and int(Y[0, 0]) % l == 1:
                    print(fn.split('/')[-1], ep['id'], ep['name'], 'm%d' % mi, 'l', l, 'd', d, 'h', r[0], 'trivial'); continue
                L = lev4_mods(Ws, ep, mi); o = group_order(L[0], L[1], L[2], nM(ep) + 1)
                print(fn.split('/')[-1], ep['id'], ep['name'], 'm%d' % mi, 'l', l, 'd', d, 'h', r[0], '|M|', nM(ep),
                      'mu-image order', o if o else '> |M| (G-specific)', flush=True)
def xcentral(fn, i, mis):
    ep = getep(fn, i)
    for mi in mis:
        l, MX, MY = lev4_mods(Ws, ep, int(mi)); I = np.eye(MX.shape[0], dtype=np.int64)
        for k in (6, 30, 13):
            P = mpow(MX, k, l)
            print(ep['name'], 'epi', i, 'm%s' % mi, 'l', l, 'dim', MX.shape[0], 'order of x', order(MX, l), 'x^%d' % k,
                  'identity' if np.array_equal(P, I) else 'nontrivial', 'central' if central(P, MX, MY, l) else 'NOT central')
def info(tag, X, Y, l):
    P = mpow(X, 30, l); I = np.eye(X.shape[0], dtype=np.int64)
    print(tag, 'dim', X.shape[0], 'x^30', 'identity' if np.array_equal(P, I) else 'nontrivial',
          'central' if central(P, X, Y, l) else 'NOT central', flush=True)
def iterate(fn, i, m1, m2):
    ep = getep(fn, i); _, A1, B1 = lev4_mods(Ws, ep, int(m1)); l, A2, B2 = lev4_mods(Ws, ep, int(m2))
    for nm, X, Y in (('mu(m%s)' % m1, A1, B1), ('mu(m%s)' % m2, A2, B2)):
        r = ext(X, Y, l); print(nm, 'h1', r[0] if r else None)
        if r and r[0]: info('ext(%s)' % nm, r[1], r[2], l)
    cands = [('mu%s*mu%s' % (m1, m2), np.kron(A1, A2) % l, np.kron(B1, B2) % l), ('mu%s*mu%s' % (m1, m1), np.kron(A1, A1) % l, np.kron(B1, B1) % l)]
    for j, (ll, d, X, Y) in enumerate(ep['mods']):
        if ll == l and X.shape[0] * A1.shape[0] <= 72:
            cands += [('mu%s*m%d' % (m1, j), np.kron(A1, X) % l, np.kron(B1, Y) % l), ('mu%s*m%d' % (m2, j), np.kron(A2, X) % l, np.kron(B2, Y) % l)]
    for nm, X, Y in cands:
        r = ext(X, Y, l)
        if r is None: print(nm, 'not a representation'); continue
        print(nm, 'dim', X.shape[0], 'h1', r[0], flush=True)
        if r[0]: info('ext(%s)' % nm, r[1], r[2], l)
def mono(fn, i, mi, qs, maxorb):
    ep = getep(fn, i); l, MX, MY = lev4_mods(Ws, ep, int(mi)); assert l == 5
    d = MX.shape[0] - 1; gens = [(MX[:d, :d] % 5, MX[:d, d] % 5), (MY[:d, :d] % 5, MY[:d, d] % 5)]
    seen = set(); orbs = []
    for k in range(1, 5 ** d):
        u = tuple((k // 5 ** j) % 5 for j in range(d))
        if u in seen: continue
        orb = [u]; seen.add(u); j = 0
        while j < len(orb):
            v = np.array(orb[j])
            for X, _ in gens:
                w = tuple(int(c) for c in (v @ X) % 5)
                if w not in seen: seen.add(w); orb.append(w)
            j += 1
        orbs.append(orb)
    print('m%s: orbits of nonzero rows' % mi, sorted(len(o) for o in orbs), flush=True)
    for q in qs:
        z = [a for a in range(2, q) if pow(a, 5, q) == 1][0]
        for oi, orb in enumerate(orbs):
            if len(orb) > maxorb: continue
            idx = {u: j for j, u in enumerate(orb)}; n = len(orb); mats = []
            for X, N in gens:
                R = np.zeros((n, n), dtype=np.int64)
                for u in orb:
                    v = np.array(u); R[idx[u], idx[tuple(int(c) for c in (v @ X) % 5)]] = pow(z, int(-(v @ N)) % 5, q)
                mats.append(R)
            r = Rep(mats[0], mats[1], q).h1(Ws)
            print('q', q, 'orbit', oi, 'size', n, 'h1', None if r is None else r[0], flush=True)

if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]
    if c == 'infl': infl(a)
    elif c == 'xcentral': xcentral(a[0], a[1], a[2:])
    elif c == 'iter': iterate(a[0], a[1], a[2], a[3])
    elif c == 'mono': mono(a[0], a[1], a[2], [int(v) for v in a[3].split(',')], int(a[4]))
