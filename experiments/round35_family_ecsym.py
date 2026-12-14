#!/usr/bin/env python3
"""Round 35, track family: the f0-half of (E_n) uniformly in n -- the T(2,.) Gbar-solutions of the T(2,2n-1) source
family of E(n) = (x^n y x^{1-n} y, W).  Derived from experiments/round30_family_ecsym.py (R30 section 4.2, the
same symbolic method) with only the key changed:  c = n - 1, N = 2c + 1 = 2n - 1, Gbar = Z/N * Z/2, and the key of
the family (experiments/round35_family_efam.py, f0; phiZ(n-1)^-1(W)) is the cyclic word with b-exponents 1 and
a-exponents  [c+1, 2c, c+1, c+1, c, c+1, c+1, 2c, c+1, c, c]  (L = 22), i.e. [-c,-1,-c,-c,c,-c,-c,-1,-c,c,c] mod N.
Its exponents lie in {+-c, +-1}, as for F_c's B-key, so the special-line analysis (lines_from) is unchanged.
Output: generic matches, special lines, the solution families (beta, r, A, B, k(c)), and the bound C0 above which
the uniform statement holds; below it the exact enumeration (round28_finiteness_gsol.py) is used.
The original docstring follows.
"""
"""Round 30, track `family`: a proof, uniform in c, of (E_c) for the B_c-family of F_c = F(4,1,c+1,c).

Statement.  Let N = 2c+1, Gbar = Z/N * Z/2 = <a> * <b>, and key_B = (a^c b)^3 (a b)^2 (Lemma 3.1 of
research/round-29-family.md).  For every c >= C0 (printed), the T(2,.) Gbar-solutions of the B_c family at
slopes in F (R28 Corollary 3.2: these are all of them up to Stab0) are exactly the 4 known ones:
slope (c, +-1) (beta = 1, k = c) with (A, B) in {(4,-1), (-1,4)}; there are no cusp classes.

Method (research/round-30-family.md section 3).  By R28 Corollary 3.2 a Gbar-solution is gamma^A eta gamma^B eta
with gamma = image of the Christoffel word p(u), eta = image of its left Farey parent q, u = (alpha, +-beta),
1 <= alpha/beta <= N/2, 2 beta <= L = 10, n = A - B odd, 3 <= |n| <= L/(2 beta) + 2, |B| <= Bmax(n) (the
window of round28_finiteness_gsol.py, which depends only on L, beta and ||eta||).  Write alpha = k beta + r
(0 <= r < beta).  Then every x-run of p and of q has length k + (offset in {0,1}) with offsets depending only
on (beta, r) (checked: round30 run formula).  So the finitely many "types" (beta, r, A, B) do not depend on c,
and each word is a word in b and a^{k + o}.  We reduce it in Z/N * Z/2 SYMBOLICALLY: exponents of a are affine
forms s_k k + s_c c + s_1, taken modulo N = 2c+1.
  * generic (c, k): a form with s_k != 0 is treated as nonzero mod N; every such test is recorded, and so is
    every comparison of a final exponent with a key exponent (c, 1, -c, -1).  The (c, k) where a recorded form
    vanishes mod N lie on finitely many lines s_k k = P' c + R'.  Off these lines and for c above a bound the
    generic reduction is exact.  (Generic words never match: their exponents have s_c = 0, key exponents
    s_c = 1 after normalisation.)
  * each special line meeting {1 <= k <= c} for infinitely many c is parametrised as c = d c' + c0,
    k = e1 c' + e0, and the word is reduced again with exponents affine in c' modulo N = 2d c' + (2c0+1);
    a normalised nonzero form vanishes for at most one c' (recorded as an exceptional bound).
  * lines with slope outside [0,1] meet the domain only for c below a bound (recorded).
Everything below C0 is covered by the exact enumeration (round28_finiteness_gsol.py) for every c <= C0.

usage: python3 round30_family_ecsym.py [--verbose]
"""
import math
import sys
from fractions import Fraction

L = 22


