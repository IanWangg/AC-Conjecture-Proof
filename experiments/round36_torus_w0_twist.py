#!/usr/bin/env python3
"""Round 36, track torus: the F3 class W0 = xxxyXYxyxYXXyXYXyXY (research/round-36-torus.md §4.2).
Part 1: Stab(W0) in Out(F2) = GL2(Z): level graph of length-preserving Whitehead moves (same generators and matrix convention as
        experiments/round36_torus_open.cpp: 0 x->xy, 1 x->xY, 2 y->yx, 3 y->yX, 4 swap, 5 x->X, 6 y->Y; mu(g_n...g_1) = M_n...M_1).
Part 2: A = <x0, x1 | x0^3 x1^-1 x0 x1 x0^-2 x1^-1 x0^-1 x1^-1> as F6 x|_alpha Z (t = x1, c = x0 x1^-2, c_i = t^i c t^-i, basis
        c1..c6, alpha(c_i) = c_{i+1}, alpha(c6) = c5^-1 c2^-1 c1 c3 c5 c6); exact check that W0' maps to 1; homology classes [v]
        of the F6-parts needed for the twist equations; characteristic polynomial of alpha_* and its cyclotomic factors.
Usage: python3 round36_torus_w0_twist.py"""
import sympy as sp
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    o = []
    for ch in w:
        if o and o[-1] == INV[ch]: o.pop()
        else: o.append(ch)
    return ''.join(o)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def inv(w): return ''.join(INV[c] for c in reversed(w))
def canon(w):
    w = cred(w); c = []
    for v in (w, inv(w)): c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c)
GEN = [{'x': 'xy', 'X': 'YX', 'y': 'y', 'Y': 'Y'}, {'x': 'xY', 'X': 'yX', 'y': 'y', 'Y': 'Y'},
       {'x': 'x', 'X': 'X', 'y': 'yx', 'Y': 'XY'}, {'x': 'x', 'X': 'X', 'y': 'yX', 'Y': 'xY'},
       {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, {'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'}, {'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}]
GM = [sp.Matrix([[1, 0], [1, 1]]), sp.Matrix([[1, 0], [-1, 1]]), sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, -1], [0, 1]]),
      sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[-1, 0], [0, 1]]), sp.Matrix([[1, 0], [0, -1]])]
def app(g, w): return red(''.join(GEN[g][c] for c in w))
W0 = 'xxxyXYxyxYXXyXYXyXY'
S = {'s1': 'xyxYxyXYXyxYY', 's2': 'xyxYxyXYXyyxY', 's3': 'xyxYxyXYXyxYxY'}
FR = {'s1': sp.Matrix([[1, 0], [0, -1]]), 's2': sp.Matrix([[1, -3], [0, -1]]), 's3': sp.Matrix([[1, 1], [0, -1]])}  # D-coset reps (sig file C lines)
print('## Part 1: stabilizer of the cyclic word W0 (up to inversion) in Out(F2) = GL2(Z)')
n = len(cred(W0)); V = [cred(W0)]; MQ = [sp.eye(2)]; seen = {canon(W0): 0}; loops = []
q = 0
while q < len(V):
    for g in range(7):
        o = cred(app(g, V[q]))
        if len(o) != n: continue
        c = canon(o)
        if c in seen: loops.append((q, g, seen[c])); continue
        seen[c] = len(V); V.append(o); MQ.append(GM[g] * MQ[q])
    q += 1
print(f'level graph: {len(V)} cyclic words of length {n} (minimal: no Whitehead move shortens W0: '
      f'{all(len(cred(app(g, W0))) >= n for g in range(4))})')
PAR = {0: None}
# rebuild parent pointers by a second BFS (same order) to read off generator sequences
V2 = [cred(W0)]; P2 = [(-1, -1)]; seen2 = {canon(W0): 0}; q = 0
while q < len(V2):
    for g in range(7):
        o = cred(app(g, V2[q]))
        if len(o) != n: continue
        c = canon(o)
        if c in seen2: continue
        seen2[c] = len(V2); V2.append(o); P2.append((q, g))
    q += 1
def path(q):
    p = []
    while P2[q][0] >= 0: p.append(P2[q][1]); q = P2[q][0]
    return p[::-1]
INVG = {0: [1], 1: [0], 2: [3], 3: [2], 4: [4], 5: [5], 6: [6]}
def seqinv(sq): return [h for g in reversed(sq) for h in INVG[g]]
gens = {}
for (q1, g, q2) in loops:
    m = MQ[q2].inv() * GM[g] * MQ[q1]
    if m != sp.eye(2) and tuple(m) not in gens: gens[tuple(m)] = path(q1) + [g] + seqinv(path(q2))
