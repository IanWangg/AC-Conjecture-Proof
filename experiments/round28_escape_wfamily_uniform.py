#!/usr/bin/env python3
"""Round 28, track escape: uniform proof data for the W-family escape, all m.

W_m = (x^3 YXyXY, x y^m x Y^{m+1}).  theta: x -> xYXX, y -> YXYXYXX maps the T(2,3) relator to x^3 y^2.
Round 27 partner v_n = xyxyxy A (XYXY A)^{m-1} Xyxyxy B (xyxy B)^{m-2}  (A = XYYXYXYY, B = xyyxyxyy, n = 2m+1).

Claims checked here (see research/round-28-escape.md, Theorem W):
 (F) free-group identities (fixed words, no m):  P2 = al^-1 P1^-1 al,  q1 = al C1,  C2 al^-1 = P1^2 q1 P1^-2,
     (q1, P1) is a basis.  Hence for every m: v_n ~ q1 P1^(m+1) q1 P1^(-m)  (cyclic conjugacy in F2).
 (G) in G = <x,y | x^3 y^2> (= B_3): sigma := psi o theta^-1 with psi: x -> q1, y -> P1^-1 satisfies
     sigma(x) = c x c^-1 z^dx,  sigma(y) = c y c^-1 z^dy  (z = x^3 central)   for an explicit c,
     and dx*e_x + dy*e_y vanishes on ab(theta(s_m)) = mu(theta)(2,-1) (independent of m).
     Hence w_m := sigma(theta(s_m)) = q1 P1^-m q1 P1^(m+1) = c theta(s_m) c^-1 in G for EVERY m.
     Two independent equality tests in G: (i) Gbar = Z/3*Z/2 normal form + chi (Round 27 Lemma 1.1);
     (ii) the reduced Burau representation of B_3 (faithful), x -> s1 s2, y -> (s1 s2 s1)^-1.
 (T) w_m^-1 ~ P1^m q P1^-(m+1) q (q = q1^-1) is a T(2,2m+1) word in the twist basis (P1, q) (Round 27 Lemma 2.1(b));
     its hidden reflection is M [[1,1],[0,-1]] M^-1 = [[-6,5],[-7,6]] (M = [ab P1 | ab q]), constant in m, and
     mu(theta)^-1 [[-6,5],[-7,6]] mu(theta) = [[-1,-13],[0,1]].
Numeric spot checks for m = -20..40 of every derived statement.
usage: python3 -B experiments/round28_escape_wfamily_uniform.py
"""
import sys
def inv(w): return ''.join({'x':'X','X':'x','y':'Y','Y':'y'}[c] for c in reversed(w))
def red(w):
    s = []
    for c in w:
        if s and s[-1] != c and s[-1].lower() == c.lower(): s.pop()
        else: s.append(c)
    return ''.join(s)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] != w[-1] and w[0].lower() == w[-1].lower(): w = w[1:-1]
    return w
def pw(w, k): return red((w if k >= 0 else inv(w)) * abs(k))
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def sub(w, X_, Y_):
    m = {'x': X_, 'X': inv(X_), 'y': Y_, 'Y': inv(Y_)}
    return red(''.join(m[c] for c in w))
def cyc_eq(a, b):
    a = cred(a); b = cred(b); return len(a) == len(b) and a in b + b
# ---- G = <x,y|x^3y^2>: (i) Gbar normal form + chi
P, Q = 3, 2
def nf(w):
    s = []
    for c in w:
        g = 0 if c in 'xX' else 1; e = 1 if c in 'xy' else -1; mod = P if g == 0 else Q
        if s and s[-1][0] == g:
            ne = (s[-1][1] + e) % mod
            if ne == 0: s.pop()
            else: s[-1] = (g, ne)
        else: s.append((g, e % mod))
    return s
def chi(w): ex, ey = ab(w); return Q * ex - P * ey
def eqG_nf(a, b): return nf(red(a + inv(b))) == [] and chi(a) == chi(b)
# ---- (ii) reduced Burau matrices over Z[t,t^-1]; Laurent polys as dict exp->coeff
def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + v
        if r[k] == 0: del r[k]
    return r