def ceil_div(a, b):
    return -((-a) // b)


def types():
    """Yield (beta, r, gamma_offsets, eta_offsets or None (eta = a), d', A, B)."""
    for beta in range(1, L // 2 + 1):
        rs = [0] if beta == 1 else [r for r in range(1, beta) if math.gcd(r, beta) == 1]
        for r in rs:
            goff = [ceil_div(j * r, beta) - ceil_div((j - 1) * r, beta) for j in range(1, beta + 1)]
            if beta == 1:
                eoff, dd = None, 0
            else:
                dd = [d for d in range(1, beta) if (r * d + 1) % beta == 0][0]
                e = (1 + r * dd) // beta
                if e == dd:
                    eoff = [1]          # q = x^{k+1} y
                    dd = 1
                else:
                    eoff = [ceil_div(j * e, dd) - ceil_div((j - 1) * e, dd) for j in range(1, dd + 1)]
            ell = 2 * beta
            etl = 0 if eoff is None else 2 * len(eoff)
            nmax = L // ell + 2
            for n in range(-nmax, nmax + 1):
                if n % 2 == 0 or abs(n) < 3:
                    continue
                Mn = max(L, (L + (abs(n) + 2) * ell) // 2)
                bstar = -(-(etl + 3 * ell) // ell)
                bmax = max(bstar, (Mn + etl + 2 * ell) // ell) + 1
                for B in range(-bmax, bmax + 1):
                    yield beta, r, goff, eoff, n + B, B


def add(f, g):
    return (f[0] + g[0], f[1] + g[1], f[2] + g[2])


def neg(f):
    return (-f[0], -f[1], -f[2])


def build_word(goff, eoff, A, B):
    gam = []
    for o in goff:
        gam += [(0, (1, 0, o)), (1, None)]
    eta = [(0, (0, 0, 1))] if eoff is None else []
    if eoff is not None:
        for o in eoff:
            eta += [(0, (1, 0, o)), (1, None)]

    def inv(w):
        return [(g, None if f is None else neg(f)) for g, f in reversed(w)]

    def pw(w, e):
        return (w if e >= 0 else inv(w)) * abs(e)
    return pw(gam, A) + eta + pw(gam, B) + eta


class Generic:
    """Generic (c, k): forms with s_k != 0 are nonzero (recorded)."""
    def __init__(self):
        self.special = set()
        self.maxconst = 0

    @staticmethod
    def norm(f):
        t = f[1] // 2
        return (f[0], f[1] - 2 * t, f[2] - t)

    def zero(self, f):
        g = self.norm(f)
        if g[0] != 0:
            self.special.add(g)
            # a vanishing with |t| beyond the enumerated range needs c <= |s_1| + 1 (see lines_from)
            self.maxconst = max(self.maxconst, abs(g[2]) + 2)
            return False
        self.maxconst = max(self.maxconst, abs(g[2]) + abs(g[1]))
        return g == (0, 0, 0)


class Line:
    """c = d c' + c0, k = e1 c' + e0; N = 2d c' + B0, B0 = 2 c0 + 1."""
    def __init__(self, d, c0, e1, e0):
        self.d, self.c0, self.e1, self.e0 = d, c0, e1, e0
        self.B0 = 2 * c0 + 1
        self.maxexc = 0

    def norm(self, f):
        f1 = f[0] * self.e1 + f[1] * self.d
        f0 = f[0] * self.e0 + f[1] * self.c0 + f[2]
        t = f1 // (2 * self.d)
        return (f1 - 2 * self.d * t, f0 - self.B0 * t)

    def zero(self, f):
        g = self.norm(f)
        if g == (0, 0):
            return True
        # nonzero normalised form: g1 c' + g0 = 0 or = N for at most one c' each
        self.maxexc = max(self.maxexc, abs(g[1]), abs(g[1] - self.B0))
        return False


def reduce_cyclic(word, orc):
    st = []
    for g, f in word:
        if st and st[-1][0] == g:
            if g == 1:
                st.pop()
            else:
                nf = add(st[-1][1], f)
                if orc.zero(nf):
                    st.pop()
                else:
                    st[-1] = (0, nf)
        else:
            st.append((g, f))
    # cyclic
    while len(st) >= 2 and st[0][0] == st[-1][0]:
        if st[0][0] == 1:
            st = st[1:-1]
        else:
            nf = add(st[0][1], st[-1][1])
            if orc.zero(nf):
                st = st[1:-1]
            else:
                st = [(0, nf)] + st[1:-1]
                break
    return st


KEY = [(0, 1, 1), (0, 2, 0), (0, 1, 1), (0, 1, 1), (0, 1, 0), (0, 1, 1), (0, 1, 1), (0, 2, 0), (0, 1, 1), (0, 1, 0), (0, 1, 0)]
# a-exponents c+1, 2c, c+1, c+1, c, c+1, c+1, 2c, c+1, c, c (b-exponents all 1): the f0-key of E(n), c = n-1


def key_variants():
    out = []
    for w in (KEY, list(reversed(KEY))):
        out.append(w)
        out.append([neg(f) for f in w])
    return out


def afroms(st):
    """a-forms in cyclic order if the word alternates a, b with all b's; else None."""
    n = len(st)
    if n % 2:
        return None
    if n and st[0][0] != 0:
        st = st[1:] + st[:1]
    forms = []
    for i, (g, f) in enumerate(st):
        if (i % 2 == 0) != (g == 0):
            return None
        if g == 0:
            forms.append(f)
    return forms


def cyc_equal(a, b):
    if len(a) != len(b):
        return False
    n = len(a)
    return any(all(a[(i + j) % n] == b[j] for j in range(n)) for i in range(n))


def lines_from(special, matchforms):
    """Lines s_k k = P' c + R' (from s_k k + s_1 = t(2c+1) + e, e in {0, +-c, +-1})."""
    out = set()
    for (sk, sc, s1) in special | matchforms:
        assert sc in (0, 1)
        for t in range(-abs(sk) - 3, abs(sk) + 4):
            for (ec, e1) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                # sk k + sc c + s1 = t(2c+1) + ec c + e1
                P_ = 2 * t + ec - sc
                R_ = t + e1 - s1
                out.add((sk, P_, R_))
    return out


def main():
    verbose = '--verbose' in sys.argv
    ntypes = 0
    gen_matches = 0
    cbound = 0             # c below which the argument does not apply (brute force needed)
    line_matches = []
    nlines = 0
    for (beta, r, goff, eoff, A, B) in types():
        ntypes += 1
        W = build_word(goff, eoff, A, B)
        G = Generic()
        st = reduce_cyclic(W, G)
        fr = afroms(st)
        mforms = set()
        if fr is not None and len(fr) == len(KEY):
            for kv in key_variants():
                for f in fr:
                    for g in kv:
                        mforms.add(Generic.norm(add(f, neg(g))))
            if any(cyc_equal([Generic.norm(f) for f in fr], [Generic.norm(g) for g in kv]) for kv in key_variants()):
                gen_matches += 1
                print('GENERIC MATCH', beta, r, A, B)
        # generic validity: forms with s_k = 0 exact once N > maxconst
        cbound = max(cbound, G.maxconst)
        mforms = {f for f in mforms if f[0] != 0} | {f for f in mforms if f[0] == 0 and f != (0, 0, 0)}
        # forms with s_k = 0 that are nonzero: c + s1 or s1, vanish only for small c -> bound
        for f in mforms:
            if f[0] == 0:
                cbound = max(cbound, abs(f[2]) + 1)
        lines = lines_from(G.special, {f for f in mforms if f[0] != 0})
        domain_kmax_shift = 1 if 2 * r > beta else 0       # k <= c - shift
        for (sk, P_, R_) in lines:
            if sk == 0:
                continue
            if sk < 0:
                sk, P_, R_ = -sk, -P_, -R_
            # line k = (P' c + R')/sk; domain 1 <= k <= c - shift, c >= 1
            lam = Fraction(P_, sk)
            if lam < 0 or lam > 1:
                # meets the domain only for bounded c: k >= 1 and k <= c with slope outside [0,1]
                # lam > 1: P' c + R' <= sk c  =>  (P' - sk) c <= -R'  => c <= |R'|
                # lam < 0: P' c + R' >= sk     =>  c <= (R' - sk)/|P'| <= |R'|
                cbound = max(cbound, abs(R_) + sk)
                continue
            if lam == 0 and R_ < sk:      # k = R'/sk < 1
                continue
            if lam == 1 and R_ > -sk * domain_kmax_shift:   # k = c + R'/sk > c - shift
                continue
            g = math.gcd(sk, abs(P_))
            if R_ % g:
                continue
            dmod = sk // g
            sols = [c0 for c0 in range(dmod) if (P_ * c0 + R_) % sk == 0]
            for c0 in sols:
                # c = dmod c' + c0, k = (P' (dmod c' + c0) + R')/sk = (P' dmod / sk) c' + (P' c0 + R')/sk
                e1 = Fraction(P_ * dmod, sk)
                e0 = Fraction(P_ * c0 + R_, sk)
                assert e1.denominator == 1 and e0.denominator == 1
                e1, e0 = int(e1), int(e0)
                nlines += 1
                Lo = Line(dmod, c0, e1, e0)
                st2 = reduce_cyclic(W, Lo)
                fr2 = afroms(st2)
                cbound = max(cbound, dmod * (Lo.maxexc + 2) + c0)
                if fr2 is None or len(fr2) != len(KEY):
                    continue
                n2 = [Lo.norm(f) for f in fr2]
                for kv in key_variants():
                    nk = [Lo.norm(g) for g in kv]
                    # isolated coincidences: differences nonzero but vanishing at one c'
                    if cyc_equal(n2, nk):
                        line_matches.append((beta, r, A, B, dmod, c0, e1, e0))
                        if verbose:
                            print(f'LINE MATCH beta={beta} r={r} A={A} B={B} c={dmod}c\'+{c0} k={e1}c\'+{e0}')
                # exceptional coincidences with the key exponents (differences of forms)
                for f in fr2:
                    for kv in key_variants():
                        for gg in kv:
                            Lo.zero(add(f, neg(gg)))
                cbound = max(cbound, dmod * (Lo.maxexc + 2) + c0)
    # summarise line matches in terms of (c, k)
    print(f'types {ntypes}; generic matches {gen_matches}; special lines examined {nlines}')
    summ = {}
    for (beta, r, A, B, d, c0, e1, e0) in line_matches:
        # express k as function of c: c = d c' + c0 -> c' = (c - c0)/d, k = e1 (c - c0)/d + e0
        kc = (Fraction(e1, d), Fraction(e0) - Fraction(e1 * c0, d))
        summ.setdefault((beta, r, A, B, kc), set()).add((d, c0))
    for (beta, r, A, B, kc), cl in sorted(summ.items(), key=lambda z: str(z)):
        print(f'SOLUTION FAMILY beta={beta} r={r} (A,B)=({A},{B}) k = {kc[0]}*c + {kc[1]} '
              f'for c in residue classes {sorted(cl)}')
    print(f'uniform statement valid for c > C0 = {cbound}')


if __name__ == '__main__':
    main()


