#!/usr/bin/env python3
"""Round 31 (hubs), lead 3 (partial): do the hub families of U18a / V20a contain a collapse state?

By Lemma Z the T(2,9) family of (r_k, t), t = (xy^3)^2 y^-9, contains (after phi: x -> x y^(-9s), y -> y^eps)
the hub state (T_s, h) with T_s = (x y^(3eps-9s))^2 y^(-9eps), h = W(-eps, -eps-9s) = x^k y^b1 x^(1-k) y^c1.
h has two W-structures (cyclic rotations with x-exponent sum 1):
  S1: k, beta = b1, c = c1      u = y^-c1 x^-1,  collapse partners u^N y^M with M + b1*N = +-1
  S2: 1-k, beta = c1, c = b1    u = y^-b1 x^-1,  collapse partners u^N y^M with M + c1*N = +-1
If (h, u^N y^M) were in Fam(h, [T_s]), then u^N y^M would be conjugate in G_h to T_s^{+-1}, so
tr rho(u^N y^M) = tr rho(T_s) for every rho: G_h -> SL2(F_p) (squares of traces for PSL2).  For fixed rho
the traces of u^N y^(d - beta N) are periodic in N (period lcm of the orders), so one rho excludes ALL N, M
for a structure.  Every exclusion is re-checked with plain integer arithmetic.
"""
import numpy as np, sys, json
from math import gcd

def red(w):
    out = []
    for ch in w:
        if out and out[-1] == ch.swapcase(): out.pop()
        else: out.append(ch)
    return ''.join(out)
def pw(w, n): return red(w * n) if n >= 0 else red(w[::-1].swapcase() * (-n))
def W(k, a, b): return red(pw('x', k) + pw('y', a) + pw('x', 1 - k) + pw('y', b))

def sl2_all(p):
    a, b, c, d = np.meshgrid(*(np.arange(p),) * 4, indexing='ij')
    m = ((a * d - b * c) % p == 1)
    return np.stack([a[m], b[m], c[m], d[m]], axis=1).reshape(-1, 2, 2).astype(np.int64)

def batch_word(word, X, Xi, Y, Yi, p):
    N = Y.shape[0]
    R = np.broadcast_to(np.eye(2, dtype=np.int64), (N, 2, 2)).copy()
    for ch in word:
        M = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}[ch]
        if M.ndim == 2: M = np.broadcast_to(M, (N, 2, 2))
        R = np.einsum('nij,njk->nik', R, M) % p
    return R

def mul(A, B, p):
    return ((A[0]*B[0] + A[1]*B[2]) % p, (A[0]*B[1] + A[1]*B[3]) % p, (A[2]*B[0] + A[3]*B[2]) % p, (A[2]*B[1] + A[3]*B[3]) % p)
def minv(A, p): return (A[3] % p, (-A[1]) % p, (-A[2]) % p, A[0] % p)
def word_int(word, X, Y, p):
    m = {'x': X, 'X': minv(X, p), 'y': Y, 'Y': minv(Y, p)}
    R = (1, 0, 0, 1)
    for ch in word: R = mul(R, m[ch], p)
    return R
def mpow(A, n, p):
    if n < 0: A, n = minv(A, p), -n
    R = (1, 0, 0, 1)
    while n:
        if n & 1: R = mul(R, A, p)
        A = mul(A, A, p); n >>= 1
    return R
def order(A, p):
    R = A; n = 1
    while R != (1, 0, 0, 1):
        R = mul(R, A, p); n += 1
        if n > 4 * p + 8: return None
    return n

def excludes(X, Y, p, proj, h, T, ustr, beta):
    """does rho (x->X, y->Y) exclude every collapse partner u^N y^(d-beta N), d=+-1, from the class of T^{+-1}?"""
    tr = lambda A: (A[0] + A[3]) % p
    tT = tr(word_int(T, X, Y, p))
    A = word_int(ustr, X, Y, p); B = Y
    oA, oB = order(A, p), order(B, p)
    if oA is None or oB is None: return False
    L = oA * oB // gcd(oA, oB)
    for d in (1, -1):
        for N in range(L):
            t = tr(mul(mpow(A, N, p), mpow(B, d - beta * N, p), p))
            if (t == tT) if not proj else ((t * t - tT * tT) % p == 0):
                return False
    return True

def run(k, eps, s, PMAX=31):
    b1, c1 = -eps, -eps - 9 * s
    h = W(k, b1, c1)
    T = red(pw('x' + pw('y', 3 * eps - 9 * s), 2) + pw('y', -9 * eps))
    structs = [('S1', red(pw('y', -c1) + 'X'), b1), ('S2', red(pw('y', -b1) + 'X'), c1)]
    done = {}
    primes = [q for q in range(3, PMAX + 1) if all(q % dd for dd in range(2, int(q ** 0.5) + 1))]
    for p in primes:
        if len(done) == 2: break
        Ys = sl2_all(p)
        Yis = np.stack([Ys[:, 1, 1], (-Ys[:, 0, 1]) % p, (-Ys[:, 1, 0]) % p, Ys[:, 0, 0]], axis=1).reshape(-1, 2, 2)
        for a in range(p):
            if len(done) == 2: break
            X = np.array([[0, p - 1], [1, a]], dtype=np.int64); Xi = np.array([[a, 1], [p - 1, 0]], dtype=np.int64)
            Hm = batch_word(h, X, Xi, Ys, Yis, p)
            isI = (Hm[:, 0, 0] == 1) & (Hm[:, 1, 1] == 1) & (Hm[:, 0, 1] == 0) & (Hm[:, 1, 0] == 0)
            ism = (Hm[:, 0, 0] == p - 1) & (Hm[:, 1, 1] == p - 1) & (Hm[:, 0, 1] == 0) & (Hm[:, 1, 0] == 0)
            for sel, proj in ((isI, False), (ism, True)):
                for i in np.nonzero(sel)[0][:400]:
                    Xt = (0, p - 1, 1, a); Yt = tuple(int(v) for v in Ys[i].reshape(4))
                    # skip reps with abelian image (they cannot separate anything beyond H_1)
                    if mul(Xt, Yt, p) == mul(Yt, Xt, p): continue
                    for (nm, ustr, beta) in structs:
                        if nm in done: continue
                        if excludes(Xt, Yt, p, proj, h, T, ustr, beta):
                            hc = word_int(h, Xt, Yt, p)
                            assert hc == ((1, 0, 0, 1) if not proj else (p - 1, 0, 0, p - 1))
                            done[nm] = {'p': p, 'x': Xt, 'y': Yt, 'h->': '-I' if proj else 'I'}
                    if len(done) == 2: break
                if len(done) == 2: break
    return h, T, done

def main():
    PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 31
    S = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    out = []
    for k in (3, 4):
        for eps in (1, -1):
            for s in range(-S, S + 1):
                if s == 0: continue
                h, T, done = run(k, eps, s, PMAX)
                status = 'EXCLUDED (both structures)' if len(done) == 2 else 'open: ' + ','.join(n for n in ('S1', 'S2') if n not in done)
                print('k=%d eps=%+d s=%+d  h=%s  T_s=%s  %s  %s' % (k, eps, s, h, T, status, json.dumps(done)), flush=True)
                out.append((k, eps, s, h, T, done))
    return out

if __name__ == '__main__':
    main()
