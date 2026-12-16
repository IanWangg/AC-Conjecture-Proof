#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §3): independent line checker for SL(3, p) separations (round54_en_sl3sep.cpp).
A certificate line '  t sl3 p A B' under a header 'W s ...' claims: x -> A, y -> B (3x3 over F_p, row-major) has det A = det B = 1,
W(A, B) = w I with w^3 = 1, and the characteristic polynomial of t(A, B) differs from that of z s(A, B)^e for every cube root of
unity z in F_p and e = +-1.  Then t is not conjugate to s^{+-1} in G_W = <x, y | W>: if t = c s^e c^-1 n with n in <<W>>, n maps to
a power of w I, so t(A, B) would be conjugate to a scalar multiple z s(A, B)^e.
This checker evaluates words in the transposed convention w(A, B) = (rev w)(A^T, B^T)^T (independent of the left-to-right product
of the search program), computes characteristic polynomials from the full 3x3 determinant expansion, and verifies p prime.
usage: round54_en_sl3check.py FILE [FILE ...]"""
import sys, gzip
def isprime(p): return p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))
def mul(a, b, p): return [[sum(a[i][k] * b[k][j] for k in range(3)) % p for j in range(3)] for i in range(3)]
def T(a): return [[a[j][i] for j in range(3)] for i in range(3)]
def det(a, p):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])) % p
def inv(a, p):
    d = det(a, p); di = pow(d, p - 2, p)
    c = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m = [[a[r][s] for s in range(3) if s != j] for r in range(3) if r != i]
            c[j][i] = ((-1) ** (i + j)) * (m[0][0] * m[1][1] - m[0][1] * m[1][0]) * di % p
    return c
def ev(w, A, B, p):
    """w(A, B) computed as (rev w)(A^T, B^T)^T"""
    g = {'x': T(A), 'X': T(inv(A, p)), 'y': T(B), 'Y': T(inv(B, p))}
    r = [[int(i == j) for j in range(3)] for i in range(3)]
    for ch in reversed(w): r = mul(r, g[ch], p)
    return T(r)
def charpoly(a, p):
    """coefficients (c2, c1, c0) of det(l I - a) = l^3 + c2 l^2 + c1 l + c0, from det at l = 0, 1, -1 ... exact interpolation"""
    vals = []
    for l in (0, 1, 2, 3):
        m = [[(l * (i == j) - a[i][j]) % p for j in range(3)] for i in range(3)]
        vals.append(det(m, p))
    # f(l) = l^3 + c2 l^2 + c1 l + c0; solve from f(0), f(1), f(2)
    c0 = vals[0]
    # f(1) - 1 - c0 = c2 + c1 ; f(2) - 8 - c0 = 4 c2 + 2 c1
    u = (vals[1] - 1 - c0) % p; v = (vals[2] - 8 - c0) % p
    c2 = (v - 2 * u) * pow(2, p - 2, p) % p if p != 2 else None
    if p == 2:   # direct expansion for p = 2
        c2 = (-(a[0][0] + a[1][1] + a[2][2])) % p
    c1 = (u - c2) % p
    assert (27 + 9 * c2 + 3 * c1 + c0 - vals[3]) % p == 0
    return (c2, c1, c0)
def scal(a, p):
    if any(a[i][j] % p for i in range(3) for j in range(3) if i != j): return None
    if not (a[0][0] == a[1][1] == a[2][2]): return None
    return a[0][0]
ok = bad = opn = 0
for fn in sys.argv[1:]:
    fh = gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)
    W = s = None
    for l in fh:
        if l.startswith('#') or not l.strip(): continue
        f = l.split()
        if not l.startswith(' '): W, s = f[0], f[1]; continue
        t = f[0]
        if f[1] == 'OPEN': opn += 1; continue
        assert f[1] == 'sl3'
        p = int(f[2]); A = [int(v) for v in f[3].split(',')]; B = [int(v) for v in f[4].split(',')]
        A = [A[0:3], A[3:6], A[6:9]]; B = [B[0:3], B[3:6], B[6:9]]
        good = isprime(p) and det(A, p) == 1 and det(B, p) == 1
        Wm = ev(W, A, B, p) if good else None
        w = scal(Wm, p) if good else None
        good = good and w is not None and pow(w, 3, p) == 1
        if good:
            Tm, Sm = ev(t, A, B, p), ev(s, A, B, p); Si = inv(Sm, p)
            ct = charpoly(Tm, p)
            for z in range(1, p):
                if pow(z, 3, p) != 1: continue
                for M in (Sm, Si):
                    zM = [[z * M[i][j] % p for j in range(3)] for i in range(3)]
                    if charpoly(zM, p) == ct: good = False
        if good: ok += 1
        else: bad += 1; print('FAILED', W, s, t, l.strip())
print(f'sl3 certificates verified {ok}, failed {bad}, open lines {opn}')
sys.exit(1 if bad else 0)
