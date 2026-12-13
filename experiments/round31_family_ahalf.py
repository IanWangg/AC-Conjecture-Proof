#!/usr/bin/env python3
"""Round 31, track `family`: checks for the uniform A-half of (E_c) and for the absence of F-slope
T(m >= 3) solutions of the A_c family of F_c = (x^4yXy, y^{c+1}xY^cx), c >= 3.

Gbar = <a, b | a^5, b^2>.  key_A(c) = (ab)^{c+2}(a^-1 b)^{c-1}.  A cyclically reduced word is *good* if every
a-syllable has exponent 1 or 4 (= -1) mod 5.  The proof in research/round-31-family.md (Section 2) shows:

  (T2)  for an F-slope u = (alpha, beta) (1 <= alpha/beta <= 5/2) and A > B, A - B odd >= 3, the word
        W = gamma^A eta gamma^B eta is good with >= 2 syllables of each exponent only if u = (1,1); the good
        words at u != (1,1) with >= 3 a-syllables are exactly u = (beta+1, beta), (A,B) = (0,-3), of shape
        (a^-1 b)^{beta-1}(ab)  (one exponent 1).
  (Tm)  for m >= 3, |n| >= 3: W = gamma^{n+s} eta (gamma^s eta)^{m-1} is good only at u = (1,1), and then has
        at most one syllable of exponent 1 or at most one of exponent 4.

This script is a *second check* of those statements on a finite box (it is not the proof), plus:
  * the Christoffel-word facts used in the proof, for every F-slope with 2 <= beta <= BCH;
  * the c-independence of the chi-lifts of the 8 solutions at u = (1, +-1), with R28's chi_lifts code;
  * optionally (--gsol C1,C2,..) the full R28 gsol enumeration of the A_c family at new values of c.

usage: python3 -B experiments/round31_family_ahalf.py [--bch 400] [--b2 60 --r2 20] [--bm 20 --mm 10 --sm 6 --em 12]
                                                       [--cmax 300] [--gsol 41,43]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP, basis_for_slope, christoffel, left_parent, ab  # noqa: E402
import round28_finiteness_gsol as gs  # noqa: E402

G = FP(5, 2)


def arg(name, default):
    a = sys.argv[1:]
    return type(default)(a[a.index(name) + 1]) if name in a else default


def runs(word):
    """x-run lengths of a positive word in x, y."""
    out, k = [], 0
    for ch in word:
        if ch == 'x':
            k += 1
        else:
            if k:
                out.append(k)
            k = 0
    if k:
        out.append(k)
    return out


def fslopes(bmax, bmin=1):
    for beta in range(bmin, bmax + 1):
        for alpha in range(beta, (5 * beta) // 2 + 1):
            if math.gcd(alpha, beta) == 1:
                yield alpha, beta


# ---------------------------------------------------------------- 1. Christoffel facts
def check_christoffel(bch):
    n = 0
    for (al, be) in fslopes(bch, 2):
        p = christoffel(al, be)
        c, d = left_parent(al, be)
        e, f = al - c, be - d
        eta, etap = christoffel(c, d), christoffel(e, f)
        assert p == eta + etap
        assert p[0] == 'x' and p[-1] == 'y' and eta[0] == 'x' and eta[-1] == 'y' and etap[0] == 'x' and etap[-1] == 'y'
        w, w1, w2 = p[1:-1], eta[1:-1], etap[1:-1]
        assert w == w1 + 'yx' + w2 == w2 + 'xy' + w1, (al, be)
        for z in (w, w1, w2):
            assert z == z[::-1]
        for z in (p, eta, etap):
            assert 'yy' not in z                              # isolated y's (alpha >= beta)
        # w2 empty or starts/ends with x (used in case (c1))
        assert w2 == '' or (w2[0] == 'x' and w2[-1] == 'x')
        # case S / case L
        assert len(w1) != len(w2)
        if len(w1) < len(w2):
            assert w2.startswith(w1 + 'y') and w2.endswith('y' + w1)
        else:
            assert w1.startswith(w2 + 'x') and w1.endswith('x' + w2)
        # runs
        R = set(runs(p)) | set(runs(eta)) | set(runs(etap))
        if 2 * al < 4 * be:            # alpha/beta < 2
            assert R <= {1, 2} and 2 in runs(p) and 2 in runs(eta), (al, be)
        else:                          # 2 < alpha/beta <= 5/2
            assert R <= {2, 3}, (al, be)
        # (F1) common prefix of eta' and gamma has length |eta'|-1 ; (F2) common suffix of eta and gamma = |eta|-1
        cp = 0
        while cp < len(etap) and etap[cp] == p[cp]:
            cp += 1
        cs = 0
        while cs < len(eta) and eta[-1 - cs] == p[-1 - cs]:
            cs += 1
        assert cp == len(etap) - 1 and cs == len(eta) - 1, (al, be)
        # first run of p is ceil(alpha/beta); for alpha/beta < 2 both p and eta start with xxy
        k = -(-al // be)
        assert p.startswith('x' * k + 'y'), (al, be)
        if 2 * al < 4 * be:
            assert eta.startswith('xxy'), (al, be)
        # case S: eta is a prefix of eta' and lcs(eta, eta') = |eta|-1;  case L: eta' is a suffix of eta and
        # lcp(eta, eta') = |eta'|-1  (used in the two-front lemma, cases A = 0 and s = 0)
        lcp = 0
        while lcp < min(len(eta), len(etap)) and eta[lcp] == etap[lcp]:
            lcp += 1
        lcs = 0
        while lcs < min(len(eta), len(etap)) and eta[-1 - lcs] == etap[-1 - lcs]:
            lcs += 1
        if len(eta) < len(etap):
            assert etap.startswith(eta) and lcs == len(eta) - 1, (al, be)
        else:
            assert eta.endswith(etap) and lcp == len(etap) - 1, (al, be)
        n += 1
    return n


# ---------------------------------------------------------------- 2./3. good-word classification
def aexps(core):
    return [e for f, e in core if f == 0]


def good(ex):
    return all(e in (1, 4) for e in ex)


def check_T2(bmax, R):
    n = bad = 0
    found = []
    for (al, be) in fslopes(bmax):
        p, q = basis_for_slope(al, be)
        gam, eta = G.word(p), G.word(q)
        pw = {e: G.pw(gam, e) for e in range(-R, R + 1)}
        for A in range(-R, R + 1):
            for B in range(-R, A):
                if (A - B) % 2 == 0 or A - B < 3:
                    continue
                _, core = G.cyc(G.mul(pw[A], eta, pw[B], eta))
                ex = aexps(core)
                n += 1
                if len(ex) < 3 or not good(ex):
                    continue
                ones, fours = ex.count(1), ex.count(4)
                found.append(((al, be), A, B, ones, fours))
                # predictions
                if (al, be) == (1, 1):
                    if A >= 1:
                        ok = (ones, fours) == (A + 1, -B - 1)
                    elif A == 0:
                        ok = (ones, fours) == (1, -B - 1)
                    elif A == -1:
                        ok = (ones, fours) == (0, -B - 1)
                    else:
                        ok = False
                    # exact cyclic shape (ab)^{ones}(a^-1 b)^{fours} for A >= 1
                    if A >= 1:
                        tgt = G.word('xy' * ones + 'Xy' * fours)
                        ok = ok and G.necklace(core) == G.necklace(G.cyc(tgt)[1])
                else:
                    ok = (al == be + 1 and (A, B) == (0, -3) and (ones, fours) == (1, be - 1))
                if not ok:
                    bad += 1
                    print('UNEXPECTED T2', (al, be), A, B, ones, fours)
    return n, bad, found


def check_Tm(bmax, mmax, smax, emax):
    n = bad = 0
    pat = {}
    for (al, be) in fslopes(bmax):
        p, q = basis_for_slope(al, be)
        gam, eta = G.word(p), G.word(q)
        pw = {e: G.pw(gam, e) for e in range(-emax - smax, emax + smax + 1)}
        for m in range(3, mmax + 1):
            for s in range(-smax, smax + 1):
                blk = G.mul(pw[s], eta)
                tail = []
                for _ in range(m - 1):
                    tail = G.mul(tail, blk)
                for e1 in range(-emax, emax + 1):
                    nn = e1 - s
                    if abs(nn) < 3:
                        continue
                    _, core = G.cyc(G.mul(pw[e1], eta, tail))
                    ex = aexps(core)
                    n += 1
                    if len(ex) < 3 or not good(ex):
                        continue
                    ones, fours = ex.count(1), ex.count(4)
                    pat[((al, be), min(ones, fours))] = pat.get(((al, be), min(ones, fours)), 0) + 1
                    if (al, be) != (1, 1) or min(ones, fours) > 1:
                        bad += 1
                        print('UNEXPECTED Tm', (al, be), m, nn, s, ones, fours)
    return n, bad, pat


# ---------------------------------------------------------------- 4. c-independence of the lifts
def sols_c(c):
    """The 8 predicted solutions at u = (1, +-1): (A,B) in {(c+1,-c),(c-2,-c-3)} and swaps."""
    out = []
    for u in ((1, 1), (1, -1)):
        for (A, B) in ((c + 1, -c), (-c, c + 1), (c - 2, -c - 3), (-c - 3, c - 2)):
            out.append((u, A, B))
    return out


def lifts_for_c(c):
    rep = 'xy' * (c + 1) + 'x' + 'YX' * (c - 1) + 'Y'
    cbar = G.word(rep)
    _, ccore = G.cyc(cbar)
    target = G.necklace(ccore)
    ex, ey = ab(rep)
    chi0 = 2 * ex - 5 * ey
    Phi = ((1, -1), (0, 1))
    res = set()
    for (u, A, B) in sols_c(c):
        p, q = basis_for_slope(*u)
        gam, eta = G.word(p), G.word(q)
        _, core = G.cyc(G.mul(G.pw(gam, A), eta, G.pw(gam, B), eta))
        assert len(core) == len(ccore) and G.necklace(core) == target, ('not a solution', c, u, A, B)
        signs = gs.variant_signs(G, core, ccore)
        pa, qa = ab(p), ab(q)
        v = ((A + B) * pa[0] + 2 * qa[0], (A + B) * pa[1] + 2 * qa[1])
        for sg in signs:
            for (pu, Rm) in gs.chi_lifts(5, 2, chi0, (u, A, B, A - B, v), sg, qa):
                Rsrc = gs.mm(gs.mm(Phi, Rm), gs.minv(Phi))
                res.add((u, A + B, sg, pu, Rsrc))
    return chi0, frozenset((u, t, sg, pu, Rs) for (u, t, sg, pu, Rs) in res)


def main():
    bch = arg('--bch', 400)
    nch = check_christoffel(bch)
    print(f'[1] Christoffel facts: {nch} F-slopes with 2 <= beta <= {bch}: OK')

    b2, r2 = arg('--b2', 60), arg('--r2', 20)
    n2, bad2, found2 = check_T2(b2, r2)
    other = sorted(set(f[0] for f in found2 if f[0] != (1, 1)))
    print(f'[2] T(2,.) good-word classification: {n2} words (beta <= {b2}, |A|,|B| <= {r2}); unexpected {bad2}; '
          f'good words at u != (1,1): slopes {other[:3]} ... {other[-2:]} (all (beta+1,beta), (A,B)=(0,-3), one 1)')
    two = [f for f in found2 if min(f[3], f[4]) >= 2]
    assert all(f[0] == (1, 1) and f[1] >= 1 for f in two)
    print(f'    good words with >= 2 ones and >= 2 fours: {len(two)}, all at u=(1,1) with A >= 1 '
          f'(shape (ab)^(A+1)(a^-1 b)^(-B-1))')

    bm, mm_, sm, em = arg('--bm', 20), arg('--mm', 10), arg('--sm', 6), arg('--em', 12)
    nm, badm, pat = check_Tm(bm, mm_, sm, em)
    print(f'[3] T(m>=3,.) good-word classification: {nm} words (beta <= {bm}, 3 <= m <= {mm_}, |s| <= {sm}, '
          f'|n+s| <= {em}); unexpected {badm}; patterns (slope, min(#1,#4)) -> count: {sorted(pat.items())}')

    cmax = arg('--cmax', 300)
    ref = None
    for c in range(3, cmax + 1):
        chi0, L = lifts_for_c(c)
        assert chi0 == 1
        if ref is None:
            ref = L
            print('[4] chi-lifts of the 8 solutions (u, A+B, sign, partner slope, Rsrc) at c = 3:')
            for item in sorted(ref):
                print('     ', item)
        assert L == ref, ('lifts depend on c', c)
    RA, RB = ((1, -3), (0, -1)), ((-1, 0), (-1, 1))
    RARBRA = gs.mm(gs.mm(RA, RB), RA)
    pairs = sorted(set((pu, Rs) for (_, _, _, pu, Rs) in ref))
    assert set(pairs) == {((1, 1), RB), ((4, 1), RARBRA)}, pairs
    print(f'    identical for every c = 3..{cmax}; partner slopes/reflections: (1,1) R_B, (4,1) R_A R_B R_A')

    if '--gsol' in sys.argv:
        for c in [int(z) for z in arg('--gsol', '').split(',')]:
            rep = 'xy' * (c + 1) + 'x' + 'YX' * (c - 1) + 'Y'
            fam = dict(name=f'A{c}', P=5, Q=2, rep=rep, frame='1,-1,0,1', key='')
            r = gs.enumerate_family(fam)
            got = sorted((s[0], s[1], s[2]) for s in r['sols'])
            exp = sorted(sols_c(c))
            print(f'[5] gsol A_{c}: L={r["L"]} tests={r["ntests"]} solutions={len(got)} cusp={len(r["cusp"])} '
                  f'match_prediction={got == exp and not r["cusp"]}')
            assert got == exp and not r['cusp']
    print('ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
