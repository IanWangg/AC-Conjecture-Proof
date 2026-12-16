#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §2.5): is a separated survivor t conjugate to nu(s)^{+-1} in G_W?
nu = (x -> x^-1, y -> y^-1); nu(s) = rev(s)^-1 (rev = letter reversal).  For every rho: F_2 -> SL(2, R),
tr rho(rev w) = tr rho(w) (transpose: (A^T, B^T) has the character of (A, B)) and tr M^-1 = tr M, so tr rho(nu s) = tr rho(s)
identically: if t ~ nu(s)^{+-1} in G_W, then t is exactly SL(2)-blind against s, whether or not t ~ s^{+-1}.
For each separating certificate line ('  t sl3 p A B' of round54_en_sl3check.py; '  t sep K a b' of round52_en_permcheck.py;
'  t orb|orb2 K a b k' of round54_en_orbcheck.py) this script compares the image of t with that of nu(s)^{+-1} by a class
invariant: SL(3, p): characteristic polynomials of t(A, B) and z nu(s)(A, B)^e (z^3 = 1, e = +-1); permutations: cycle types
of t^k and nu(s)^k.  'NU-SEP' = the invariant differs for both signs (so t is conjugate to neither nu(s) nor nu(s)^-1 in G_W);
'nu-consistent' = it agrees (no conclusion).  The same is printed for s itself as a control ('s-sep' expected).
usage: round54_en_revcheck.py FILE [FILE ...]"""
import sys
from collections import Counter
def nu(w): return w.swapcase()
def compose(p, q): return tuple(q[i] for i in p)
def pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def pev(w, a, b):
    A, B = pinv(a), pinv(b); r = tuple(range(len(a)))
    for c in w: r = compose(r, {'x': a, 'X': A, 'y': b, 'Y': B}[c])
    return r
def ppow(g, k):
    r = tuple(range(len(g)))
    for _ in range(k): r = compose(r, g)
    return r
def ctype(g):
    seen = [False] * len(g); c = Counter()
    for i in range(len(g)):
        if not seen[i]:
            n = 0; j = i
            while not seen[j]: seen[j] = True; j = g[j]; n += 1
            c[n] += 1
    return tuple(sorted(c.items()))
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
def cpoly(M, p):
    tr = (M[0][0] + M[1][1] + M[2][2]) % p
    c2 = (M[0][0] * M[1][1] - M[0][1] * M[1][0] + M[0][0] * M[2][2] - M[0][2] * M[2][0] + M[1][1] * M[2][2] - M[1][2] * M[2][1]) % p
    return (tr, c2, det(M, p))
def sl3_sep(t, u, A, B, p):
    """True iff t(A,B) has a characteristic polynomial different from every z u(A,B)^e (z^3 = 1, e = +-1)."""
    T = cpoly(mev(t, A, B, p), p)
    for e in (u, u[::-1].swapcase()):
        U = mev(e, A, B, p)
        for z in range(1, p):
            if pow(z, 3, p) != 1: continue
            Z = tuple(tuple(z * v % p for v in r) for r in U)
            if cpoly(Z, p) == T: return False
    return True
res = Counter()
for fn in sys.argv[1:]:
    W = s = None
    for line in open(fn):
        f = line.split()
        if not f or line.startswith('#'): continue
        if not line.startswith(' '): W, s = f[0], f[1]; continue
        t = f[0]
        if f[1] == 'sl3':
            p = int(f[2]); a = [int(v) for v in f[3].split(',')]; b = [int(v) for v in f[4].split(',')]
            A = (tuple(a[0:3]), tuple(a[3:6]), tuple(a[6:9])); B = (tuple(b[0:3]), tuple(b[3:6]), tuple(b[6:9]))
            ss, sn = sl3_sep(t, s, A, B, p), sl3_sep(t, nu(s), A, B, p); kind = 'SL(3,%d)' % p
        elif f[1] in ('sep', 'orb', 'orb2'):
            K = int(f[2]); a = tuple(int(v) for v in f[3].split(',')); b = tuple(int(v) for v in f[4].split(','))
            k = int(f[5]) if f[1] != 'sep' else 1
            if pev(W, a, b) != tuple(range(K)): print('BAD (W not killed)', W, t); continue
            ct = ctype(ppow(pev(t, a, b), k))
            ss = ct != ctype(ppow(pev(s, a, b), k)); sn = ct != ctype(ppow(pev(nu(s), a, b), k))
            kind = 'S_%d%s' % (K, '' if f[1] == 'sep' else ' (' + f[1] + ', k=%d)' % k)
        else: continue
        print('%-13s %-6s %-22s %s %s' % ('NU-SEP' if sn else 'nu-consistent', 's-sep' if ss else 's-equal', kind, W, t))
        res[(sn, ss)] += 1
print('lines: nu-separated %d, nu-consistent %d (of these, s-invariant equal as well: %d)' % (
    sum(v for (a, b), v in res.items() if a), sum(v for (a, b), v in res.items() if not a), res[(False, False)]))
