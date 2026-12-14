#!/usr/bin/env python3
"""Round 35, track family: uniform separation lemma for the hub H_k = x^{k+1} y x^{-k} y^{-4} (all k >= 1).

Lemma H (proved in research/round-35-family.md section 2).  In G_k = <x,y | x^{k+1} y x^{-k} y^{-4}> the family
partner s = x y^-1 x y^-6 is not conjugate to t^{+-1} for t in
    t1 = x^k y^-1 x^{1-k} y^-1,   t2 = x^{k+2} y^-1 x^{-k-1} y^-1,   t3 = x^2 y^-5.
Proof: the representation rho_k : x -> X = diag(mu^-2, mu^2), y -> Y = [[p,1],[p*s-1,s]],
    mu^(2k+1) = 1, mu^2 != 1,  tau^2 = tau + 1,  p = tau mu^2/(mu^2-1),  s = -tau/(mu^2-1),
satisfies the relator exactly in SL(2), and with w = mu^2 + mu^-2:
    tr rho(s) = -(tau^2 (w+1)^2 - 2),   tr rho(t1) = tr rho(t2) = tr rho(t3) = -(w^2 - 2).
(More generally eps = +-1, mu^(2k+1) = eps^k, tau^2 = eps*tau + 1, lam = eps*mu^-2, with an overall factor -eps.)

This script
  sym      : sympy verification of the relator (as a polynomial identity in mu, tau modulo mu^(2k+1) = 1 for
             k = 1..KMAX, exact arithmetic in Q(mu,tau)) and of the trace formulas (general eps);
  certs K  : exact SL(2,F_p) certificates for k = 1..K in the format of experiments/round32_conj_sl2check.py
             (SEP W u t p=P X=.. Y=..), obtained by reducing rho_k modulo a prime p = 1 (mod 2k+1), p = +-1 (mod 5);
  num K    : floating-point re-check (independent code path) for k = 1..K, all eps, tau, mu.
Usage: python3 -B experiments/round35_family_hubsep.py sym 12
       python3 -B experiments/round35_family_hubsep.py certs 200 > certificates/round35_family_hubsep_sl2.txt
       python3 -B experiments/round35_family_hubsep.py num 60
"""
import sys


def words(k):
    H = 'x' * (k + 1) + 'y' + 'X' * k + 'YYYY'
    s = 'xYxYYYYYY'
    t1 = 'x' * k + 'Y' + 'X' * (k - 1) + 'Y'
    t2 = 'x' * (k + 2) + 'Y' + 'X' * (k + 1) + 'Y'
    t3 = 'xxYYYYY'
    return H, s, (t1, t2, t3)


def sym(kmax):
    import sympy as sp
    mu, tau, eps = sp.symbols('mu tau eps')
    # (a) relator, exactly, for eps = 1 and each k <= kmax: entries of X^{k+1} Y X^{-k} - Y^4 reduce to 0 modulo
    #     (mu^(2k+1) - 1, tau^2 - tau - 1) after clearing the denominator (mu^2-1)^4.
    ok = True
    for k in range(1, kmax + 1):
        p = tau * mu**2 / (mu**2 - 1)
        s = -tau / (mu**2 - 1)
        Y = sp.Matrix([[p, 1], [p * s - 1, s]])
        X = sp.diag(mu**-2, mu**2)
        lhs = X**(k + 1) * Y * X**(-k)
        rhs = Y**4
        for e in (lhs - rhs):
            num = sp.numer(sp.together(sp.expand(e * (mu**2 - 1)**4 * mu**(4 * k + 8))))
            num = sp.Poly(sp.expand(num), mu, tau)
            r = sp.reduced(num.as_expr(), [mu**(2 * k + 1) - 1, tau**2 - tau - 1], mu, tau)[1]
            if sp.expand(r) != 0:
                ok = False
                print('relator FAILS at k =', k, r)
        detY = sp.simplify(Y.det())
        if detY != 1:
            ok = False
    print('relator identity mod (mu^(2k+1)-1, tau^2-tau-1), k = 1..%d:' % kmax, 'OK' if ok else 'FAIL')
    # (b) trace formulas for general eps (eps^2 = 1, tau^2 = eps tau + 1, Y^5 = -eps I), as rational functions of mu.
    nu = mu**2
    p = tau * nu / (nu - 1)
    s = -tau / (nu - 1)
    Yi = sp.Matrix([[s, -1], [-(p * s - 1), p]])
    D = lambda d: sp.diag(d, 1 / d)
    # X = diag(eps mu^-2, eps mu^2), X^k = diag(mu, mu^-1), X^{1-k} = diag(eps mu^-3, eps mu^3),
    # X^{k+2} = diag(mu^-3, mu^3), X^{-k-1} = diag(eps mu, eps mu^-1), X^2 = diag(mu^-4, mu^4)
    Xd = D(eps / mu**2)
    Y5 = None
    # Y^5 = -eps I: check symbolically
    Y = sp.Matrix([[p, 1], [p * s - 1, s]])
    Y5 = (Y**5).applyfunc(lambda e: sp.simplify(sp.expand(e)))
    Y5r = Y5.applyfunc(lambda e: sp.simplify(sp.reduced(sp.numer(sp.together(e)), [tau**2 - eps * tau - 1, eps**2 - 1], tau, eps)[1]
                                             / sp.denom(sp.together(e))))
    print('Y^5 (reduced mod tau^2 - eps tau - 1, eps^2 - 1) =', Y5r.applyfunc(sp.factor), '(expected -eps I)')
    trs = -eps * (Xd * Yi * Xd * Yi).trace()
    tr1 = (D(mu) * Yi * D(eps / mu**3) * Yi).trace()
    tr2 = (D(mu**-3) * Yi * D(eps * mu) * Yi).trace()
    tr3 = -eps * (D(mu**-4)).trace()
    w = mu**2 + mu**-2
    cs = -eps * (tau**2 * (w + 1)**2 - 2)
    ct = -eps * (w**2 - 2)
    for name, e, c in (('s', trs, cs), ('t1', tr1, ct), ('t2', tr2, ct), ('t3', tr3, ct)):
        d = sp.together(sp.expand(e - c))
        r = sp.reduced(sp.expand(sp.numer(d)), [eps**2 - 1], eps)[1]
        print('tr %s - formula = %s' % (name, sp.simplify(r / sp.denom(d))))


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def sqrt5_mod(p):
    for r in range(p):
        if r * r % p == 5 % p:
            return r
    return None


