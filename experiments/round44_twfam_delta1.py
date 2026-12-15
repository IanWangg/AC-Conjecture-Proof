#!/usr/bin/env python3
"""Round 44 twfam: an explicit member of W_t with Alexander polynomial 1 (research/round-44-twfam.md section 3.2).

Theorem M (section 3.2).  For a member w0 and a in <<T>>, b in <<t>>, w0 h[a, b]h^-1 is a member (W_t is a union of
(N1 cap N2)-cosets, R41 Lean mem_W_mul).  With f = (3, -7) and D(w) = d_x(w)(s - 1)/(s^7 - 1) (exact for f(w) = 0;
the Alexander polynomial up to units), the insertion changes D by s^{f(h)} (s - 1) c(a, b)/(s^7 - 1), where
c(a, b) = (1 - s^{f(b)}) d_x a + (s^{f(a)} - 1) d_x b.  For (a, b) = (T, t) and (T, x t X) the quotients
Q1 = c/(s^7 - 1), Q2 have resultant +-1, so u Q1 + v Q2 = s^m with integer u, v.  Hence every D with D(1) = D(w0)(1)
is reached; this script builds the member with D = D(w0)(1) = +-1 explicitly from the 344-member and checks:
  * D(w') computed directly by Fox calculus from the word w' is the constant +-1;
  * w' in C_5 and phi(w') in C_5 by R38's Lemma K key (so w' is a member, independently of mem_W_mul);
  * Brown's criterion fails for w' (as it must: a fibred one-relator group with Delta = 1 is Z, and no member is
    primitive, R43 Lemma P).
Usage: python3 round44_twfam_delta1.py"""
import sys, os, hashlib
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import cred, apply
from round38_twinf_partners import fullkey, KEY

HERE = os.path.dirname(os.path.abspath(__file__))
s = sp.symbols('s')
FX, FY = 3, -7
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
T, t = 'xxxxxyy', 'XYYYXyy'
PHI = ('yxx', 'x')


