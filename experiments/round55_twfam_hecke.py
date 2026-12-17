"""Round 55 twfam: second, independent check of the survivor-3 identities (certificates/round55_twfam_s3_identities.txt)
through a FAITHFUL matrix representation of Gbar5 = Z/5 * Z/2: the Hecke group H_5 = <S, U> in PSL(2, R),
S = [[0,-1],[1,0]], U = S T = [[0,-1],[1,lam]], lam = 2cos(pi/5) = golden ratio (lam^2 = lam + 1); Hecke (1936):
a -> U, b -> S is an isomorphism Z/5 * Z/2 -> H_5.  Arithmetic is exact in Z[lam] (pairs (u, v) = u + v lam).
For every ROW line, with D = d2(rho5phi), r = t2(rho5phi), C = c5(rho5) evaluated directly on matrices
(rho5phi: x -> S U^2, y -> U; rho5: x -> U, y -> S; d2 = c5(IX, IY) from the spec), the claim
  (D^eps3 r^k) r^-k = Q * prod(factors) * Q^-1     is checked as an equality of matrices up to sign.
Words and maps are re-implemented here (no import of other files).
usage: python3 experiments/round55_twfam_hecke.py certificates/round55_twfam_s3_identities.txt"""
import sys

def zm(p, q): return (p[0] * q[0] + p[1] * q[1], p[0] * q[1] + p[1] * q[0] + p[1] * q[1])
def za(p, q): return (p[0] + q[0], p[1] + q[1])
def zn(p): return (-p[0], -p[1])
Z0, Z1, LAM = (0, 0), (1, 0), (0, 1)
def mm(A, B):
    return (za(zm(A[0], B[0]), zm(A[1], B[2])), za(zm(A[0], B[1]), zm(A[1], B[3])),
            za(zm(A[2], B[0]), zm(A[3], B[2])), za(zm(A[2], B[1]), zm(A[3], B[3])))
def minv(A): return (A[3], zn(A[1]), zn(A[2]), A[0])          # det 1
I2 = (Z1, Z0, Z0, Z1)
S = (Z0, zn(Z1), Z1, Z0)
U = (Z0, zn(Z1), Z1, LAM)
def mpow(A, k):
    R = I2; B = A if k >= 0 else minv(A)
    for _ in range(abs(k)): R = mm(R, B)
    return R
def eq_pm(A, B): return A == B or A == tuple(zn(x) for x in B)
assert eq_pm(mpow(U, 5), I2) and not eq_pm(U, I2) and eq_pm(mm(S, S), I2) and not eq_pm(S, I2)

def ev(word, X, Y):
    d = {'x': X, 'X': minv(X), 'y': Y, 'Y': minv(Y)}
    R = I2
    for c in word: R = mm(R, d[c])
    return R
def ev_nf(nf):           # a^k0 b a^k1 ... b a^kn
    ks = [int(t) for t in nf.split('.')]
    R = mpow(U, ks[0])
    for k in ks[1:]: R = mm(mm(R, S), mpow(U, k))
    return R
INV = str.maketrans('xXyY', 'XxYy')
def winv(w): return w[::-1].translate(INV)
def subst(word, m):
    return ''.join({'x': m[0], 'X': winv(m[0]), 'y': m[1], 'Y': winv(m[1])}[c] for c in word)
def fred(w):
    o = []
    for c in w:
        if o and o[-1] == c.translate(INV): o.pop()
        else: o.append(c)
    return ''.join(o)
def fcred(w):
    w = fred(w)
    while len(w) >= 2 and w[0] == w[-1].translate(INV): w = w[1:-1]
    return w
R0 = 'xxxxyXXXy'; TH1 = ('XXYXXXYXXXY', 'yxxx')
C5W = fcred(subst(R0, TH1))               # c5 = cyclic reduction of theta1(R0), as in Rounds 52-55 (the element matters)

def main():
    n = 0
    XP, YP = mm(S, mpow(U, 2)), U          # rho5phi
    Cm = ev(C5W, U, S)                     # rho5(c5)
    for ln in open(sys.argv[1]):
        if not ln.startswith('ROW'): continue
        _, spec, e3, k, e2, Q, facs = ln.split()
        t2, X, Y, IX, IY, Pp = spec.split(':'); e3, k, e2 = int(e3), int(k), int(e2)
        assert Pp == '5'
        d2 = subst(C5W, (IX, IY))
        D = ev(d2, XP, YP); r = ev(t2, XP, YP)
        lhs = mm(mm(mpow(D, e3), mpow(r, k)), mpow(r, -k))
        P = I2; ssum = 0; nC = 0
        for f in facs.split(';'):
            t = f.split(':')
            if t[0] == 'C':
                assert int(t[1]) == e2; nC += 1; P = mm(P, Cm if e2 == 1 else minv(Cm))
            else:
                g = ev_nf(t[1]); s = int(t[2]); ssum += s
                P = mm(P, mm(mm(g, mpow(r, s)), minv(g)))
        Qm = ev_nf(Q)
        rhs = mm(mm(Qm, P), minv(Qm))
        assert nC == 1 and ssum == -k, ln
        assert eq_pm(lhs, rhs), ('identity fails', ln)
        n += 1
    print(f'{n} identities OK in the Hecke group H_5 (faithful image of Gbar5), exact arithmetic in Z[(1+sqrt5)/2]')

main()
