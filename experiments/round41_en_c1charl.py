#!/usr/bin/env python3
"""Round 41, track en: C1 types (4,6,8) / (6,4,8) directly in characteristic l (research/round-41-en.md, section 2).

For a prime l not dividing 616 and f = order of l mod 616, F_q (q = l^f) is the residue field of Z[zeta_616] at every prime
P | l.  A fixed primitive 616th root of unity z in F_q and all data D of a Galois orbit O cover all primes P | l of K = Q(zeta_616)
(D^t under z equals D under z^t).  For each D the rigid tuple is built in characteristic l by the same Katz/Dettweiler-Reiter
construction as experiments/round41_en_c1norm.cpp (first valid choice; Levelt pair, MC_{1/lambda}, explicit quotient), the local
data and absolute irreducibility are checked, and the fourth relation of T1 is tested: is g^2 scalar for g = c^-4 a^2?
usage: python3 -B experiments/round41_en_c1charl.py TYPE l a0 a1 a2 a3 c0 c1 c2 c3 [--all] [--norms]
       --norms: also print the orbit products of the 8 invariants (independent check of the CRT norms when l = 1 mod 616)
       (exponents of a representative of the orbit, as printed by round41_en_c1crt.py)
"""
import itertools
import math
import sys

NN = 616


class GF:
    """F_q, q = l^f, elements as tuples of coefficients mod an irreducible monic polynomial of degree f"""

    def __init__(self, l, f):
        self.l, self.f = l, f
        self.mod = self.find_irreducible()
        self.q = l ** f

    def polymulmod(self, a, b):
        l, f = self.l, self.f
        r = [0] * (2 * f - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    r[i + j] = (r[i + j] + x * y) % l
        for k in range(2 * f - 2, f - 1, -1):
            c = r[k]
            if c:
                for i in range(f + 1):
                    r[k - f + i] = (r[k - f + i] - c * self.mod[i]) % l
        return tuple(r[:f])

    def find_irreducible(self):
        l, f = self.l, self.f
        for coeffs in itertools.product(range(l), repeat=f):
            m = list(coeffs) + [1]
            if m[0] == 0:
                continue
            self.mod = m
            # irreducible iff x^(l^f) = x and x^(l^(f/r)) != x for primes r | f  (Rabin's test, with gcd check by brute force order)
            if self.is_irreducible():
                return m
        raise ValueError

    def is_irreducible(self):
        l, f = self.l, self.f
        x = tuple([0, 1] + [0] * (f - 2)) if f > 1 else None
        if f == 1:
            return True

        def frob_pow(e):
            y = x
            for _ in range(e):
                y = self.pow(y, l)
            return y
        if frob_pow(f) != x:
            return False
        for r in [r for r in range(2, f + 1) if f % r == 0 and all(r % s for s in range(2, r))]:
            if frob_pow(f // r) == x:
                return False
            # stronger: gcd(x^(l^(f/r)) - x, mod) = 1; brute force over F_l-roots is not enough in general, so use the
            # order criterion below instead
        # full check: the multiplicative order of x divides l^f - 1 and the subfield test via Frobenius orbit size f
        y, orbit = x, 1
        y = self.pow(y, l)
        while y != x:
            y = self.pow(y, l)
            orbit += 1
        return orbit == f and self.no_factor_check()

    def no_factor_check(self):
        # the Frobenius orbit of x has size f, so x generates F_l[x]/(mod) over F_l as a field only if mod is irreducible;
        # verify by checking that mod has no factor of degree <= f/2 via gcd with x^(l^d) - x
        l, f = self.l, self.f
        x = tuple([0, 1] + [0] * (f - 2))
        y = x
        for d in range(1, f // 2 + 1):
            y = self.pow(y, l)
            h = [(a - b) % l for a, b in zip(y, x)]
            if self.polygcd_deg(h) > 0:
                return False
        return True

    def polygcd_deg(self, h):
        l = self.l
        a = list(self.mod)
        b = list(h)
        while b and b[-1] == 0:
            b.pop()
        while b:
            while a and a[-1] == 0:
                a.pop()
            if len(a) < len(b):
                a, b = b, a
                continue
            inv = pow(b[-1], l - 2, l)
            c = a[-1] * inv % l
            s = len(a) - len(b)
            for i in range(len(b)):
                a[s + i] = (a[s + i] - c * b[i]) % l
            while a and a[-1] == 0:
                a.pop()
            a, b = b, a
        while a and a[-1] == 0:
            a.pop()
        return len(a) - 1

    def one(self):
        return tuple([1] + [0] * (self.f - 1))

    def zero(self):
        return tuple([0] * self.f)

    def add(self, a, b):
        return tuple((x + y) % self.l for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple((x - y) % self.l for x, y in zip(a, b))

    def neg(self, a):
        return tuple((-x) % self.l for x in a)

    def mul(self, a, b):
        return self.polymulmod(a, b)

    def pow(self, a, e):
        r, b = self.one(), a
        while e:
            if e & 1:
                r = self.mul(r, b)
            b = self.mul(b, b)
            e >>= 1
        return r

    def inv(self, a):
        return self.pow(a, self.q - 2)

    def elements_order(self, a, n):
        return self.pow(a, n) == self.one()

    def primitive_root_616(self):
        q = self.q
        assert (q - 1) % NN == 0
        for coeffs in itertools.product(range(self.l), repeat=self.f):
            g = tuple(coeffs)
            if g == self.zero():
                continue
            w = self.pow(g, (q - 1) // NN)
            if all(self.pow(w, NN // r) != self.one() for r in (2, 7, 11)):
                return w
        raise ValueError


def mat_mul(F, A, B):
    n, m, k = len(A), len(B[0]), len(B)
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            s = F.zero()
            for t in range(k):
                if A[i][t] != F.zero() and B[t][j] != F.zero():
                    s = F.add(s, F.mul(A[i][t], B[t][j]))
            row.append(s)
        out.append(row)
    return out


def eye(F, n):
    return [[F.one() if i == j else F.zero() for j in range(n)] for i in range(n)]


def mat_sub(F, A, B):
    return [[F.sub(x, y) for x, y in zip(r, s)] for r, s in zip(A, B)]


def mat_scal(F, A, c):
    return [[F.mul(x, c) for x in r] for r in A]


def rref(F, A):
    A = [list(r) for r in A]
    n, m = len(A), len(A[0])
    piv, r = [], 0
    for col in range(m):
        if r == n:
            break
        sel = next((i for i in range(r, n) if A[i][col] != F.zero()), None)
        if sel is None:
            continue
        A[r], A[sel] = A[sel], A[r]
        iv = F.inv(A[r][col])
        A[r] = [F.mul(x, iv) for x in A[r]]
        for i in range(n):
            if i != r and A[i][col] != F.zero():
                c = A[i][col]
                A[i] = [F.sub(x, F.mul(c, y)) for x, y in zip(A[i], A[r])]
        piv.append(col)
        r += 1
    return A, piv


def rank(F, A):
    return len(rref(F, A)[1])


def kernel(F, A):
    R, piv = rref(F, A)
    m = len(A[0])
    out = []
    for fcol in range(m):
        if fcol in piv:
            continue
        v = [F.zero()] * m
        v[fcol] = F.one()
        for i, pc in enumerate(piv):
            v[pc] = F.neg(R[i][fcol])
        out.append(v)
    return out


def mat_inv(F, A):
    n = len(A)
    M = [list(A[i]) + [F.one() if i == j else F.zero() for j in range(n)] for i in range(n)]
    R, piv = rref(F, M)
    assert piv[:n] == list(range(n))
    return [r[n:] for r in R]


def comp(F, z, roots):
    co = [F.one()]
    for r in roots:
        x = F.pow(z, r % NN)
        nc = [F.zero()] * (len(co) + 1)
        for i, c in enumerate(co):
            nc[i] = F.add(nc[i], c)
            nc[i + 1] = F.sub(nc[i + 1], F.mul(c, x))
        co = nc
    n = len(roots)
    M = [[F.zero()] * n for _ in range(n)]
    for i in range(1, n):
        M[i][i - 1] = F.one()
    for i in range(n):
        M[i][n - 1] = F.neg(co[n - i])
    return M


def choices(typ, a, c):
    out = []
    for sgn in (0, 308):
        for k in range(4):
            if typ == 468:
                ta, tc0 = a[k], c[0]
            else:
                ta, tc0 = a[0], c[k]
            tc = (tc0 + sgn) % NN
            lam = (ta + tc) % NN
            e1 = [(lam + x - ta) % NN for x in a if x != ta]
            e1 += [0] * (3 - len(e1))
            e2 = [(lam + (x + sgn) - tc) % NN for x in c if (x + sgn) % NN != tc]
            e2 += [0] * (3 - len(e2))
            if lam == 0 or any((308 - x) % NN == y for x in e1 for y in e2):
                continue
            out.append((ta, tc0, sgn, lam, e1, e2))
    return out


def build(F, z, ch):
    ta, tc0, sgn, lam, e1, e2 = ch
    pinv = [(308 - x) % NN for x in e1]
    A1 = mat_scal(F, mat_inv(F, comp(F, z, pinv)), F.neg(F.one()))
    A2 = comp(F, z, e2)
    I3, I6 = eye(F, 3), eye(F, 6)
    lp = F.pow(z, (-lam) % NN)
    B1, B2 = eye(F, 6), eye(F, 6)
    A1m, A2m = mat_sub(F, A1, I3), mat_sub(F, A2, I3)
    for i in range(3):
        for j in range(3):
            B1[i][j] = F.mul(lp, A1[i][j])
            B1[i][3 + j] = F.mul(lp, A2m[i][j])
            B2[3 + i][j] = A1m[i][j]
            B2[3 + i][3 + j] = F.mul(lp, A2[i][j])
    W = [v + [F.zero()] * 3 for v in kernel(F, A1m)] + [[F.zero()] * 3 + v for v in kernel(F, A2m)]
    W += kernel(F, mat_sub(F, B1, I6) + mat_sub(F, B2, I6))
    if len(W) != 2 or rank(F, W) != 2:
        return None
    basis = list(W)
    for e in range(6):
        if len(basis) == 6:
            break
        u = [F.zero()] * 6
        u[e] = F.one()
        if rank(F, basis + [u]) == len(basis) + 1:
            basis.append(u)
    Pm = [[basis[q][r] for q in range(6)] for r in range(6)]
    Pi = mat_inv(F, Pm)
    Q1, Q2 = mat_mul(F, Pi, mat_mul(F, B1, Pm)), mat_mul(F, Pi, mat_mul(F, B2, Pm))
    for r in range(2, 6):
        for q in range(2):
            assert Q1[r][q] == F.zero() and Q2[r][q] == F.zero()
    a = [[F.mul(F.pow(z, ta), Q1[2 + r][2 + q]) for q in range(4)] for r in range(4)]
    c = [[F.mul(F.pow(z, tc0), Q2[2 + r][2 + q]) for q in range(4)] for r in range(4)]
    return a, c


def mpow(F, A, e):
    R = eye(F, len(A))
    for _ in range(e):
        R = mat_mul(F, R, A)
    return R


def check_tuple(F, z, a, c, A, C, mu):
    I4 = eye(F, 4)
    s = mat_mul(F, a, c)
    ok = mpow(F, a, 7) == I4 and mat_mul(F, s, s) == I4 and mpow(F, c, 11) == mat_scal(F, I4, F.pow(z, 11 * mu % NN))
    for x in set(A):
        ok = ok and 4 - rank(F, mat_sub(F, a, mat_scal(F, I4, F.pow(z, x)))) == A.count(x)
    for x in set(C):
        ok = ok and 4 - rank(F, mat_sub(F, c, mat_scal(F, I4, F.pow(z, x)))) == C.count(x)
    words, frontier = [I4], [I4]
    for _ in range(6):
        nf = []
        for M in frontier:
            nf += [mat_mul(F, M, a), mat_mul(F, M, c)]
        words += nf
        frontier = nf
    span = [[w[i // 4][i % 4] for i in range(16)] for w in words]
    irr = rank(F, span) == 16
    return ok, irr


def main():
    typ, l = int(sys.argv[1]), int(sys.argv[2])
    rep = list(map(int, sys.argv[3:11]))
    f = next(k for k in range(1, 100) if pow(l, k, NN) == 1)
    F = GF(l, f)
    z = F.primitive_root_616()
    units = [t for t in range(1, NN) if math.gcd(t, NN) == 1]
    orbit = sorted({(tuple(sorted(x * t % NN for x in rep[:4])), tuple(sorted(x * t % NN for x in rep[4:]))) for t in units})
    print(f'type {typ}, l = {l}, f = {f}, q = {F.q}, modulus {F.mod}; orbit size {len(orbit)}')
    hits = nok = nirr = 0
    prods = [F.one()] * 8
    for A, C in orbit:
        A, C = list(A), list(C)
        if typ == 468:  # put the double eigenvalue of c first
            d = next(x for x in C if C.count(x) == 2)
            C = [d, d] + [x for x in C if x != d]
        else:
            d = next(x for x in A if A.count(x) == 2)
            A = [d, d] + [x for x in A if x != d]
        chs = choices(typ, A, C)
        if not chs:
            print('  no valid choice', A, C)
            continue
        res = build(F, z, chs[0])
        if res is None:
            print('  MC failed', A, C)
            continue
        a, c = res
        # c^11 = zeta^(11 m) with m = any c exponent (11th roots contribute 616 j)
        ok, irr = check_tuple(F, z, a, c, A, C, C[0])
        if '--norms' in sys.argv:   # the 8 invariants tr([g^2, X] h), g = c^7 a^2, as in round41_en_c1norm.cpp
            g7 = mat_mul(F, mpow(F, c, 7), mat_mul(F, a, a))
            G2 = mat_mul(F, g7, g7)
            H = [eye(F, 4), a, c, mat_mul(F, a, c)]
            vals = []
            for X in (a, c):
                Cm = mat_sub(F, mat_mul(F, G2, X), mat_mul(F, X, G2))
                for h in H:
                    M = mat_mul(F, Cm, h)
                    t = F.zero()
                    for i in range(4):
                        t = F.add(t, M[i][i])
                    vals.append(t)
            prods = [F.mul(p_, v) for p_, v in zip(prods, vals)]
        cinv = mat_inv(F, c)
        g = mat_mul(F, mpow(F, cinv, 4), mat_mul(F, a, a))
        g2 = mat_mul(F, g, g)
        scalar = all(g2[i][j] == (g2[0][0] if i == j else F.zero()) for i in range(4) for j in range(4))
        if scalar or '--all' in sys.argv:
            print(f'  datum a={A} c={C}: local data ok {ok}, absolutely irreducible {irr}, (c^-4 a^2)^2 scalar: {scalar}')
        hits += scalar
        nok += ok
        nirr += irr
    if '--norms' in sys.argv:
        print('  orbit products of the 8 invariants in F_q:', [p_ for p_ in prods])
    print(f'  data {len(orbit)}, local data verified {nok}, absolutely irreducible {nirr}; data in the orbit with (c^-4 a^2)^2 scalar: {hits}')


if __name__ == '__main__':
    main()