def red(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def winv(w):
    return ''.join(INV[c] for c in reversed(w))


def fval(w):
    return sum({'x': FX, 'X': -FX, 'y': FY, 'Y': -FY}[c] for c in w)


def fox_x(w):
    d = {}
    h = 0
    for c in w:
        if c == 'x':
            d[h] = d.get(h, 0) + 1
        elif c == 'X':
            d[h - FX] = d.get(h - FX, 0) - 1
        h += {'x': FX, 'X': -FX, 'y': FY, 'Y': -FY}[c]
    return {e: c for e, c in d.items() if c}


def lp_poly(d):
    """Laurent dict -> (lo, Poly) with d = s^lo * Poly"""
    if not d:
        return 0, sp.Poly(0, s)
    lo = min(d)
    return lo, sp.Poly(sum(c * s ** (e - lo) for e, c in d.items()), s)


def poly_lp(lo, P):
    out = {}
    for (k,), c in P.terms():
        out[k + lo] = int(c)
    return out


def D_of(w):
    lo, P = lp_poly(fox_x(w))
    q, r = sp.div(P * sp.Poly(s - 1, s), sp.Poly(s ** 7 - 1, s))
    assert r.is_zero
    return poly_lp(lo, q)


def comm(a, b):
    return a + b + winv(a) + winv(b)


def c_ab(a, b):
    fa, fb = fval(a), fval(b)
    da, db = fox_x(a), fox_x(b)
    out = {}
    for e, c in da.items():
        out[e] = out.get(e, 0) + c
        out[e + fb] = out.get(e + fb, 0) - c
    for e, c in db.items():
        out[e + fa] = out.get(e + fa, 0) + c
        out[e] = out.get(e, 0) - c
    return {e: c for e, c in out.items() if c}


def bezout(P1, P2):
    """integer u, v with u P1 + v P2 = 1 (requires Res(P1, P2) = +-1), via the Sylvester system"""
    n1, n2 = P1.degree(), P2.degree()
    N = n1 + n2
    c1 = list(reversed(P1.all_coeffs()))
    c2 = list(reversed(P2.all_coeffs()))
    M = sp.zeros(N, N)
    for j in range(n2):          # u has degree < n2
        for i, c in enumerate(c1):
            M[i + j, j] = c
    for j in range(n1):          # v has degree < n1
        for i, c in enumerate(c2):
            M[i + j, n2 + j] = c
    rhs = sp.zeros(N, 1)
    rhs[0, 0] = 1
    det = M.det()
    assert abs(det) == 1, det
    sol = M.LUsolve(rhs)
    assert all(x.is_integer for x in sol)
    u = sp.Poly(sum(int(sol[j]) * s ** j for j in range(n2)), s)
    v = sp.Poly(sum(int(sol[n2 + j]) * s ** j for j in range(n1)), s)
    assert (u * P1 + v * P2 - 1).is_zero
    return u, v, det


def main():
    print('# python3 experiments/round44_twfam_delta1.py')
    lines = [ln.strip() for ln in open(os.path.join(HERE, '..', 'results', 'round41_twfam_short.txt'))
             if ln.strip() and not ln.startswith('#')]
    w0 = cred(lines[0])
    assert fval(w0) == 0
    D0 = D_of(w0)
    eps0 = sum(D0.values())
    print(f'w0 = the 344-member; D(w0) has {len(D0)} terms, D(w0)(1) = {eps0}')
    pairs = [(T, t), (T, red('x' + t + 'X'))]
    Q = []
    for a, b in pairs:
        lo, P = lp_poly(c_ab(a, b))
        q, r = sp.div(P, sp.Poly(s ** 7 - 1, s))
        assert r.is_zero
        Q.append((lo, q))
        print(f'  c({a}, {b})/(s^7 - 1) = s^{lo} * ({q.as_expr()})')
    (lo1, P1), (lo2, P2) = Q
    u, v, det = bezout(P1, P2)
    print(f'Sylvester determinant (resultant) = {det}; u, v of degrees {u.degree()}, {v.degree()}')
    # r0 = (D0 - eps0)/(s - 1), Laurent
    # work with D0 - eps0 as a Laurent dict
    Dm = dict(D0)
    Dm[0] = Dm.get(0, 0) - eps0
    Dm = {e: c for e, c in Dm.items() if c}
    loR, PR = lp_poly(Dm)
    r0p, rem = sp.div(PR, sp.Poly(s - 1, s))
    assert rem.is_zero
    # A1 = -r0 u s^-lo1, A2 = -r0 v s^-lo2  (Laurent: r0 = s^loR r0p)
    A1 = poly_lp(loR - lo1, -r0p * u)
    A2 = poly_lp(loR - lo2, -r0p * v)
    nins = sum(abs(c) for c in A1.values()) + sum(abs(c) for c in A2.values())
    print(f'insertions: {nins} (max |coefficient| {max(map(abs, list(A1.values()) + list(A2.values())))})')
    parts = [w0]
    for (a, b), A in zip(pairs, (A1, A2)):
        cm = comm(a, b)
        cmi = winv(cm)
        for k, alpha in sorted(A.items()):
            h = ('x' * (5 * k) + 'y' * (2 * k)) if k >= 0 else ('X' * (-5 * k) + 'Y' * (-2 * k))
            assert fval(h) == k
            piece = h + (cm if alpha > 0 else cmi) + winv(h)
            parts.append(piece * abs(alpha))
    w1 = red(''.join(parts))
    w1 = cred(w1)
    D1 = D_of(w1)
    print(f"w' : |w'| = {len(w1)} after free and cyclic reduction; sha256 = {hashlib.sha256(w1.encode()).hexdigest()}")
    print(f"D(w') computed from the word by Fox calculus: {D1}  (constant: {set(D1) <= {0}})")
    inC = fullkey(5, w1) == KEY[5]
    inC2 = fullkey(5, cred(apply(PHI, w1))) == KEY[5]
    print(f"w' in C_5: {inC}; phi(w') in C_5: {inC2}  (Lemma K keys, R38 fullkey)")
    hs = []
    h = 0
    for c in w1:
        hs.append(h)
        h += {'x': FX, 'X': -FX, 'y': FY, 'Y': -FY}[c]
    brown = hs.count(max(hs)) == 1 and hs.count(min(hs)) == 1
    print(f"Brown's criterion for w': {brown} (max height attained {hs.count(max(hs))} times, min {hs.count(min(hs))} times)")
    ok = set(D1) <= {0} and abs(D1.get(0, 0)) == 1 and inC and inC2 and not brown
    print('RESULT:', 'member with Alexander polynomial 1 constructed and verified' if ok else 'FAILED')


if __name__ == '__main__':
    main()
