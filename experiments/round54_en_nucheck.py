#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §2.4): which separating representations factor through Gbar_W = <x, y | W, nu(W)>?
nu = (x -> x^-1, y -> y^-1).  For each certificate line of the SL(3, p) format ('  t sl3 p A B', round54_en_sl3check.py) or of
the permutation format ('  t sep K a b', round52_en_permcheck.py; '  t orb|orb2 K a b k', round54_en_orbcheck.py), evaluate nu(W):
if nu(W)(A, B) is a scalar u I with u^3 = 1 (resp. nu(W)(a, b) = id), the separating map also kills nu(W) modulo the centre, so
it induces Gbar_W -> PSL(3, p) (resp. -> S_K) and the separation holds in Gbar_W too: t is conjugate to neither s nor s^-1 in
Gbar_W.  (Only meaningful for lines that the respective checker accepts; this script re-checks W itself as well.)
usage: round54_en_nucheck.py FILE [FILE ...]"""
import sys
def nu(w): return w.swapcase()
# permutations, right action as in round52_en_permcheck.py
def compose(p, q): return tuple(q[i] for i in p)
def pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def pev(w, a, b):
    A, B = pinv(a), pinv(b); r = tuple(range(len(a)))
    for c in w: r = compose(r, {'x': a, 'X': A, 'y': b, 'Y': B}[c])
    return r
# 3x3 matrices over F_p, left-to-right products
def mm(A, B, p): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) % p for j in range(3)) for i in range(3))
def det(a, p): return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
                       + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])) % p
def minv(a, p):
    di = pow(det(a, p), p - 2, p); c = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m = [[a[r][s] for s in range(3) if s != j] for r in range(3) if r != i]
            c[j][i] = ((-1) ** (i + j)) * (m[0][0] * m[1][1] - m[0][1] * m[1][0]) * di % p
    return tuple(tuple(r) for r in c)
def mev(w, A, B, p):
    g = {'x': A, 'X': minv(A, p), 'y': B, 'Y': minv(B, p)}; r = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for c in w: r = mm(r, g[c], p)
    return r
def cube_scalar(M, p):
    off = all(M[i][j] == 0 for i in range(3) for j in range(3) if i != j)
    return off and M[0][0] == M[1][1] == M[2][2] and pow(M[0][0], 3, p) == 1
n_gbar = n_not = 0
for fn in sys.argv[1:]:
    W = s = None
    for line in open(fn):
        f = line.split()
        if not f or line.startswith('#'): continue
        if not line.startswith(' '): W, s = f[0], f[1]; continue
        if f[1] == 'sl3':
            p = int(f[2]); a = [int(v) for v in f[3].split(',')]; b = [int(v) for v in f[4].split(',')]
            A = (tuple(a[0:3]), tuple(a[3:6]), tuple(a[6:9])); B = (tuple(b[0:3]), tuple(b[3:6]), tuple(b[6:9]))
            okW, okN = cube_scalar(mev(W, A, B, p), p), cube_scalar(mev(nu(W), A, B, p), p)
            kind = 'SL(3,%d)' % p
        elif f[1] in ('sep', 'orb', 'orb2'):
            K = int(f[2]); a = tuple(int(v) for v in f[3].split(',')); b = tuple(int(v) for v in f[4].split(','))
            okW, okN = pev(W, a, b) == tuple(range(K)), pev(nu(W), a, b) == tuple(range(K))
            kind = 'S_%d' % K
        else: continue
        if not okW: print('BAD (W not killed)', W, f[0]); continue
        print('%-12s %-8s %s %s' % ('GBAR' if okN else 'not-Gbar', kind, W, f[0]))
        n_gbar += okN; n_not += (not okN)
print('separations that factor through Gbar_W: %d; that do not: %d' % (n_gbar, n_not))
