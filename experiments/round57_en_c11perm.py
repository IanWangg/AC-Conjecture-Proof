#!/usr/bin/env python3
# Round 57 en (research/round-57-en.md §3): copy of the scratch script py/c11perm.py used for results/round57_en_summary.txt §C.
# c11: base S8 (epi1_S8 of Round 56), permutation module P = F_3^8 (optionally sign-twisted).
# Left-action conventions: permutations as functions, word w = c1...cn acts as c1 o ... o cn.  The BASEPERM lists of the
# certificate are GAP right actions (i -> L[i]); as a LEFT action of the word we use p_x = inverse... we simply take the
# homomorphism x -> L_x^{-1} composed in left order, which equals the GAP right action of the same word read normally.
import sys, itertools
import numpy as np
W = 'xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY'; s = 'xyXYYYXYYYXyxyyy'; t = 'XYXYYXYXYxyyxyxyyxY'
Lx = [2,4,1,7,5,0,3,6]; Ly = [1,2,3,4,0,6,5,7]
n = 8; l = 3
def inv(p): r = [0]*n; [r.__setitem__(v, i) for i, v in enumerate(p)]; return r
def comp(p, q): return [p[q[i]] for i in range(n)]   # (p o q)(i) = p(q(i))
gx, gy = inv(Lx), inv(Ly)    # left action images: g_x(i) = Lx^{-1}(i)  (so that words compose like GAP right actions reversed)
G = {'x': gx, 'y': gy, 'X': inv(gx), 'Y': inv(gy)}
def ev(w):
    p = list(range(n))
    for c in w: p = comp(p, G[c])
    return p
def cyc(p):
    seen = set(); cs = []
    for i in range(n):
        if i in seen: continue
        c = [i]; seen.add(i); j = p[i]
        while j != i: c.append(j); seen.add(j); j = p[j]
        cs.append(c)
    return cs
pW, ps, pt = ev(W), ev(s), ev(t)
print('pi(W) trivial:', pW == list(range(n)))
print('pi(s) cycles', cyc(ps)); print('pi(t) cycles', cyc(pt))
# transporter: m with m o ps o m^-1 = pt
T = [list(m) for m in itertools.permutations(range(n)) if comp(comp(list(m), ps), inv(list(m))) == pt]
print('transporter size', len(T))
for sign in (0, 1):
    def sgn(p):
        s_ = 1
        for c in cyc(p): s_ *= (-1) ** (len(c) - 1)
        return s_
    def rho(p):   # matrix of v -> (v o p^{-1}) * sign(p)^sign : (rho v)_i = v_{p^{-1} i}
        M = np.zeros((n, n), dtype=np.int64); pi_ = inv(p)
        for i in range(n): M[i, pi_[i]] = 1
        return (M * (sgn(p) if sign else 1)) % l
    R = {c: rho(G[c]) for c in 'xyXY'}
    # Fox derivative images: f(w) = A_x(w) b1 + A_y(w) b2 with f(cw) = f(c) + rho(c) f(w), f(x) = b1, f(X) = -rho(X) b1
    def foxmat(w):
        Ax = np.zeros((n, n), dtype=np.int64); Ay = np.zeros((n, n), dtype=np.int64); P = np.eye(n, dtype=np.int64)
        for c in w:   # f(prefix c) = f(prefix) + rho(prefix) f(c)
            if c == 'x': Ax = (Ax + P) % l
            elif c == 'y': Ay = (Ay + P) % l
            elif c == 'X': Ax = (Ax - P @ R['X']) % l
            elif c == 'Y': Ay = (Ay - P @ R['Y']) % l
            P = (P @ R[c]) % l
        return Ax, Ay, P
    Ax, Ay, PW = foxmat(W)
    assert np.array_equal(PW, np.eye(n, dtype=np.int64))
    J = np.concatenate([Ax, Ay], axis=1) % l   # f(W) = J beta
    # nullspace of J over F_3
    def nullspace(A):
        A = A.copy() % l; r, c = A.shape; piv = []; row = 0
        for col in range(c):
            pr = next((i for i in range(row, r) if A[i, col] % l), None)
            if pr is None: continue
            A[[row, pr]] = A[[pr, row]]; A[row] = (A[row] * pow(int(A[row, col]), l - 2, l)) % l
            for i in range(r):
                if i != row and A[i, col]: A[i] = (A[i] - A[i, col] * A[row]) % l
            piv.append(col); row += 1
        free = [j for j in range(c) if j not in piv]; basis = []
        for fj in free:
            v = np.zeros(c, dtype=np.int64); v[fj] = 1
            for k, pc in enumerate(piv): v[pc] = (-A[k, fj]) % l
            basis.append(v)
        return basis
    B = nullspace(J)
    print(f'sign-twist {sign}: dim Z = {len(B)}')
    Axs, Ays, Ps = foxmat(s); Axt, Ayt, Pt = foxmat(t)
    # functionals fixed by rho(t): alpha with alpha rho(t) = alpha
    Fix = nullspace(((Pt.T - np.eye(n, dtype=np.int64)) % l))
    found = 0
    for coefs in itertools.product(range(l), repeat=len(B)):
        be = sum(c * b for c, b in zip(coefs, B)) % l if B else np.zeros(2 * n, dtype=np.int64)
        fs = (Axs @ be[:n] + Ays @ be[n:]) % l; ft = (Axt @ be[:n] + Ayt @ be[n:]) % l
        for acoefs in itertools.product(range(l), repeat=len(Fix)):
            if not any(acoefs): continue
            al = sum(c * f for c, f in zip(acoefs, Fix)) % l
            ok = all(int(al @ ft % l) != int(al @ (rho(m) @ fs) % l) for m in T)
            if ok:
                found += 1
                if found <= 3: print('  SEPARATES e=+1: beta', be.tolist(), 'alpha', al.tolist(), 'f(t)', ft.tolist(), 'f(s)', fs.tolist())
    print('  separating (beta, alpha) pairs:', found)