def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            r[k1 + k2] = r.get(k1 + k2, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}
def mmul(A, B): return [[padd(pmul(A[i][0], B[0][j]), pmul(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]
ONE = {0: 1}; ZERO = {}
def c(k, e=0): return {e: k} if k else {}
S1 = [[c(-1, 1), ONE], [ZERO, ONE]]          # s1 -> [[-t,1],[0,1]]
S2 = [[ONE, ZERO], [c(1, 1), c(-1, 1)]]       # s2 -> [[1,0],[t,-t]]
S1i = [[c(-1, -1), c(1, -1)], [ZERO, ONE]]    # inverse of S1
S2i = [[ONE, ZERO], [ONE, c(-1, -1)]]         # inverse of S2
def ident(): return [[ONE, ZERO], [ZERO, ONE]]
assert mmul(S1, S1i) == ident() and mmul(S2, S2i) == ident()
assert mmul(mmul(S1, S2), S1) == mmul(mmul(S2, S1), S2)   # braid relation
MX = mmul(S1, S2); MXi = mmul(S2i, S1i)
MY = mmul(mmul(S1i, S2i), S1i); MYi = mmul(mmul(S1, S2), S1)  # y -> (s1 s2 s1)^-1
def burau(w):
    M = ident()
    for ch in w: M = mmul(M, {'x': MX, 'X': MXi, 'y': MY, 'Y': MYi}[ch])
    return M
assert burau('xxxyy') == ident()   # x^3 y^2 = 1 in B_3
def eqG_burau(a, b): return burau(a) == burau(b)

ok = True
def check(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name); ok = ok and cond

A = 'XYYXYXYY'; B = 'xyyxyxyy'
P1 = 'XYXY' + A; P2 = 'xyxy' + B
C1 = red('xyxyxy' + A); C2 = red('Xyxyxy' + B)
al = inv(P1)[:7]
q1 = red(al + C1)
theta = ('xYXX', 'YXYXYXX'); theta_inv = ('xxxY', 'yXXXyXY')
r = 'xxxYXyXY'
def s_m(m): return 'x' + pw('y', m) + 'x' + pw('y', -(m + 1))
def vn(m): return 'xyxyxy' + A + ('XYXY' + A) * (m - 1) + 'Xyxyxy' + B + ('xyxy' + B) * (m - 2)
print('P1 =', P1, ' q1 =', q1, ' alpha =', al, ' ab(P1) =', ab(P1), ' ab(q1) =', ab(q1))
# (F)
check('theta(r) ~ x^3 y^2', cyc_eq(sub(r, *theta), 'xxxyy'))
check('theta o theta^-1 = id', sub(sub('x', *theta_inv), *theta) == 'x' and sub(sub('y', *theta_inv), *theta) == 'y')
check('P2 = alpha^-1 P1^-1 alpha', red(inv(al) + inv(P1) + al) == P2)
check('C2 alpha^-1 = P1^2 q1 P1^-2', red(C2 + inv(al)) == red(pw(P1, 2) + q1 + pw(P1, -2)))
def nielsen_basis(a, b):
    a, b = red(a), red(b)
    while True:
        best = None
        for na, nb in [(red(a + b), b), (red(a + inv(b)), b), (red(b + a), b), (red(inv(b) + a), b),
                       (a, red(b + a)), (a, red(b + inv(a))), (a, red(a + b)), (a, red(inv(a) + b))]:
            if len(na) + len(nb) < len(a) + len(b) and (best is None or len(na) + len(nb) < len(best[0]) + len(best[1])): best = (na, nb)
        if best is None: break
        a, b = best
    return len(a) == 1 and len(b) == 1 and a.lower() != b.lower()
check('(q1, P1) is a basis of F2 (Nielsen reduction)', nielsen_basis(q1, P1))
ok_v = all(cyc_eq(vn(m), q1 + pw(P1, m + 1) + q1 + pw(P1, -m)) for m in range(2, 41))
check('v_n ~ q1 P1^(m+1) q1 P1^-m in F2, m = 2..40 (algebraic consequence of the identities above)', ok_v)
# (G)
def sigma(w): return sub(sub(w, *theta_inv), q1, inv(P1))
check('sigma(theta(x)) = q1, sigma(theta(y)) = P1^-1', sigma(theta[0]) == q1 and sigma(theta[1]) == inv(P1))
cc = 'xyXyxyXyXyx'   # lift of cbar = x y x^2 y x y x^2 y x^2 y x  (x^2 = x^-1 in Gbar)
sx, sy = sigma('x'), sigma('y')
dx = (chi(sx) - chi('x')) // 6; dy = (chi(sy) - chi('y')) // 6
print('c =', cc, ' dx =', dx, ' dy =', dy)
lhs_x = red(cc + 'x' + inv(cc) + pw('xxx', dx)); lhs_y = red(cc + 'y' + inv(cc) + pw('xxx', dy))
check('sigma(x) = c x c^-1 z^dx in G  [normal form + chi]', eqG_nf(sx, lhs_x))
check('sigma(y) = c y c^-1 z^dy in G  [normal form + chi]', eqG_nf(sy, lhs_y))
check('sigma(x) = c x c^-1 z^dx in G  [reduced Burau]', eqG_burau(sx, lhs_x))
check('sigma(y) = c y c^-1 z^dy in G  [reduced Burau]', eqG_burau(sy, lhs_y))
ex, ey = ab(sub(s_m(7), *theta))
check('ab(theta(s_m)) = mu(theta)(2,-1) is independent of m: (%d,%d)' % (ex, ey), all(ab(sub(s_m(m), *theta)) == (ex, ey) for m in range(-20, 41)))
check('dx*e_x + dy*e_y = 0 on ab(theta(s_m))', dx * ex + dy * ey == 0)
good_nf = good_bu = good_vn = True
for m in range(-20, 41):
    w = red(q1 + pw(P1, -m) + q1 + pw(P1, m + 1))
    if w != sigma(sub(s_m(m), *theta)): good_nf = False
    rhs = red(cc + sub(s_m(m), *theta) + inv(cc))
    if not eqG_nf(w, rhs): good_nf = False
    if m in (-7, -3, 2, 3, 5, 6, 11, 17) and not eqG_burau(w, rhs): good_bu = False
    if m >= 2 and not cyc_eq(vn(m), w): good_vn = False
check('w_m = sigma(theta(s_m)) = c theta(s_m) c^-1 in G, m = -20..40 [normal form + chi]', good_nf)
check('same, m in {-7,-3,2,3,5,6,11,17} [reduced Burau]', good_bu)
check('v_n ~ w_m (cyclic, F2), m = 2..40', good_vn)
# (T)
def mm(X, Y): return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]], [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def minv(X):
    d = X[0][0]*X[1][1]-X[0][1]*X[1][0]; assert abs(d) == 1
    return [[d*X[1][1], -d*X[0][1]], [-d*X[1][0], d*X[0][0]]]
q = inv(q1)
M = [[ab(P1)[0], ab(q)[0]], [ab(P1)[1], ab(q)[1]]]
Rstd = mm(mm(M, [[1, 1], [0, -1]]), minv(M))
mt = [[ab(theta[0])[0], ab(theta[1])[0]], [ab(theta[0])[1], ab(theta[1])[1]]]
muH = mm(mm(minv(mt), Rstd), mt)
print('Rstd =', Rstd, ' mu(theta) =', mt, ' mu(H) =', muH)
check('w_m^-1 ~ P1^m q P1^-(m+1) q (twist form, a = m, b = m+1, a+b = 2m+1), m = -20..40',
      all(cyc_eq(inv(red(q1 + pw(P1, -m) + q1 + pw(P1, m + 1))), pw(P1, m) + q + pw(P1, -(m + 1)) + q) for m in range(-20, 41)))
check('Rstd = [[-6,5],[-7,6]] and mu(H) = [[-1,-13],[0,1]]', Rstd == [[-6, 5], [-7, 6]] and muH == [[-1, -13], [0, 1]])
rho_s = [[-1, 0], [1, 1]]
prod = mm(muH, rho_s); tr = prod[0][0] + prod[1][1]
check('mu(H) * [[-1,0],[1,1]] has trace %d (|trace| > 2: infinite order)' % tr, abs(tr) > 2)
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
