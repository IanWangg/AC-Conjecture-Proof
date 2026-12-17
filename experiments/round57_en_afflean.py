#!/usr/bin/env python3
"""Round 57 en (research/round-57-en.md §3): Lean certificates from twisted Fox data through the AFFINE permutation action.

For a module rho of a finite quotient M of G = <x, y | W> over F_l (matrices X, Y acting on column vectors, rho(gh) = rho(g) rho(h))
and a cocycle beta = (b1, b2) with [rho(dW/dx) | rho(dW/dy)] beta = 0 (Round 56 §1.1), the maps
    x . v = rho(x) v + b1,   y . v = rho(y) v + b2
generate an action of the free group on F_l^d (the affine group of Round 56's Lemma 2: mu(w) = [[rho(w), f(w)], [0, 1]],
f(w) = rho(grad w) beta) in which W acts trivially (f(W) = 0, rho(W) = 1).  So it is a permutation representation of G_W of
degree l^d, and the Round 54-56 criterion `not_conj_of_perm` applies: nfix(t^k) != nfix(s^k) separates t from s^{+-1}.
This script reads one MOD line (or one module of an EPI file), a cocycle, W, s, t, checks everything in Python (relator
trivial, fixed-point counts), optionally restricts to one orbit, and prints the Lean definitions and theorem.
Points are the vectors of F_l^d in itertools.product order (index = sum v_i l^(d-1-i)).
usage: round57_en_afflean.py NAME l d "X entries" "Y entries" "beta entries" W s t [k] [ORBIT_OF_POINT]
"""
import sys, itertools
import numpy as np

def main():
    name, l, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    X = np.array([int(v) for v in sys.argv[4].split()], dtype=np.int64).reshape(d, d) % l
    Y = np.array([int(v) for v in sys.argv[5].split()], dtype=np.int64).reshape(d, d) % l
    be = np.array([int(v) for v in sys.argv[6].split()], dtype=np.int64) % l
    W, s, t = sys.argv[7], sys.argv[8], sys.argv[9]
    kk = int(sys.argv[10]) if len(sys.argv) > 10 else 0
    orbpt = int(sys.argv[11]) if len(sys.argv) > 11 else -1
    b1, b2 = be[:d], be[d:]
    pts = list(itertools.product(range(l), repeat=d)); idx = {p: i for i, p in enumerate(pts)}; N = len(pts)
    P = np.array(pts, dtype=np.int64).T
    def act(A, b):
        img = (A @ P + b[:, None]) % l
        return [idx[tuple(img[:, j])] for j in range(N)]
    ax, ay = act(X, b1), act(Y, b2)
    def pinv(p):
        r = [0] * len(p)
        for i, v in enumerate(p): r[v] = i
        return r
    assert sorted(ax) == list(range(N)) and sorted(ay) == list(range(N)), 'not a permutation (matrix singular?)'
    perm = {'x': ax, 'y': ay, 'X': pinv(ax), 'Y': pinv(ay)}
    # optional restriction to the orbit of one point
    pts_keep = list(range(N))
    if orbpt >= 0:
        seen = {orbpt}; st = [orbpt]
        while st:
            u = st.pop()
            for c in 'xy':
                v = perm[c][u]
                if v not in seen: seen.add(v); st.append(v)
        pts_keep = sorted(seen)
    ren = {p: i for i, p in enumerate(pts_keep)}; n = len(pts_keep)
    rp = {c: [ren[perm[c][p]] for p in pts_keep] for c in 'xyXY'}
    def ev(w):   # left action, word read left to right as a product g1 g2 ... gn acting by g1(g2(...gn(v)))
        p = list(range(n))
        for c in reversed(w): p = [rp[c][q] for q in p]
        return p
    assert ev(W) == list(range(n)), 'relator not trivial'
    def nfix(p, k):
        q = list(range(n))
        for _ in range(k): q = [p[i] for i in q]
        return sum(1 for i in range(n) if q[i] == i)
    pt, ps = ev(t), ev(s)
    ks = [k for k in range(1, 25) if nfix(pt, k) != nfix(ps, k)]
    if not ks: sys.exit('no fixed-point separation')
    k = kk if kk else ks[0]
    assert nfix(pt, k) != nfix(ps, k)
    print(f'-- degree {n}, k = {k}: nfix(t^k) = {nfix(pt, k)}, nfix(s^k) = {nfix(ps, k)}', file=sys.stderr)
    a, ai, b, bi = rp['x'], rp['X'], rp['y'], rp['Y']
    vec = lambda v: '![' + ', '.join(map(str, v)) + ']'
    print(f'/-- affine action of `G_W` on {"an orbit in " if orbpt >= 0 else ""}`F_{l}^{d}` ({n} points): `x . v = ρ(x) v + b₁`, `y . v = ρ(y) v + b₂` -/')
    print(f'def a_{name} : Equiv.Perm (Fin {n}) := ⟨{vec(a)}, {vec(ai)}, by decide, by decide⟩')
    print(f'def b_{name} : Equiv.Perm (Fin {n}) := ⟨{vec(b)}, {vec(bi)}, by decide, by decide⟩')
    print()
    print('set_option maxRecDepth 100000 in')
    print(f'theorem not_conj_{name} : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧')
    print(f'    toFG (parse "{t}".toList) * (c * toFG (parse "{s}".toList) ^ e * c⁻¹)⁻¹ ∈')
    print(f'      Subgroup.normalClosure ({{toFG (parse "{W}".toList)}} : Set (FreeGroup (Fin 2))) :=')
    print(f'  not_conj_of_perm a_{name} b_{name} _ _ _ {k} (by decide) (by decide)')

if __name__ == '__main__':
    main()