print(f'non-identity loop matrices (generators of mu(Stab W0)): {len(gens)}')
def appseq(sq, w):
    for g in sq: w = app(g, w)
    return w
for m in sorted(gens):
    sq = gens[m]
    print('  ', m, 'sequence', sq, ': x ->', appseq(sq, 'x'), ', y ->', appseq(sq, 'y'), '; maps W0 to a rotation of W0^{+-1}:', canon(appseq(sq, W0)) == canon(W0))
STABSEQ = gens
# check: phi_k (y -> y x^k) fixes W0 as an element of F2; matrix of gen 3 (y -> yX = phi_-1)
print('phi_1 = gen 2 fixes W0 exactly:', app(2, W0) == W0, '; phi_-1 = gen 3 fixes W0 exactly:', app(3, W0) == W0)
print('phi_-1(s1) == s3 exactly:', app(3, S['s1']) == S['s3'])
D = None
g13 = FR['s3'] * GM[3] * FR['s1'].inv()
print('g = F(s3) mu(phi_-1) F(s1)^-1 =', list(g13), '(D-membership is checked by the closure: identity => in D)')
print()
print('## Part 2: A = F6 x| Z')
# free group on c1..c6: letters (i, e) with e = +-1
def fred(w):
    o = []
    for l in w:
        if o and o[-1][0] == l[0] and o[-1][1] == -l[1]: o.pop()
        else: o.append(l)
    return o
def finv(w): return [(i, -e) for (i, e) in reversed(w)]
ALPHA = {i: [(i + 1, 1)] for i in range(1, 6)}
ALPHA[6] = [(5, -1), (2, -1), (1, 1), (3, 1), (5, 1), (6, 1)]
C0 = [(1, 1), (4, 1), (6, 1), (5, -1), (4, -1), (2, -1)]          # c0 = alpha^-1(c1)
AINV = {i: [(i - 1, 1)] for i in range(2, 7)}
AINV[1] = C0
def aut(w, k):
    for _ in range(abs(k)):
        mp = ALPHA if k > 0 else AINV
        o = []
        for (i, e) in w: o += mp[i] if e == 1 else finv(mp[i])
        w = fred(o)
    return w
# check alpha^-1 alpha = id on the basis
print('alpha^-1 o alpha = id on c1..c6:', all(aut(aut([(i, 1)], 1), -1) == [(i, 1)] for i in range(1, 7)))
def mulA(p, q): return (fred(p[0] + aut(q[0], p[1])), p[1] + q[1])
def invA(p): return (aut(finv(p[0]), -p[1]), -p[1])
X0 = (C0, 2); X1 = ([], 1)
def evalA(word):   # word over x0 = 'a', X0 = 'A', x1 = 'b', X1 = 'B'
    r = ([], 0)
    for ch in word: r = mulA(r, {'a': X0, 'A': invA(X0), 'b': X1, 'B': invA(X1)}[ch])
    return r
W0p = 'aaaBabAABAB'   # x0^3 x1^-1 x0 x1 x0^-2 x1^-1 x0^-1 x1^-1
W0p = 'aaa' + 'B' + 'a' + 'b' + 'AA' + 'B' + 'A' + 'B'
print('W0\'(x0, x1) = x0^3 x1^-1 x0 x1 x0^-2 x1^-1 x0^-1 x1^-1 maps to the identity of F6 x| Z:', evalA(W0p) == ([], 0))
def subst_xy(w):   # rewrite W0 (over x, y) as a word in x0 = x, x1 = y x y^-1: check
    return w
a1 = 'abaBAb'; a2 = 'babaBA'
print('W0 = W0\'(x, yxY):', red(W0p.replace('a', '0').replace('A', '1').replace('b', '2').replace('B', '3')
      .replace('0', 'x').replace('1', 'X').replace('2', 'yxY').replace('3', 'yXY')) == W0)
print('s1 = a1 y^-1, a1 = x0 x1 x0 x1^-1 x0^-1 x1:', red(a1.replace('a', 'x').replace('A', 'X').replace('b', 'yxY').replace('B', 'yXY') + 'Y') == S['s1'])
print('s3 = a1 x0 y^-1:', red(a1.replace('a', 'x').replace('A', 'X').replace('b', 'yxY').replace('B', 'yXY') + 'xY') == S['s3'])
s2rot = red(a2.replace('a', 'x').replace('A', 'X').replace('b', 'yxY').replace('B', 'yXY') + 'y')
print('s2 ~ a2 y, a2 = x1 x0 x1 x0 x1^-1 x0^-1:', canon(s2rot) == canon(S['s2']))
M = sp.zeros(6, 6)
for i in range(1, 7):
    for (j, e) in ALPHA[i]: M[j - 1, i - 1] += e
