#!/usr/bin/env python3
"""Round 37, track uniform: four k-uniform permutation models for the resistant relator family
   W2_k = x^k y x^-1 y^-3 x y x^-k y^2   (F3 k = 3, V20b k = 5, V22 k = 6; Round 36 fthree section 2.5).

Partners: T+- = x^{k+1} y^{+-1} x^-k y^{+-1},  P(m,e) = x^k y^e x^-1 y^m x^-k y^e,
          Q = x^k y x^-1 y^-1 x^-1 y^3 x y^-1 x^-k y^-1,  Q' = x^k y^-1 x^-1 y x^-1 y^-3 x y x^-k y.
Models (right action i -> i^g, words read left to right; x is always the shift i -> i+1 on Z/n, fixing the extra points):
  U1 : n = 2k,  extra point o;     y = (0, k, o)                          degree 2k+1   (Lemma U1, Lean)
  A  : n = k-1, extra points a,b;  y = (0, 2, 1, a, b)                    degree k+1
  B  : n = 4k;                     y = (0,k)(2k,3k)(k+1,2k+1,3k+1)        degree 4k
  B' : n = 4k;                     y = (0,k)(2k,3k)(k+1,3k+1,2k+1)        degree 4k
Usage: python3 round37_uniform_models.py KMAX [MMAX]
Checks, for every k <= KMAX where the model is defined, that y is a permutation and W2_k acts trivially, computes the
cycle types of all partners (P(m,e) for |m| <= MMAX), and reports which of the 33 observed pair shapes (Round 36
fthree fam2) each model separates (different cycle types => u not conjugate to v^{+-1} in G_k).
"""
import sys
def X(n): return ('x' * n) if n >= 0 else ('X' * (-n))
def Yp(n): return ('y' * n) if n >= 0 else ('Y' * (-n))
def W2(k): return X(k) + 'y' + 'X' + 'YYY' + 'x' + 'y' + X(-k) + 'yy'
def T(k, e): return X(k + 1) + Yp(e) + X(-k) + Yp(e)
def P(k, m, e): return X(k) + Yp(e) + 'X' + Yp(m) + X(-k) + Yp(e)
def Q(k): return X(k) + 'y' + 'X' + 'Y' + 'X' + 'yyy' + 'x' + 'Y' + X(-k) + 'Y'
def Qp(k): return X(k) + 'Y' + 'X' + 'y' + 'X' + 'YYY' + 'x' + 'y' + X(-k) + 'y'
assert W2(3) == 'xxxyXYYYxyXXXyy' and Q(3) == 'xxxyXYXyyyxYXXXY' and Qp(3) == 'xxxYXyXYYYxyXXXy'
OBS = [(2, 1), (-5, 1), (-8, 1), (5, 1), (-2, -1), (5, -1), (8, -1), (-5, -1), (-3, 1), (3, -1)]
def pname(m, e): return 'P%d%s' % (m, 'p' if e > 0 else 'm')
PAIRS = [('Tm', 'Tp'), ('Tp', 'P2p'), ('Tm', 'P2p'), ('Tp', 'P-5p'), ('Tm', 'P-5p'), ('Tp', 'Q'), ('P-2m', 'P2p'),
         ('P2p', 'P-5p'), ('P2p', 'Q'), ('P-2m', 'Q'), ('P5m', 'P-5p'), ('P-5p', 'Q'), ('P5m', 'Q'), ('Qp', 'Q'),
         ('Tp', 'P-8p'), ('Tm', 'P-8p'), ('Tp', 'P5p'), ('Tm', 'P5p'), ('P2p', 'P-8p'), ('P-2m', 'P-8p'), ('P2p', 'P5p'),
         ('P-2m', 'P5p'), ('P-5p', 'P-8p'), ('P5m', 'P-8p'), ('P-5p', 'P5p'), ('P5m', 'P5p'), ('Q', 'P-8p'),
         ('Qp', 'P-8p'), ('Q', 'P5p'), ('Qp', 'P5p'), ('P8m', 'P-8p'), ('P-8p', 'P5p'), ('P-5m', 'P5p')]
def perm_from_cycles(N, cycles):
    p = list(range(N)); seen = set()
    for c in cycles:
        for i in range(len(c)):
            assert c[i] not in seen; seen.add(c[i]); p[c[i]] = c[(i + 1) % len(c)]
    return p
