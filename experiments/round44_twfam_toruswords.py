#!/usr/bin/env python3
"""Round 44 twfam: torus-word members of W_t (research/round-44-twfam.md section 1.4).

If a member w of W_t (t = XYYYXyy, P = 5) is a torus word, w ~ alpha(x^p y^q)^{+-1} with alpha in Aut F2 and
gcd(p, q) = 1, then G_w is the torus knot group G_{p,q} = <x, y | x^p y^q> (via alpha^-1), and T ~ t^{+-1} in G_w is
decidable: conjugacy in G_{p,q} is the necklace in Z/p * Z/q plus the central character chi_{p,q} = q e_x - p e_y
(the proof of Lemma K).  Every such w has ab(w) = (-7, -3) up to sign, so alpha maps (p, q) to (-7, -3): alpha lies in
sigma alpha0 with mu(sigma) in Stab(7, 3), i.e. sigma = tau^n or tau^n rho (tau the Dehn twist along the primitive
p0 = xxxyxxyxxy with ab (7, 3), rho a reflection fixing ab p0), up to inner automorphisms.
This script tests, for each torus type (p, q) with 2 <= p < q <= QMAX, gcd 1, and |n| <= N, whether
alpha(x^p y^q) lies in W_t (R38 fullkey: w in C_5 and phi(w) in C_5, phi = (x -> yxx, y -> x)), and for every hit
decides T ~ t^{+-1} in G_w.  Bounded search: a negative answer for |n| <= N is not a proof.
Usage: python3 round44_twfam_toruswords.py QMAX N"""
import sys, os
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ab, mat, ccanon
from round38_twinf_partners import fullkey, KEY
from round36_peak_keys import gbar_necklace

QMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
NN = int(sys.argv[2]) if len(sys.argv) > 2 else 6
PHI = ('yxx', 'x')
T, TT = 'xxxxxyy', 'XYYYXyy'


def compose(a, b):           # a o b
    return (apply(a, b[0]), apply(a, b[1]))


def mmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def lift(M):
    """an automorphism alpha with mu(alpha) = M (columns ab alpha(x), ab alpha(y)), by column Euclid"""
    a, b, c, d = M
    assert abs(a * d - b * c) == 1
    alpha = ('x', 'y')        # we build nu with M * E1 ... Ek = monomial, then alpha = monomial-lift o Ek^-1 ... E1^-1
    ops = []
    m = [a, b, c, d]
    for _ in range(10000):
        c1 = abs(m[0]) + abs(m[2])
        c2 = abs(m[1]) + abs(m[3])
        if c1 == 0 or c2 == 0 or (min(c1, c2) == 1 and (m[0] * m[1] == 0 and m[2] * m[3] == 0)):
            break
        if c1 >= c2:
            # col1 <- col1 - s col2 with s = +-1 chosen to reduce
            best = None
            for s in (1, -1):
                n1 = abs(m[0] - s * m[1]) + abs(m[2] - s * m[3])
                if best is None or n1 < best[0]:
                    best = (n1, s)
            s = best[1]
            m = [m[0] - s * m[1], m[1], m[2] - s * m[3], m[3]]
            ops.append(('1', s))
        else:
            best = None
            for s in (1, -1):
                n2 = abs(m[1] - s * m[0]) + abs(m[3] - s * m[2])
                if best is None or n2 < best[0]:
                    best = (n2, s)
            s = best[1]
            m = [m[0], m[1] - s * m[0], m[2], m[3] - s * m[2]]
            ops.append(('2', s))
    # m is now monomial with entries +-1: m = [[e1,0],[0,e2]] or [[0,e1],[e2,0]]
    if m[1] == 0 and m[2] == 0:
        base = ('x' if m[0] == 1 else 'X', 'y' if m[3] == 1 else 'Y')
    else:
        base = ('y' if m[2] == 1 else 'Y', 'x' if m[1] == 1 else 'X')
    # M = m_final * (Ek^-1 ... E1^-1)^... : M E1 ... Ek = m_final  =>  M = m_final Ek^-1 ... E1^-1
    alpha = base
    for which, s in reversed(ops):
        # E^-1 for col1 <- col1 - s col2 is col1 <- col1 + s col2: nu(x) = x y^s ; for col2 <- col2 - s col1: nu(y) = y x^s
        nu = (('x' + ('y' if s == 1 else 'Y'), 'y') if which == '1' else ('x', 'y' + ('x' if s == 1 else 'X')))
        alpha = compose(alpha, nu)
    assert mat(alpha) == (a, b, c, d), (mat(alpha), M)
    return alpha


