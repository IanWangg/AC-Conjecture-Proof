#!/usr/bin/env python3
"""Round 29, track `bridges`: EXACT enumeration of the T(m,.) junctions (m >= 3) of torus families.

Theory (research/round-29-bridges.md, section 2):
  * Theorem A_m (proved there from Round 28's Theorem A): for the image (g, h) of a basis of F(x,y) in
    Zbar = Z/P * Z/Q, |m| >= 2 and |n| >= 3:  ||g^n h^m|| >= (|n| - 2) ||g||.
  * Corollary: every T(m,.) Zbar-solution w ~ theta(x^n y^m) (|n| >= 3) of a torus family V with
    cyclically reduced length L = |cbar| is Stab0-equivalent to one at a cusp slope or at a twist slope
    u = ab(theta(x)) in F = {2/Q <= |u1/u2| <= P/2} with 2*min(|u1|,|u2|) <= L/(|n|-2); hence of height
    <= P*L/4.  At such a slope (g, h) = (pbar, pbar^s qbar) with ||g|| = 2 min(|u1|,|u2|) (R28 Lemma 3.1), so
    3 <= |n| <= L/||g|| + 2, and ||h|| <= Lam := max(L, ||g||, (L + |n| ||g||)/m) (case list of Theorem A_m,
    m >= 3), whence |s| <= S by R28 Lemma 2.5.  Every T(a,b) word, 3 <= a < b, occurs as m = a, n = +-b, and
    b <= L/2 + 2, so m <= L/2 + 1 suffices; at the cusps the syllable count gives m <= L/2 + 2.
  * Partners are exactly the chi-lifts (R27 Theorem 4.6, whose proof uses only v = ab(w), chi and the
    Gamma0' geometry, not the torus type) of these finitely many Zbar-solutions.
So the list printed here is the complete list of T(m >= 3, .) junctions of each family, at every length.

Independent of the C++ engines: uses only experiments/round28_finiteness_fp.py (free-product arithmetic,
Christoffel bases), written in Round 28 as an independent implementation.

Usage: python3 round29_bridges_tmsol.py FAMFILE [--mmax M] [--widen K] [--verbose]
  --widen K : multiply the n- and s-windows by K and the slope bound by K (empirical check of the bounds).
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP, basis_for_slope, ab  # noqa: E402


def mat_mul(X, Y):
    return ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]),
            (X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]))


def mat_inv(X):
    d = X[0][0] * X[1][1] - X[0][1] * X[1][0]
    assert d in (1, -1)
    return ((d * X[1][1], -d * X[0][1]), (-d * X[1][0], d * X[0][0]))


def mat_vec(X, v):
    return (X[0][0] * v[0] + X[0][1] * v[1], X[1][0] * v[0] + X[1][1] * v[1])


I2 = ((1, 0), (0, 1))


def reduce_to_F(v, P, Q):
    """R27 Lemma 4.5(b): G in <A,B> with [G v] in F (or at a cusp).  Returns (G, Gv)."""
    A = lambda k: ((1, P * k), (0, 1))
    B = lambda k: ((1, 0), (Q * k, 1))
    G = I2
    z = v
    for _ in range(100000):
        z1, z2 = z
        if 2 * abs(z1) > P * abs(z2):
            if z2 == 0:
                return G, z, True
            k = round(z1 / (P * z2))
            M = A(-k)
        elif 2 * abs(z2) > Q * abs(z1):
            if z1 == 0:
                return G, z, True
            k = round(z2 / (Q * z1))
            M = B(-k)
        else:
            return G, z, False
        nz = mat_vec(M, z)
        assert max(abs(nz[0]), abs(nz[1])) < max(abs(z1), abs(z2)), (v, z, nz)
        z = nz
        G = mat_mul(M, G)
    raise RuntimeError('no termination')


def lift_candidates(P, Q):
    S = ((1, 0), (0, -1))
    Binv = ((1, 0), (-Q, 1))
    tau = ((1, 0), (2, -1))
    betaP = ((1, -P), (0, -1))
    if Q >= 3:
        return [I2], [I2]
    return [I2, S, tau, Binv], [I2, betaP]


def load_families(fn):
    fams = []
    for line in open(fn):
        if not line.startswith('FAMILY '):
            continue
        t = line.split()
        lab, P, Q, rep, fr = t[1], int(t[2]), int(t[3]), t[4], t[5]
        fams.append((lab, P, Q, rep, tuple(int(a) for a in fr.split(','))))
    return fams


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('famfile')
    ap.add_argument('--mmax', type=int, default=0)
    ap.add_argument('--widen', type=int, default=1)
    ap.add_argument('--verbose', action='store_true')
    args = ap.parse_args()
    K = args.widen
    total_sol = 0
    total_partners = 0
    for (lab, P, Q, rep, fr) in load_families(args.famfile):
        G = FP(P, Q)
        _, core = G.cyc(G.word(rep))
        L = len(core)
        ex, ey = ab(rep)
        chi0 = Q * ex - P * ey
        neck = G.necklace(core)
        o = G.order
        # symmetry -> chi sign needed for a key match (w core equal to sym(c core) up to rotation)
        syms = [(lambda c: c, +1),
                (lambda c: [(f, (-e) % o[f]) for f, e in reversed(c)], -1),
                (lambda c: [(f, (-e) % o[f]) for f, e in c], -1),
                (lambda c: list(reversed(c)), +1)]

        def rotations(c):
            return {tuple(c[i:] + c[:i]) for i in range(max(len(c), 1))}

        sym_rot = [(rotations(fn(core)), sg) for fn, sg in syms]

        def allowed_chi(wcore):
            t = tuple(wcore)
            return sorted({sg * chi0 for R, sg in sym_rot if t in R})

        mmax = args.mmax or (L // 2 + 2)
        print(f'FAMILY {lab} T({Q},{P}) L={L} chi0={chi0} rep={rep} m=3..{mmax}', flush=True)
        sols = []
        nslopes = 0
        ntests = 0
        # ---- slopes in F (up to sign), 2*min <= L (widened by K)
        Hmax = max(1, (P * L * K) // 4 + 1)
        slope_list = []
        for u1 in range(1, Hmax + 1):
            for u2 in range(-Hmax, Hmax + 1):
                if u2 == 0 or math.gcd(u1, abs(u2)) != 1:
                    continue
                a, b = u1, abs(u2)
                # F: 2/Q <= a/b <= P/2   <=>  2b <= Q a  and  2a <= P b
                if not (2 * b <= Q * a and 2 * a <= P * b):
                    continue
                if 2 * min(a, b) > L * K:
                    continue
                slope_list.append((u1, u2, False))
        slope_list += [(1, 0, True), (0, 1, True)]
        for (u1, u2, cusp) in slope_list:
            p, q = basis_for_slope(u1, u2)
            gb, qb = G.word(p), G.word(q)
            ell = G.tlen(gb)
            e = G.tlen(qb)
            nslopes += 1
            if not cusp:
                assert ell == 2 * min(abs(u1), abs(u2)), (u1, u2, ell)
            for m in range(3, mmax + 1):
                if cusp:
                    # elliptic pbar of order o_f: W depends on (n+s) mod ord and s mod ord
                    ordg = o[0] if (u1, u2) == (1, 0) else o[1]
                    pairs = []
                    for A_ in range(ordg):
                        for s in range(ordg):
                            pairs.append((A_ - s, s))   # n = A_ - s (mod ordg); representative
                else:
                    nmax = (L // ell + 2) * K
                    pairs = []
                    for n in range(-nmax, nmax + 1):
                        if abs(n) < 3 or math.gcd(abs(n), m) != 1:
                            continue
                        lam = max(L, ell, (L + abs(n) * ell) / m)
                        smax = int(math.ceil(max(e + 3 * ell, lam + e + 2 * ell) / ell)) + 2
                        smax *= K
                        for s in range(-smax, smax + 1):
                            pairs.append((n, s))
                for (n, s) in pairs:
                    ntests += 1
                    W = G.mul(G.pw(gb, n + s), qb, *([G.mul(G.pw(gb, s), qb)] * (m - 1)))
                    _, wc = G.cyc(W)
                    if len(wc) != L:
                        continue
                    if G.necklace(wc) != neck:
                        continue
                    # Zbar-solution.  Word-level data:
                    if cusp:
                        # residue class; record (n mod ord, s mod ord); lifts handled by the caller (none expected)
                        sols.append(dict(m=m, u=(u1, u2), n=n, s=s, cusp=True, allowed=allowed_chi(wc)))
                        continue
                    word_v = (n + s) * ab(p)[0] + ab(q)[0] + (m - 1) * (s * ab(p)[0] + ab(q)[0]), \
                             (n + s) * ab(p)[1] + ab(q)[1] + (m - 1) * (s * ab(p)[1] + ab(q)[1])
                    sols.append(dict(m=m, u=(u1, u2), n=n, s=s, cusp=False, v=word_v, allowed=allowed_chi(wc)))
        # ---- lifts (R27 Theorem 4.6)
        NN, SS = lift_candidates(P, Q)
        partners = []
        for d in sols:
            if d['cusp']:
                print(f'  CUSP Zbar-solution m={d["m"]} u={d["u"]} n={d["n"]} (mod) s={d["s"]} allowed chi {d["allowed"]}')
                continue
            v = d['v']
            Gm, v0, atcusp = reduce_to_F(v, P, Q)
            assert not atcusp
            lifts = set()
            for N0 in NN:
                for s_ in SS:
                    M = mat_mul(mat_inv(s_), mat_mul(mat_inv(N0), Gm))
                    Mv = mat_vec(M, v)
                    chi = Q * Mv[0] - P * Mv[1]
                    if chi in d['allowed']:
                        Mu = mat_vec(M, d['u'])
                        if Mu[0] < 0 or (Mu[0] == 0 and Mu[1] < 0):
                            Mu = (-Mu[0], -Mu[1])
                        lifts.add((Mu, M))
            d['lifts'] = sorted(lifts)
            if args.verbose or lifts:
                print(f'  Zbar-solution m={d["m"]} u={d["u"]} n={d["n"]} s={d["s"]} v={v} chi={Q*v[0]-P*v[1]} '
                      f'allowed {d["allowed"]} lifts {[(x[0], x[1]) for x in d["lifts"]]}')
            for (Mu, M) in lifts:
                partners.append((d['m'], d['n'], Mu))
        nsol_F = sum(1 for d in sols if not d['cusp'])
        nsol_c = sum(1 for d in sols if d['cusp'])
        print(f'  summary {lab}: slopes {nslopes} (F, 2min<=L*{K}, plus 2 cusps), tests {ntests}, '
              f'Zbar-solutions with |n|>=3, m>=3: {nsol_F} in F, {nsol_c} cusp classes; '
              f'partner slopes (chi-lifts): {len(set(partners))}', flush=True)
        for pt in sorted(set(partners)):
            print(f'  PARTNER m={pt[0]} n={pt[1]} slope {pt[2]}')
        total_sol += nsol_F + nsol_c
        total_partners += len(set(partners))
    print(f'TOTAL Zbar-solutions {total_sol} partner slopes {total_partners}')


if __name__ == '__main__':
    main()