def inv(p):
    q = [0] * len(p)
    for i, a in enumerate(p): q[a] = i
    return q
def ppow(h, r):
    res = list(range(len(h))); base = h[:]
    while r:
        if r & 1: res = [base[a] for a in res]
        base = [base[a] for a in base]; r >>= 1
    return res
def ev(w, x, y):
    g = {'x': x, 'X': inv(x), 'y': y, 'Y': inv(y)}
    res = list(range(len(x))); i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]: j += 1
        hp = ppow(g[w[i]], j - i); res = [hp[a] for a in res]; i = j
    return res
def ctype(p):
    N = len(p); seen = [False] * N; c = []
    for i in range(N):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            c.append(l)
    return tuple(sorted(c))
MODELS = {'U1': 2, 'A': 5, 'B': 2, "B'": 2}     # model -> least k for which it is used
def model(name, k):
    if name == 'U1':
        n = 2 * k; o = n; x = [(i + 1) % n for i in range(n)] + [o]
        y = perm_from_cycles(n + 1, [[0, k, o]])
    elif name == 'A':
        n = k - 1; a, b = n, n + 1; x = [(i + 1) % n for i in range(n)] + [a, b]
        y = perm_from_cycles(n + 2, [[0, 2, 1, a, b]])
    elif name in ('B', "B'"):
        n = 4 * k; x = [(i + 1) % n for i in range(n)]
        c3 = [k + 1, 2 * k + 1, 3 * k + 1] if name == 'B' else [k + 1, 3 * k + 1, 2 * k + 1]
        y = perm_from_cycles(n, [[0, k], [2 * k, 3 * k], c3])
    return x, y
def words(k, mmax):
    d = {'Tp': T(k, 1), 'Tm': T(k, -1), 'Q': Q(k), 'Qp': Qp(k)}
    for m in range(-mmax, mmax + 1):
        for e in (1, -1): d[pname(m, e)] = P(k, m, e)
    for m, e in OBS: d[pname(m, e)] = P(k, m, e)
    return d
def main():
    KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    sepk = {}       # (model, pair) -> set of k where separated
    killed_fail = []
    for mn, kmin in MODELS.items():
        for k in range(kmin, KMAX + 1):
            x, y = model(mn, k)
            if ev(W2(k), x, y) != list(range(len(x))): killed_fail.append((mn, k)); continue
            cts = {nm: ctype(ev(w, x, y)) for nm, w in words(k, MMAX).items()}
            for (u, v) in PAIRS:
                if cts[u] != cts[v]: sepk.setdefault((mn, (u, v)), set()).add(k)
            if k == KMAX:
                print('# %s at k=%d: cycle types (cycles > 1):' % (mn, k),
                      {nm: tuple(c for c in cts[nm] if c > 1) for nm in ['Tp', 'Tm', 'Q', 'Qp'] + [pname(m, e) for m, e in OBS]})
    print('W2_k not killed:', killed_fail)
    cover = {}
    for (u, v) in PAIRS:
        ms = [mn for mn, kmin in MODELS.items() if sepk.get((mn, (u, v)), set()) >= set(range(kmin, KMAX + 1))]
        # also record models that separate for all k >= 5
        ms5 = [mn for mn in MODELS if sepk.get((mn, (u, v)), set()) >= set(range(5, KMAX + 1))]
        cover[(u, v)] = ms5
        print('PAIR %-12s models(all k>=kmin): %-14s models(all 5<=k<=%d): %s' % (u + '/' + v, ','.join(ms), KMAX, ','.join(ms5)))
    print('pairs with no model for all 5 <= k <= KMAX:', [p for p, ms in cover.items() if not ms])
    if MMAX:
        # residue classes: classify P(m,e) by the cycle-type class in each model at k = KMAX
        print('# classes of P(m,e) at k=%d (m in [-%d,%d]):' % (KMAX, MMAX, MMAX))
        for mn in MODELS:
            x, y = model(mn, KMAX); W = words(KMAX, MMAX)
            cl = {}
            for nm, w in W.items():
                cl.setdefault(ctype(ev(w, x, y)), []).append(nm)
            print(mn, [sorted(v) for v in cl.values()])
main()
