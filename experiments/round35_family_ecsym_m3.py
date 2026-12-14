#!/usr/bin/env python3
"""Round 35, track family: the T(m >= 3, .) layer of the T(2,2n-1) source family f0 of E(n), uniformly in n.
Derived from experiments/round30_family_ecsym_m3.py (R30 section 4.4) with the engine and key of
experiments/round35_family_ecsym.py (c = n-1, L = 22, key a-exponents c+1,2c,c+1,c+1,c,c+1,c+1,2c,c+1,c,c).
f0 has no cusp classes for any m >= 2 (research/round-35-family.md section 3: at the cusps the Gbar-image has at most
two distinct a-syllable values, while the key has three: -c, -1, c).  The original docstring follows.
"""
"""Round 30, track `family`: uniform-in-c analysis of the T(m,.) layer, m >= 3, for the B_c family of F_c.

Same symbolic engine as round30_family_ecsym.py (exponents affine in (k, c) modulo N = 2c+1, generic region +
special lines + exceptional bound C0), applied to the twisted words of R29 Theorem A_m at slopes in F:
    W = gamma^(n+s) eta (gamma^s eta)^(m-1),   3 <= m <= L/2 + 1 = 6,  |n| >= 3, gcd(|n|, m) = 1,
    |n| <= L/ell + 2,  |s| <= ceil(max(e + 3 ell, lam + e + 2 ell)/ell) + 2,  lam = max(L, ell, (L + |n| ell)/m)
(the windows of experiments/round30_family_tmsol.py; ell = 2 beta, e = translation length of eta).
Cusp classes do not exist for B_c (research/round-30-family.md section 4.1), so if no type matches the key for
c > C0, then B_c has no T(m >= 3, .) junction for any c > C0; c <= C0 is covered by the exact enumerator.
usage: python3 round30_family_ecsym_m3.py
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round35_family_ecsym as E  # noqa: E402

L = E.L


def types_m():
    for beta in range(1, L // 2 + 1):
        rs = [0] if beta == 1 else [r for r in range(1, beta) if math.gcd(r, beta) == 1]
        for r in rs:
            goff = [E.ceil_div(j * r, beta) - E.ceil_div((j - 1) * r, beta) for j in range(1, beta + 1)]
            if beta == 1:
                eoff = None
            else:
                dd = [d for d in range(1, beta) if (r * d + 1) % beta == 0][0]
                e = (1 + r * dd) // beta
                if e == dd:
                    eoff = [1]
                else:
                    eoff = [E.ceil_div(j * e, dd) - E.ceil_div((j - 1) * e, dd) for j in range(1, dd + 1)]
            ell = 2 * beta
            etl = 0 if eoff is None else 2 * len(eoff)
            for m in range(3, L // 2 + 2):
                nmax = L // ell + 2
                for n in range(-nmax, nmax + 1):
                    if abs(n) < 3 or math.gcd(abs(n), m) != 1:
                        continue
                    lam = max(L, ell, (L + abs(n) * ell) / m)
                    smax = int(math.ceil(max(etl + 3 * ell, lam + etl + 2 * ell) / ell)) + 2
                    for s in range(-smax, smax + 1):
                        yield beta, r, goff, eoff, m, n, s


def build_word_m(goff, eoff, m, n, s):
    gam = []
    for o in goff:
        gam += [(0, (1, 0, o)), (1, None)]
    eta = [(0, (0, 0, 1))] if eoff is None else []
    if eoff is not None:
        for o in eoff:
            eta += [(0, (1, 0, o)), (1, None)]

    def inv(w):
        return [(g, None if f is None else E.neg(f)) for g, f in reversed(w)]

    def pw(w, ex):
        return (w if ex >= 0 else inv(w)) * abs(ex)
    W = pw(gam, n + s) + eta
    for _ in range(m - 1):
        W += pw(gam, s) + eta
    return W


def main():
    ntypes = gen_matches = nlines = 0
    cbound = 0
    line_matches = []
    for (beta, r, goff, eoff, m, n, s) in types_m():
        ntypes += 1
        W = build_word_m(goff, eoff, m, n, s)
        G = E.Generic()
        st = E.reduce_cyclic(W, G)
        fr = E.afroms(st)
        mforms = set()
        if fr is not None and len(fr) == len(E.KEY):
            for kv in E.key_variants():
                for f in fr:
                    for g in kv:
                        mforms.add(E.Generic.norm(E.add(f, E.neg(g))))
            if any(E.cyc_equal([E.Generic.norm(f) for f in fr], [E.Generic.norm(g) for g in kv])
                   for kv in E.key_variants()):
                gen_matches += 1
                print('GENERIC MATCH', beta, r, m, n, s)
        cbound = max(cbound, G.maxconst)
        for f in mforms:
            if f[0] == 0 and f != (0, 0, 0):
                cbound = max(cbound, abs(f[2]) + 1)
        lines = E.lines_from(G.special, {f for f in mforms if f[0] != 0})
        shift = 1 if 2 * r > beta else 0
        for (sk, P_, R_) in lines:
            if sk == 0:
                continue
            if sk < 0:
                sk, P_, R_ = -sk, -P_, -R_
            lam = Fraction(P_, sk)
            if lam < 0 or lam > 1:
                cbound = max(cbound, abs(R_) + sk)
                continue
            if lam == 0 and R_ < sk:
                continue
            if lam == 1 and R_ > -sk * shift:
                continue
            g = math.gcd(sk, abs(P_))
            if R_ % g:
                continue
            dmod = sk // g
            for c0 in [c0 for c0 in range(dmod) if (P_ * c0 + R_) % sk == 0]:
                e1 = Fraction(P_ * dmod, sk)
                e0 = Fraction(P_ * c0 + R_, sk)
                assert e1.denominator == 1 and e0.denominator == 1
                e1, e0 = int(e1), int(e0)
                nlines += 1
                Lo = E.Line(dmod, c0, e1, e0)
                st2 = E.reduce_cyclic(W, Lo)
                fr2 = E.afroms(st2)
                cbound = max(cbound, dmod * (Lo.maxexc + 2) + c0)
                if fr2 is None or len(fr2) != len(E.KEY):
                    continue
                n2 = [Lo.norm(f) for f in fr2]
                for kv in E.key_variants():
                    if E.cyc_equal(n2, [Lo.norm(gg) for gg in kv]):
                        line_matches.append((beta, r, m, n, s, dmod, c0, e1, e0))
                for f in fr2:
                    for kv in E.key_variants():
                        for gg in kv:
                            Lo.zero(E.add(f, E.neg(gg)))
                cbound = max(cbound, dmod * (Lo.maxexc + 2) + c0)
    print(f'm>=3 types {ntypes}; generic matches {gen_matches}; special lines examined {nlines}; '
          f'line matches {len(line_matches)}')
    for lm in line_matches:
        print('LINE MATCH beta=%d r=%d m=%d n=%d s=%d c=%d c\'+%d k=%d c\'+%d' % lm)
    print(f'uniform statement valid for c > C0 = {cbound}')


if __name__ == '__main__':
    main()
