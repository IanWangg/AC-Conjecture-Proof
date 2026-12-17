#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.3): independent line checker for matrix separation certificates written by
round55_en_level3rep.g.  A block
    MATREP W s q n a_11,...,a_nn b_11,...,b_nn
      t SEP tr_t <int> tr_s <int> tr_s^-1 <int>
certifies, for every SEP line, that
  * q is prime and A = (a_ij), B = (b_ij) are invertible n x n matrices over F_q,
  * W(A, B) = I, so x -> A, y -> B induces a homomorphism G_W = <x, y | W> -> GL(n, q),
  * tr t(A, B) is neither tr s(A, B) nor tr s(A, B)^-1.
Conjugate elements have equal traces, so t is then conjugate to neither s nor s^-1 in G_W: (W, t) is not in Fam(W, [s]).
Words are evaluated left to right with explicit inverses computed by Gaussian elimination (independent of GAP).
usage: round55_en_matcheck.py CERTFILE [CERTFILE ...]   (exit 1 on any failure)"""
import sys, gzip

def isprime(p):
    return p >= 2 and all(p % i for i in range(2, int(p ** 0.5) + 1))

def mul(X, Y, q):
    n = len(X)
    return [[sum(X[i][k] * Y[k][j] for k in range(n)) % q for j in range(n)] for i in range(n)]

def inv(X, q):
    n = len(X)
    M = [list(r) + [int(i == j) for j in range(n)] for i, r in enumerate(X)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] % q), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]
        f = pow(M[c][c], q - 2, q)
        M[c] = [v * f % q for v in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                g = M[r][c]
                M[r] = [(v - g * w) % q for v, w in zip(M[r], M[c])]
    return [row[n:] for row in M]

def ev(w, gens, q, n):
    R = [[int(i == j) for j in range(n)] for i in range(n)]
    for ch in w:
        R = mul(R, gens[ch], q)
    return R

def tr(X, q): return sum(X[i][i] for i in range(len(X))) % q

def main(files):
    ok = bad = 0; gens = None
    for fn in files:
        f = gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)
        for line in f:
            p = line.split()
            if not p: continue
            if p[0] == 'MATREP':
                W, s, q, n = p[1], p[2], int(p[3]), int(p[4])
                a = [int(v) % q for v in p[5].split(',')]; b = [int(v) % q for v in p[6].split(',')]
                A = [a[i * n:(i + 1) * n] for i in range(n)]; B = [b[i * n:(i + 1) * n] for i in range(n)]
                Ai, Bi = inv(A, q), inv(B, q)
                I = [[int(i == j) for j in range(n)] for i in range(n)]
                if not isprime(q) or Ai is None or Bi is None or len(a) != n * n or len(b) != n * n:
                    print('BAD block', W, s); gens = None; bad += 1; continue
                gens = {'x': A, 'X': Ai, 'y': B, 'Y': Bi}
                if ev(W, gens, q, n) != I:
                    print('BAD relator', W); gens = None; bad += 1; continue
                trs = tr(ev(s, gens, q, n), q)
                sinv = ''.join(c.swapcase() for c in reversed(s))
                trsi = tr(ev(sinv, gens, q, n), q)
                continue
            if p[1] == 'SEP':
                if gens is None: bad += 1; print('BAD no block', p[0]); continue
                trt = tr(ev(p[0], gens, q, n), q)
                if trt != trs and trt != trsi and trt == int(p[3]) % q and trs == int(p[5]) % q and trsi == int(p[7]) % q:
                    ok += 1
                else:
                    bad += 1; print('FAILED', W, p[0], trt, trs, trsi)
    print('matrix certificates verified', ok, 'failed', bad)
    return bad == 0

if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1:]) else 1)
