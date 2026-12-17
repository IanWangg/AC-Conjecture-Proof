#!/usr/bin/env python3
# Round 57 en (research/round-57-en.md §3): copy of the scratch script py/prodorb.py used for results/round57_en_summary.txt §C.
# Q acts on F_l^d x {base points}: (v, i) -> (g.v, i^pi(g)); per-orbit fixed-point counts of t^k vs s^k
# args: certfile epitag module t
import sys, itertools, numpy as np
fn, tag, mod, t = sys.argv[1:5]
cur = None; base = None; mods = {}; be = None; W = s = None
for l in open(fn):
    f = l.split()
    if not f: continue
    if f[0] == 'TWFOXCERT': cur = f[3]; W0, s0 = f[1], f[2]; continue
    if cur != tag: continue
    if f[0] == 'BASEPERM': base = ([int(v) for v in f[1].split(',')], [int(v) for v in f[2].split(',')]); W, s = W0, s0
    if f[0] == 'MOD':
        ix, iy = f.index('X'), f.index('Y'); mods[f[1]] = (int(f[2]), int(f[3]), f[ix+1:iy], f[iy+1:])
    if f[0] == 'BLOCK' and f[1] == t and f[4] == mod and be is None: be = [int(v) for v in f[f.index('|')+1:]]
l, d, X, Y = mods[mod]
X = np.array([int(v) for v in X], dtype=np.int64).reshape(d, d) % l; Y = np.array([int(v) for v in Y], dtype=np.int64).reshape(d, d) % l
be = np.array(be, dtype=np.int64) % l
N = l ** d; P = np.array(list(itertools.product(range(l), repeat=d)), dtype=np.int64).T
wts = np.array([l ** (d - 1 - j) for j in range(d)], dtype=np.int64)
ax = ((X @ P + be[:d][:, None]) % l).T @ wts; ay = ((Y @ P + be[d:][:, None]) % l).T @ wts
# base permutations: BASEPERM lists are right-action images i -> list[i] (GAP); as a left action for word composition we
# need a homomorphism consistent with the affine (left) action: use the inverse-transpose trick: left action of g on i is
# i -> list_g^{-1}... simplest: act on pairs with the base action written as a LEFT action: L_x(i) = invlist_x[i].
bx, by = np.array(base[0]), np.array(base[1])
def pinv(p): r = np.empty_like(p); r[p] = np.arange(len(p)); return r
Lbx, Lby = pinv(bx), pinv(by)
nb = len(bx); M = N * nb
px = (ax[:, None] * nb + Lbx[None, :]).reshape(-1); py_ = (ay[:, None] * nb + Lby[None, :]).reshape(-1)
perm = {'x': px, 'y': py_, 'X': pinv(px), 'Y': pinv(py_)}
def ev(w):
    p = np.arange(M)
    for c in reversed(w): p = perm[c][p]
    return p
assert np.array_equal(ev(W), np.arange(M)), 'relator'
pt, ps = ev(t), ev(s)
orb = -np.ones(M, dtype=np.int64); no = 0
for i in range(M):
    if orb[i] >= 0: continue
    st = [i]; orb[i] = no
    while st:
        v = st.pop()
        for g in (px, py_):
            w = g[v]
            if orb[w] < 0: orb[w] = no; st.append(w)
    no += 1
sizes = np.bincount(orb); print(tag, mod, 'points', M, 'orbits', no, 'sizes', sorted(sizes.tolist()))
for o in range(no):
    idx = np.where(orb == o)[0]; res = []
    qt = np.arange(M); qs = np.arange(M)
    for k in range(1, 31):
        qt = pt[qt]; qs = ps[qs]; res.append((int(np.sum(qt[idx] == idx)), int(np.sum(qs[idx] == idx))))
    sep = [k + 1 for k, (a, b) in enumerate(res) if a != b]
    print(' orbit', o, 'size', sizes[o], 'nfix t/s k=1..6', res[:6], 'sep k', sep[:5])