def hom(w):
    h = sp.zeros(6, 1)
    for (i, e) in w: h[i - 1] += e
    return h
p = M.charpoly(sp.Symbol('t')).as_expr()
print('alpha_* on H1(F6) = Z^6: char poly', sp.factor(p), '; Alexander polynomial of A (Fox):', '1 - t + t^2 + t^5 - t^6')
t = sp.Symbol('t')
cyc = [k for k in range(1, 19) if sp.rem(sp.Poly(p, t), sp.Poly(sp.cyclotomic_poly(k, t), t)).is_zero]
print('cyclotomic factors Phi_k (k <= 18, all with phi(k) <= 6):', cyc if cyc else 'none', '=> no eigenvalue of alpha_* is a root of unity:', not cyc)
roots = sp.Poly(p, t).nroots(n=30)
print('eigenvalue moduli:', sorted(round(float(abs(r)), 6) for r in roots))
A1 = evalA(a1); A2 = evalA(a2)
v1 = mulA(mulA(A1, X0), invA(A1))            # a1 x0 a1^-1 = v1 t^2
v2 = mulA(mulA(invA(A2), X0), A2)            # a2^-1 x0 a2 = v2 t^2
print('a1 x0 a1^-1 = v t^2 with t-exponent', v1[1], '; [v] =', list(hom(v1[0])), '; nonzero:', hom(v1[0]) != sp.zeros(6, 1))
print('a2^-1 x0 a2 = v2 t^2 with t-exponent', v2[1], '; [v2] =', list(hom(v2[0])), '; nonzero:', hom(v2[0]) != sp.zeros(6, 1))
print('[c0] =', list(hom(C0)), '; nonzero:', hom(C0) != sp.zeros(6, 1))
# cross pairs: phi_k(s1) ~ s2^-1 <=> (Collins) x1^m a2^-1 x0^-m = a1 x0^-k with m = 2k - 6 ; phi_k(s3) ~ s2^-1 similarly with a3 = a1 x0
# homology quotient A -> Z^6 x|_M Z: (h, n) * (h', n') = (h + M^n h', n + n')
Minv = M.inv()
def Mp(n): return M ** n if n >= 0 else Minv ** (-n)
def hmul(p, q): return (p[0] + Mp(p[1]) * q[0], p[1] + q[1])
def hinv(p): return (-(Mp(-p[1]) * p[0]), -p[1])
def hpow(P, k):
    r = (sp.zeros(6, 1), 0); Q = P if k >= 0 else hinv(P)
    for _ in range(abs(k)): r = hmul(r, Q)
    return r
H = lambda P: (hom(P[0]), P[1])
hX0, hX1, hA1, hA2 = H(X0), H(X1), H(A1), H(A2)
print('cross pairs phi_k(s) ~ s2^-1 (s = s1, s3): Collins gives x1^m a2^-1 x0^-m = a x0^-k in A (a = a1 or a1 x0, m fixed by the')
print('  t-exponent); necessary: equality in the homology quotient Z^6 x| Z.  Integer k in [-60, 60] passing the homology test:')
for lab, aa in (('s1', hA1), ('s3', hmul(hA1, hX0))):
    sols = []
    for k in range(-60, 61):
        m = (2 * k - aa[1]) - hA2[1]          # t-exponent: -m - 3 = aa_t - 2k  (a2 has t-exponent 3)
        m = 2 * k - aa[1] - hA2[1]
        L = hmul(hmul(hpow(hX1, m), hinv(hA2)), hpow(hX0, -m)); R = hmul(aa, hpow(hX0, -k))
        assert L[1] == R[1], (k, m, L[1], R[1])
        if L[0] == R[0]: sols.append((k, m))
    print(f'  {lab}:', sols if sols else 'none')
print()
print('## Part 3: exact check of the cross relation found by the homology test, and the frames')
def xpow(P, k):
    r = ([], 0); Q = P if k >= 0 else invA(P)
    for _ in range(abs(k)): r = mulA(r, Q)
    return r
E = mulA(mulA(A1, xpow(X0, -3)), A2)
print('a1 x0^-3 a2 = 1 in A (so phi_3(s1) = a1 x0^-3 y^-1 = a2^-1 y^-1 ~ s2^-1 exactly):', E == ([], 0))
print('phi_3(s1) and s2^-1 as cyclic words:', canon(app(2, app(2, app(2, S['s1'])))), canon(inv(S['s2'])))
for (si, sj, k) in (('s1', 's3', -1), ('s1', 's2', 3), ('s3', 's2', 4)):
    mu = sp.Matrix([[1, k], [0, 1]])
    g = FR[sj] * mu * FR[si].inv()
    print(f'  ({si}, {sj}^+-1, tau = phi_{k}): g = F({sj}) mu(tau) F({si})^-1 =', list(g))
