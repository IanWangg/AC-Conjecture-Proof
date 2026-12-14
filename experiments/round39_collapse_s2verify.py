#!/usr/bin/env python3
"""Round 39, track collapse: shape 2 for every K >= 3 (research/round-39-collapse.md §4.4, Theorem S2), checks.

Input: results/round39_collapse_s2Tn.txt (Dn^4 (tr C0 - tr C1) modulo the family ideal, written by
experiments/round39_collapse_s2family.sing). Notation: mu = e^{i theta} (x), nu = e^{i phi} (x^K replaced by C).
1. sympy: F(mu, nu) = 2i mu^5 nu^4 G(theta, phi), where
   G = sin(5t - 2p) - 2 sin(3t - 2p) + sin(t + 2p) - sin t + sin(t - 4p).
2. Interval arithmetic (mpmath.iv, outward rounding): on a box containing R = [0, 2pi/9] x [pi/3, 2pi/3] (margin 0.01), every point with
   G = 0 has Dn = 2cos 2t - 2cos 2p != 0 and Tn != 0 (adaptive subdivision; each leaf box excludes 0 from G, or from
   Dn and from Re Tn or Im Tn).
3. Interval arithmetic: g_K(t) = G(t, Kt) is > 0 at t = pi/(3K) and < 0 at t = 2pi/(3K) for K = 3..KSMALL
   (for K >= 12 this follows from |dG/dt| <= 14 and G(0, p) = 4 sin 2p sin^2 p, see the report).
4. Independent numerical check (mpmath, 50 digits) for K = 3..KMAX: the root of g_K in [pi/(3K), 2pi/(3K)], the lift
   b4 = N/Dn, b1 = -mu^2 b4, the relator evaluated letter by letter with x^K = A^K (power of A), and the traces.
5. Second, independent check of part 2 without interval arithmetic: numpy on a grid of cells of side h, with the
   Lipschitz bounds |df/dt| <= sum |c a|, |df/dp| <= sum |c b| (and a 1e-9 relative allowance for rounding).
Usage: python3 experiments/round39_collapse_s2verify.py [KMAX]
"""
import sys
import sympy as sp
from mpmath import mp, iv, mpf, mpc, matrix, eye, mnorm, exp, pi, sin, findroot

mu, mi, nu, ni, t, p = sp.symbols('mu mi nu ni t p')
F = (mu**10*nu**2 - 2*mu**8*nu**2 + mu**6*nu**6 - mu**6*nu**4 + mu**6 - mu**4*nu**8 + mu**4*nu**4 - mu**4*nu**2
     + 2*mu**2*nu**6 - nu**6)
GTERMS = [(1, 5, -2), (-2, 3, -2), (1, 1, 2), (-1, 1, 0), (1, 1, -4)]   # c * sin(a t + b p)


def part1():
    twoiG = sum(c * (mu**a * nu**b - mu**-a * nu**-b) for c, a, b in GTERMS)
    d = sp.expand(F - mu**5 * nu**4 * twoiG)
    print('1. F - 2i mu^5 nu^4 G =', d)
    return d == 0


def load_Tn():
    s = open('results/round39_collapse_s2Tn.txt').read().strip().rstrip(';')
    e = sp.expand(sp.sympify(s, locals={'mu': mu, 'mi': mi, 'nu': nu, 'ni': ni}).subs({mi: 1 / mu, ni: 1 / nu}))
    terms = []
    for term in sp.Add.make_args(e):
        c, mon = term.as_coeff_Mul()
        pw = sp.Poly(mon * mu**20 * nu**20, mu, nu).monoms()
        assert len(pw) == 1
        terms.append((int(c), pw[0][0] - 20, pw[0][1] - 20))
    return terms


def G_iv(T, P):
    return sum(c * iv.sin(a * T + b * P) for c, a, b in GTERMS)


def part2(terms):
    iv.prec = 80
    # R with a margin of 0.01 on the three sides that matter, so rounding of the endpoints cannot lose a point
    th0, th1 = mpf(0), 2 * mp.pi / 9 + mpf('0.01')
    ph0, ph1 = mp.pi / 3 - mpf('0.01'), 2 * mp.pi / 3 + mpf('0.01')
    stack = []
    n0, m0 = 24, 36
    for i in range(n0):
        for j in range(m0):
            stack.append((th0 + (th1 - th0) * i / n0, th0 + (th1 - th0) * (i + 1) / n0,
                          ph0 + (ph1 - ph0) * j / m0, ph0 + (ph1 - ph0) * (j + 1) / m0, 0))
    leaves = {'G': 0, 'T': 0}
    worst_depth = 0
    while stack:
        a, b, c, d, dep = stack.pop()
        T = iv.mpf([a, b]); P = iv.mpf([c, d])
        g = G_iv(T, P)
        if g.a > 0 or g.b < 0:
            leaves['G'] += 1
            continue
        Dn = 2 * iv.cos(2 * T) - 2 * iv.cos(2 * P)
        re = sum(k * iv.cos(x * T + y * P) for k, x, y in terms)
        im = sum(k * iv.sin(x * T + y * P) for k, x, y in terms)
        if (Dn.a > 0 or Dn.b < 0) and (re.a > 0 or re.b < 0 or im.a > 0 or im.b < 0):
            leaves['T'] += 1
            continue
        if dep > 12:
            print('2. FAILED at box', a, b, c, d)
            return False
        worst_depth = max(worst_depth, dep + 1)
        mt, mp_ = (a + b) / 2, (c + d) / 2
        stack += [(a, mt, c, mp_, dep + 1), (mt, b, c, mp_, dep + 1), (a, mt, mp_, d, dep + 1), (mt, b, mp_, d, dep + 1)]
    print(f'2. box R verified: {leaves["G"]} leaf boxes with G != 0, {leaves["T"]} with Dn != 0 and Tn != 0 '
          f'(max subdivision depth {worst_depth})')
    return True


