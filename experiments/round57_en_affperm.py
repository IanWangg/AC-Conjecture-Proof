#!/usr/bin/env python3
# Round 57 en (research/round-57-en.md §3): copy of the scratch script py/affperm.py used for results/round57_en_summary.txt §C.
# For each certificate module (l, d) with l^d small: the affine permutation action of G on F_l^d,
#   g . v = rho(g) v + f(g)   (left action on column vectors; f the beta-cocycle, f(uv) = f(u) + rho(u) f(v))
# and fixed-point counts of t^k, s^k (k = 1..12); report whether some k separates.
import sys, numpy as np, itertools
lines = [l.rstrip('\n') for l in open(sys.argv[1])]
MAXPTS = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
certs = []; cur = None
for l in lines:
    if l.startswith('TWFOXCERT'): cur = [l]; certs.append(cur)
    elif cur is not None and l and not l.startswith('#'): cur.append(l)
for C in certs:
    h = C[0].split(); Ws = h[1].split(','); s = h[2]; tag = h[3]
    mods = {}; blocks = []; base = None
    for ln in C[1:]:
        f = ln.split()
        if f[0] == 'MOD':
            nm, l, d = f[1], int(f[2]), int(f[3]); ix, iy = f.index('X'), f.index('Y')
            X = np.array([int(v) for v in f[ix+1:iy]], dtype=np.int64).reshape(d, d) % l
            Y = np.array([int(v) for v in f[iy+1:iy+1+d*d]], dtype=np.int64).reshape(d, d) % l
            mods[nm] = (l, d, X, Y)
        elif f[0] == 'BLOCK':
            bar = f.index('|'); blocks.append((f[1], int(f[2]), f[3], f[4], tuple(int(v) for v in f[5:bar]), tuple(int(v) for v in f[bar+1:])))
        elif f[0] == 'BASEPERM': base = (tuple(int(v) for v in f[1].split(',')), tuple(int(v) for v in f[2].split(',')))
    done = set()
    for (t, sg, w, nm, al, be) in blocks:
        if (t, nm, be) in done: continue
        done.add((t, nm, be))
        l, d, X, Y = mods[nm]
        if l ** d > MAXPTS: print(f"{tag} t={t} mod={nm} l={l} d={d}: {l**d} points, skipped"); continue
        be = np.array(be); b1, b2 = be[:d], be[d:]
        # rows-convention check: twcheck uses row vectors with rho(gh) = rho(g) rho(h) and fox suffix recursion V_{cw} = E_c + rho(c) V_w,
        # i.e. f(cw) = f(c) + rho(c) f(w) with f(c) = column part: f(x) = b1, f(y) = b2, f(X) = -rho(X) b1, f(Y) = -rho(Y) b2.
        # Then g -> (v -> rho(g) v + f(g)) is a homomorphism for composition (g h)(v) = g(h(v)).
        Xi = None
        def inv(A):
            P = A.copy(); k = 1; I = np.eye(d, dtype=np.int64)
            while not np.array_equal(P, I): P = (P @ A) % l; k += 1
            Q = I.copy()
            for _ in range(k - 1): Q = (Q @ A) % l
            return Q
        mat = {'x': X, 'y': Y, 'X': inv(X), 'Y': inv(Y)}
        tr = {'x': b1 % l, 'y': b2 % l, 'X': (-mat['X'] @ b1) % l, 'Y': (-mat['Y'] @ b2) % l}
        pts = list(itertools.product(range(l), repeat=d)); idx = {p: i for i, p in enumerate(pts)}
        P = np.array(pts, dtype=np.int64).T  # d x N
        perm = {}
        for c in 'xyXY':
            img = (mat[c] @ P + tr[c][:, None]) % l
            perm[c] = np.array([idx[tuple(img[:, j])] for j in range(P.shape[1])])
        N = len(pts)
        def ev(word):   # composition g(h(v)) for word g h: apply letters from the right
            p = np.arange(N)
            for c in reversed(word): p = perm[c][p]
            return p
        for W in Ws:
            assert np.array_equal(ev(W), np.arange(N)), 'relator not trivial on the affine action'
        pt, ps = ev(t), ev(s)
        def nfixk(p, k):
            q = np.arange(N)
            for _ in range(k): q = p[q]
            return int(np.sum(q == np.arange(N)))
        sepk = [k for k in range(1, 25) if nfixk(pt, k) != nfixk(ps, k)]
        print(f"{tag} t={t} mod={nm} l={l} d={d} pts={N}: nfix t^k / s^k k=1..6: {[nfixk(pt,k) for k in range(1,7)]} / {[nfixk(ps,k) for k in range(1,7)]}  separating k: {sepk[:5]}")