def ext_gcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x, y = ext_gcd(b, a % b)
    return (g, y, x - (a // b) * y)


def basis_matrix(v):
    """a det-1 integer matrix with first column v (v primitive)"""
    p, q = v
    g, r, s = ext_gcd(p, q)        # r p + s q = g = +-1
    if g < 0:
        r, s = -r, -s
    # columns (p, q), (-s, r): det = p r + q s = 1
    return (p, -s, q, r)


def minv(m):
    a, b, c, d = m
    det = a * d - b * c
    return (det * d, -det * b, -det * c, det * a)


def necklace_pq(word, p, q):
    st = []
    for ch in word:
        g = 0 if ch in 'xX' else 1
        e = 1 if ch in 'xy' else -1
        m = p if g == 0 else q
        e %= m
        if st and st[-1][0] == g:
            ne = (st[-1][1] + e) % m
            if ne == 0:
                st.pop()
            else:
                st[-1] = (g, ne)
        else:
            st.append((g, e))
    while len(st) >= 2 and st[0][0] == st[-1][0]:
        g = st[0][0]
        m = p if g == 0 else q
        e = (st[0][1] + st[-1][1]) % m
        mid = st[1:-1]
        st = mid + ([(g, e)] if e else [])
    seq = tuple(st)
    if not seq:
        return seq
    return min(seq[i:] + seq[:i] for i in range(len(seq)))


def conj_in_Gpq(u, v, p, q):
    """u ~ v in <x, y | x^p y^q>: necklace in Z/p * Z/q and chi = q e_x - p e_y (Lemma K argument)"""
    au, av = ab(u), ab(v)
    chi = lambda t: q * t[0] - p * t[1]
    return necklace_pq(u, p, q) == necklace_pq(v, p, q) and chi(au) == chi(av)


def main():
    print(f'# python3 experiments/round44_twfam_toruswords.py {QMAX} {NN}')
    p0, q0 = 'xxxyxxyxxy', 'xxy'
    beta = (p0, q0)
    binv = lift(minv(mat(beta)))
    tau = compose(beta, compose(('x', 'yx'), binv))        # Dehn twist along p0 (up to an inner automorphism)
    rho = compose(beta, compose(('x', 'Y'), binv))         # reflection fixing ab p0
    assert mat(tau) == mmul(mmul(mat(beta), (1, 1, 0, 1)), minv(mat(beta)))
    target = (-7, -3)
    hits = []
    ntest = 0
    lens = {}
    for q in range(3, QMAX + 1):
        for p in range(2, q):
            if gcd(p, q) != 1:
                continue
            v = 'x' * p + 'y' * q
            M0 = mmul(basis_matrix(target), minv(basis_matrix((p, q))))
            a0 = lift(M0)
            assert ab(apply(a0, v)) == target
            for variant, pre in (('', ('x', 'y')), ('rho ', rho)):
                alpha = compose(pre, a0)
                # alpha_n = tau^n o alpha for n = 0..NN and n = 0..-NN
                for sgn in (1, -1):
                    step = tau if sgn == 1 else lift(minv(mat(tau)))
                    cur = alpha
                    for n in range(0, NN + 1):
                        if n > 0:
                            cur = compose(step, cur)
                            cur = (red(cur[0]), red(cur[1]))
                        if sgn == -1 and n == 0:
                            continue
                        w = cred(apply(cur, v))
                        ntest += 1
                        lens[(p, q, variant, sgn * n)] = len(gbar_necklace(5, w))
                        inC = fullkey(5, w) == KEY[5]
                        inW = inC and fullkey(5, cred(apply(PHI, w))) == KEY[5]
                        if inC:
                            # decide T ~ t^{+-1} in G_w = alpha(G_{p,q}): pull back by alpha^-1
                            ainv = lift(minv(mat(cur)))
                            Tb, tb = cred(apply(ainv, T)), cred(apply(ainv, TT))
                            conj = conj_in_Gpq(Tb, tb, p, q) or conj_in_Gpq(Tb, inv(tb), p, q)
                            hits.append((p, q, variant, sgn * n, len(w), inW, conj, w))
    print(f'tested {ntest} torus words alpha(x^p y^q), 2 <= p < q <= {QMAX}, |n| <= {NN} (twist family along p0, '
          f'with and without the reflection)')
    print(f'words in C_5: {len(hits)}; in W_t (also phi(w) in C_5): {sum(1 for h in hits if h[5])}')
    print('number of b-syllables of rho0(w) (17 is needed for C_5), n = -N..N:')
    for q in range(3, QMAX + 1):
        for p in range(2, q):
            if gcd(p, q) != 1:
                continue
            for var in ('', 'rho '):
                seq = [lens[(p, q, var, n)] for n in range(-NN, NN + 1)]
                print(f'  T({p},{q}) {var:4s}: {seq}  (n with 17: {[n for n in range(-NN, NN + 1) if lens[(p, q, var, n)] == 17]})')
    for (p, q, var, n, L, inW, conj, w) in hits:
        print(f'  type T({p},{q}) {var}n={n}: |w| = {L}, in W_t: {inW}, T ~ t^+-1 in G_w: {conj}; w = {w[:200]}')


if __name__ == '__main__':
    main()