def part3(ksmall=11):
    iv.prec = 80
    ok = True
    for K in range(3, ksmall + 1):
        t1 = iv.pi / (3 * K); t2 = 2 * iv.pi / (3 * K)
        g1 = G_iv(t1, K * t1); g2 = G_iv(t2, K * t2)
        good = g1.a > 0 and g2.b < 0
        ok = ok and good
        print(f'3. K={K}: g_K(pi/3K) in [{mp.nstr(g1.a, 5)}, {mp.nstr(g1.b, 5)}], g_K(2pi/3K) in '
              f'[{mp.nstr(g2.a, 5)}, {mp.nstr(g2.b, 5)}]: {"sign change" if good else "NO"}')
    return ok


def part4(kmax):
    mp.dps = 50
    worst, mind = mpf(0), None
    for K in range(3, kmax + 1):
        g = lambda x: sum(c * sin(a * x + b * K * x) for c, a, b in GTERMS)
        lo, hi = pi / (3 * K), 2 * pi / (3 * K)
        for _ in range(200):
            m = (lo + hi) / 2
            if g(m) > 0: lo = m
            else: hi = m
        th = (lo + hi) / 2
        m_, n_ = exp(mpc(0, 1) * th), exp(mpc(0, 1) * K * th)
        Dn = m_**2 + m_**-2 - n_**2 - n_**-2
        b4 = (m_ / n_ - n_ / m_**3) / Dn; b1 = -m_**2 * b4
        A = matrix([[m_, 0], [0, 1 / m_]]); B = matrix([[b1, 1], [b1 * b4 - 1, b4]])
        AK = A**K
        L = {'x': A, 'X': A**-1, 't': B, 'T': B**-1, 'z': AK, 'Z': AK**-1}
        def ev(w):
            M = eye(2)
            for ch in w: M = M * L[ch]
            return M
        W = ev('zTZxtXTTZxt')
        worst = max(worst, mnorm(W - eye(2), 1))
        dtr = (ev('tXtzzXX')[0, 0] + ev('tXtzzXX')[1, 1]) - (ev('ttztzXtzzXX')[0, 0] + ev('ttztzXtzzXX')[1, 1])
        mind = abs(dtr) if mind is None else min(mind, abs(dtr))
        if K in (3, 4, 6, 12, kmax):
            print(f'4. K={K}: theta/pi = {mp.nstr(th / pi, 10)}, tr C0 - tr C1 = {mp.nstr(dtr, 8)}')
    print(f'4. K = 3..{kmax}: max |W(A,B) - I| = {mp.nstr(worst, 3)}; min |tr C0 - tr C1| = {mp.nstr(mind, 6)}')
    return worst < mpf(10)**-35 and mind > mpf(10)**-6


def part5(terms, h=0.002):
    import numpy as np
    th1, ph0, ph1 = 2 * np.pi / 9 + 0.01, np.pi / 3 - 0.01, 2 * np.pi / 3 + 0.01
    nt, npp = int(np.ceil(th1 / h)), int(np.ceil((ph1 - ph0) / h))
    T = (np.arange(nt) + 0.5) * h
    P = ph0 + (np.arange(npp) + 0.5) * h
    T, P = np.meshgrid(T, P, indexing='ij')
    r = h / 2
    def lip(tt):
        return sum(abs(c * a) for c, a, b in tt) * r + sum(abs(c * b) for c, a, b in tt) * r
    G = sum(c * np.sin(a * T + b * P) for c, a, b in GTERMS)
    okG = np.abs(G) > lip(GTERMS) + 1e-9 * sum(abs(c) for c, a, b in GTERMS)
    Dn = 2 * np.cos(2 * T) - 2 * np.cos(2 * P)
    okD = np.abs(Dn) > 4 * r + 4 * r + 1e-9
    re = sum(k * np.cos(x * T + y * P) for k, x, y in terms)
    im = sum(k * np.sin(x * T + y * P) for k, x, y in terms)
    LT = lip(terms) + 1e-9 * sum(abs(k) for k, x, y in terms)
    okT = (np.abs(re) > LT) | (np.abs(im) > LT)
    good = okG | (okD & okT)
    print(f'5. grid check: {nt}x{npp} cells of side {h}: {int(okG.sum())} with G != 0, '
          f'{int((~okG & okD & okT).sum())} with Dn, Tn != 0, {int((~good).sum())} undecided')
    return bool(good.all())


if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    r1 = part1()
    terms = load_Tn()
    print(f'   Tn has {len(terms)} terms')
    r2 = part2(terms)
    r3 = part3()
    r4 = part4(kmax)
    r5 = part5(terms)
    print('ALL OK' if r1 and r2 and r3 and r4 and r5 else 'FAILED')