def prim_root_order(p, m):
    """an element of exact order m in F_p^* (m | p-1)"""
    for g in range(2, p):
        h = pow(g, (p - 1) // m, p)
        if all(pow(h, m // q, p) != 1 for q in range(2, m + 1) if m % q == 0 and is_prime(q)):
            return h
    return None


def matmul(A, B, p):
    return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p,
            (A[2] * B[0] + A[3] * B[2]) % p, (A[2] * B[1] + A[3] * B[3]) % p)


def word(wd, X, Y, p):
    Xi = (X[3], (-X[1]) % p, (-X[2]) % p, X[0])
    Yi = (Y[3], (-Y[1]) % p, (-Y[2]) % p, Y[0])
    M = (1, 0, 0, 1)
    d = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    for ch in wd:
        M = matmul(M, d[ch], p)
    return M


def cert_for_k(k):
    m = 2 * k + 1
    p = m + 1
    while True:
        if is_prime(p) and p > 5 and (p - 1) % m == 0 and p % 5 in (1, 4):
            r5 = sqrt5_mod(p)
            inv2 = pow(2, p - 2, p)
            mu = prim_root_order(p, m)
            for tau in ((1 + r5) * inv2 % p, (1 - r5) * inv2 % p):
                for j in range(1, m):
                    muj = pow(mu, j, p)
                    nu = muj * muj % p
                    if nu == 1:
                        continue
                    di = pow((nu - 1) % p, p - 2, p)
                    P = tau * nu * di % p
                    S = (-tau * di) % p
                    X = (pow(nu, p - 2, p), 0, 0, nu)
                    Y = (P, 1, (P * S - 1) % p, S)
                    H, s, ts = words(k)
                    if word(H, X, Y, p) != (1, 0, 0, 1):
                        raise SystemExit('relator fails k=%d p=%d' % (k, p))
                    trs = sum(word(s, X, Y, p)[i] for i in (0, 3)) % p
                    trt = [sum(word(t, X, Y, p)[i] for i in (0, 3)) % p for t in ts]
                    if all(trs != tt for tt in trt):
                        return p, X, Y, s, ts, H, trs, trt
        p += 1


def certs(K):
    print('# Round 35 track family: SL(2,F_p) separation certificates for the hub H_k = x^{k+1} y x^{-k} y^{-4}, k = 1..%d.' % K)
    print('# Each line: SEP W u t p=P X=.. Y=..  (checker: experiments/round32_conj_sl2check.py).  u = x y^-1 x y^-6 (family partner),')
    print('# t = the Lemma-S partners x^k y^-1 x^{1-k} y^-1, x^{k+2} y^-1 x^{-k-1} y^-1, x^2 y^-5.  rho_k reduced mod p (p = 1 mod 2k+1, p = +-1 mod 5).')
    for k in range(1, K + 1):
        p, X, Y, s, ts, H, trs, trt = cert_for_k(k)
        for t, tt in zip(ts, trt):
            print('SEP %s %s %s p=%d X=%d,%d,%d,%d Y=%d,%d,%d,%d tru=%d trt=%d' % ((H, s, t, p) + X + Y + (trs, tt)))


def num(K):
    import cmath, math
    worst = 0.0
    mind = 1e9
    cnt = 0
    for k in range(1, K + 1):
        H, s, ts = words(k)
        for eps in (1, -1):
            for sg in (1, -1):
                tau = (eps + sg * math.sqrt(5)) / 2
                for j in range(2 * k + 1):
                    mu = cmath.exp(1j * (2 * math.pi * j + (0 if eps**k == 1 else math.pi)) / (2 * k + 1))
                    if abs(mu * mu - 1) < 1e-9:
                        continue
                    lam = eps / mu**2
                    p = tau * mu**2 / (mu**2 - 1)
                    sv = -tau / (mu**2 - 1)
                    import numpy as np
                    X = np.array([[lam, 0], [0, 1 / lam]])
                    Y = np.array([[p, 1], [p * sv - 1, sv]])
                    Xi = np.linalg.inv(X)
                    Yi = np.linalg.inv(Y)
                    def ev(wd):
                        M = np.eye(2, dtype=complex)
                        for ch in wd:
                            M = M @ {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}[ch]
                        return M
                    worst = max(worst, np.abs(ev(H) - np.eye(2)).max())
                    a = np.trace(ev(s))
                    for t in ts:
                        mind = min(mind, abs(a - np.trace(ev(t))))
                    cnt += 1
    print('num: %d representations, max |relator - I| = %.2e, min |tr s - tr t_i| = %.3e' % (cnt, worst, mind))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'sym':
        sym(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    elif mode == 'certs':
        certs(int(sys.argv[2]))
    elif mode == 'num':
        num(int(sys.argv[2]))
