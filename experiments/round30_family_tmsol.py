#!/usr/bin/env python3
"""Round 30, track `family`: EXACT enumeration of all T(m,.) junctions (m >= 3) of torus families,
INCLUDING the lifts of cusp residue classes (the piece missing from experiments/round29_bridges_tmsol.py).

Theory (research/round-29-bridges.md section 2, research/round-30-family.md section 1):
  * Theorem A_m + Lemma W_m: every T(m,.) Gbar-solution w ~ theta(x^n y^m) (|n| >= 3, m >= 3) of a torus
    family V of type (P,Q) with |cbar| = L is Stab0-equivalent to one at a slope u in F with 2 min <= L
    (finitely many (u, n, s), explicit windows), or to one at a cusp slope (1,0), (0,1); at the cusps
    m <= L/2 + 2.
  * Partners are exactly the Stab0-images sigma(w) with chi(sigma w) = +-chi0 (admissible sign);
    R27 Theorem 4.6 (proof uses only v = ab(w), chi and Gamma0') lists the possible mu(sigma) = s^-1 N0^-1 G.
  * Cusp classes (new here).  At u = (1,0) (p = x, q = y, pbar of order o = P) the Gbar-image of
    W(A,s) = x^A y (x^s y)^(m-1) depends only on (A mod o, s mod o).  A class (A0, s0) consists of the
    words with v = ab W = (N, m), N = A + (m-1)s ranging over N0 + oZ (N0 = A0 + (m-1)s0); n = A - s =
    N - m s.  The parabolic alpha_A (y -> y x^P, matrix A) maps the class to itself and shifts N by o*m,
    so the class is the union of the m Stab0-orbits through v_t = (N0 + o t, m), t = 0..m-1 (up to
    conjugacy).  Each v_t is lifted by Theorem 4.6 (v_t is not parallel to a cusp vector when it can
    lift: chi = +-1).  For fixed v_t all words of the class with that v (s = s0 + o j) are equal in
    G_{P,Q} (x^P central) and give the progression of partner types T(m, |n|), n = N_t - m s0 - m o j.
    At u = (0,1) (p = y, q = X, o = Q): v = (-m, N), and the parabolic alpha_B shifts N by -o*m.
  So the printed list is the complete list of T(m >= 3, .) junction slopes of each family at every
  length, written with m < |n| for the slopes in F; at cusps the whole progression is listed.

Independent of the C++ engines: uses only experiments/round28_finiteness_fp.py.
Optional --check: every lift is re-derived by building the automorphism sigma (word in alpha_A, alpha_B,
alpha_S) explicitly, applying it to a concrete word of the class, and checking the Gbar-necklace and chi
of sigma(w) in F2 directly.

Usage: python3 round30_family_tmsol.py FAMFILE [--mmax M] [--widen K] [--check] [--only NAME] [--maxlen N]
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP, basis_for_slope, ab  # noqa: E402

I2 = ((1, 0), (0, 1))


def mat_mul(X, Y):
    return ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]),
            (X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]))


def mat_inv(X):
    d = X[0][0] * X[1][1] - X[0][1] * X[1][0]
    assert d in (1, -1)
    return ((d * X[1][1], -d * X[0][1]), (-d * X[1][0], d * X[0][0]))


def mat_vec(X, v):
    return (X[0][0] * v[0] + X[0][1] * v[1], X[1][0] * v[0] + X[1][1] * v[1])


def normslope(u):
    if u[0] < 0 or (u[0] == 0 and u[1] < 0):
        return (-u[0], -u[1])
    return u


# ---------------------------------------------------------------- Gamma0' reduction (R27 Lemma 4.5(b))
def reduce_to_F(v, P, Q):
    """Returns (G, steps, Gv, atcusp): G in <A,B> with [Gv] in F; steps = list of ('A'|'B', k) applied in
    order (G = M_r ... M_1)."""
    G = I2
    z = v
    steps = []
    for _ in range(100000):
        z1, z2 = z
        if 2 * abs(z1) > P * abs(z2):
            if z2 == 0:
                return G, steps, z, True
            k = round(z1 / (P * z2))
            M = ((1, -P * k), (0, 1))
            steps.append(('A', -k))
        elif 2 * abs(z2) > Q * abs(z1):
            if z1 == 0:
                return G, steps, z, True
            k = round(z2 / (Q * z1))
            M = ((1, 0), (-Q * k, 1))
            steps.append(('B', -k))
        else:
            return G, steps, z, False
        nz = mat_vec(M, z)
        assert max(abs(nz[0]), abs(nz[1])) < max(abs(z1), abs(z2)), (v, z, nz)
        z = nz
        G = mat_mul(M, G)
    raise RuntimeError('no termination')


def lift_candidates(P, Q):
    """R27 Theorem 4.6: N0 in calN, s in calS, as (matrix, automorphism word) pairs.
    Automorphism words are lists of ('A'|'B'|'S', k), applied left to right (first element first)."""
    S = ((1, 0), (0, -1))
    if Q >= 3:
        return [(I2, [])], [(I2, [])]
    Binv = ((1, 0), (-Q, 1))
    tau = ((1, 0), (2, -1))          # tau = S B^-1  (apply B^-1 first, then S)
    betaP = ((1, -P), (0, -1))       # betaP = A S   (apply S first, then A)
    NN = [(I2, []), (S, [('S', 1)]), (tau, [('B', -1), ('S', 1)]), (Binv, [('B', -1)])]
    SS = [(I2, []), (betaP, [('S', 1), ('A', 1)])]
    return NN, SS


# ---------------------------------------------------------------- free-group words and automorphisms
def finv(w):
    return ''.join({'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[c] for c in reversed(w))


def fred(w):
    st = []
    for c in w:
        if st and st[-1] != c and st[-1].lower() == c.lower():
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cycred(w):
    s = fred(w)
    lo, hi = 0, len(s)
    while hi - lo >= 2 and s[lo] != s[hi - 1] and s[lo].lower() == s[hi - 1].lower():
        lo += 1
        hi -= 1
    return s[lo:hi]


def subst(w, X_, Y_):
    Xi, Yi = finv(X_), finv(Y_)
    tab = {'x': X_, 'X': Xi, 'y': Y_, 'Y': Yi}
    return fred(''.join(tab[c] for c in w))


def wpow(w, k):
    return fred((w if k >= 0 else finv(w)) * abs(k))


def apply_aut(word, P, Q, steps):
    """Apply alpha's in order: ('A',k): y -> y x^{kP}; ('B',k): x -> x y^{kQ}; ('S',1): y -> Y."""
    for (t, k) in steps:
        if t == 'A':
            word = subst(word, 'x', 'y' + wpow('x', k * P))
        elif t == 'B':
            word = subst(word, 'x' + wpow('y', k * Q), 'y')
        elif t == 'S':
            word = subst(word, 'x', 'Y')
        else:
            raise ValueError(t)
    return word


def mat_of_steps(P, Q, steps):
    M = I2
    for (t, k) in steps:
        if t == 'A':
            X = ((1, P * k), (0, 1))
        elif t == 'B':
            X = ((1, 0), (Q * k, 1))
        else:
            X = ((1, 0), (0, -1))
        M = mat_mul(X, M)
    return M


def inv_steps(steps):
    return [(t, -k if t != 'S' else 1) for (t, k) in reversed(steps)]


def load_families(fn, only=None):
    fams = []
    for line in open(fn):
        if not line.startswith('FAMILY '):
            continue
        t = line.split()
        lab, P, Q, rep, fr = t[1], int(t[2]), int(t[3]), t[4], t[5]
        if only and lab not in only:
            continue
        fams.append((lab, P, Q, rep, tuple(int(a) for a in fr.split(','))))
    return fams


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('famfile')
    ap.add_argument('--mmax', type=int, default=0)
    ap.add_argument('--widen', type=int, default=1)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--maxlen', type=int, default=4000, help='max word length for --check')
    ap.add_argument('--only', default='')
    args = ap.parse_args()
    K = args.widen
    only = set(args.only.split(',')) if args.only else None
    tot = dict(solF=0, cusp=0, partners=0, checked=0, checkfail=0)
    for (lab, P, Q, rep, fr) in load_families(args.famfile, only):
        G = FP(P, Q)
        _, core = G.cyc(G.word(rep))
        L = len(core)
        ex, ey = ab(rep)
        chi0 = Q * ex - P * ey
        neck = G.necklace(core)
        o = G.order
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

        mmaxF = args.mmax or (L // 2 + 1)
        mmaxC = args.mmax or (L // 2 + 2)
        Phi = ((fr[0], fr[1]), (fr[2], fr[3]))
        print(f'FAMILY {lab} T({Q},{P}) L={L} chi0={chi0} frame={fr} rep={rep if len(rep) <= 200 else "(long)"} '
              f'm=3..{mmaxF} (F), 3..{mmaxC} (cusps)', flush=True)
        NN, SS = lift_candidates(P, Q)

        def lifts_of(v, u, allowed):
            Gm, steps, v0, atcusp = reduce_to_F(v, P, Q)
            if atcusp:
                return []
            out = []
            for (N0m, N0w) in NN:
                for (sm, sw) in SS:
                    M = mat_mul(mat_inv(sm), mat_mul(mat_inv(N0m), Gm))
                    Mv = mat_vec(M, v)
                    chi = Q * Mv[0] - P * Mv[1]
                    if chi in allowed:
                        # automorphism word: steps (G), then N0^-1, then s^-1
                        aw = list(steps) + inv_steps(N0w) + inv_steps(sw)
                        assert mat_of_steps(P, Q, aw) == M, (aw, M)
                        out.append((normslope(mat_vec(M, u)), M, chi, aw))
            return out

        def check_lift(word, aw, M, chi_expected, u):
            """Apply sigma explicitly to a concrete word and check necklace, chi, slope bookkeeping."""
            if len(word) > args.maxlen:
                return None
            w2 = cycred(apply_aut(word, P, Q, aw))
            if len(w2) > 20 * args.maxlen:
                return None
            _, c2 = G.cyc(G.word(w2))
            e2 = ab(w2)
            ok = (len(c2) == L and G.necklace(c2) == neck and Q * e2[0] - P * e2[1] == chi_expected
                  and chi_expected in allowed_chi(c2))
            return ok

        partners = []   # dicts
        # ---------------------------------------------------------------- slopes in F
        Hmax = max(1, (P * L * K) // 4 + 1)
        nF = 0
        for u1 in range(1, Hmax + 1):
            for u2 in range(-Hmax, Hmax + 1):
                if u2 == 0 or math.gcd(u1, abs(u2)) != 1:
                    continue
                a, b = u1, abs(u2)
                if not (2 * b <= Q * a and 2 * a <= P * b):
                    continue
                if 2 * min(a, b) > L * K:
                    continue
                p, q = basis_for_slope(u1, u2)
                gb, qb = G.word(p), G.word(q)
                ell = G.tlen(gb)
                e = G.tlen(qb)
                assert ell == 2 * min(a, b), (u1, u2, ell)
                pa, qa = ab(p), ab(q)
                for m in range(3, mmaxF + 1):
                    nmax = (L // ell + 2) * K
                    for n in range(-nmax, nmax + 1):
                        if abs(n) < 3 or math.gcd(abs(n), m) != 1:
                            continue
                        lam = max(L, ell, (L + abs(n) * ell) / m)
                        smax = (int(math.ceil(max(e + 3 * ell, lam + e + 2 * ell) / ell)) + 2) * K
                        for s in range(-smax, smax + 1):
                            W = G.mul(G.pw(gb, n + s), qb, *([G.mul(G.pw(gb, s), qb)] * (m - 1)))
                            _, wc = G.cyc(W)
                            if len(wc) != L or G.necklace(wc) != neck:
                                continue
                            nF += 1
                            allowed = allowed_chi(wc)
                            N = n + m * s
                            v = (N * pa[0] + m * qa[0], N * pa[1] + m * qa[1])
                            lf = lifts_of(v, (u1, u2), allowed)
                            print(f'  FSOL m={m} u=({u1},{u2}) n={n} s={s} v={v} chi={Q*v[0]-P*v[1]} allowed={allowed} '
                                  f'lifts={[(x[0], x[2]) for x in lf]}')
                            for (Mu, M, chi, aw) in lf:
                                d = dict(m=m, kind='F', src=(u1, u2), n=n, slope=Mu, M=M, chi=chi, prog=None)
                                if args.check:
                                    word = cycred(wpow(p, n + s) + q + (wpow(p, s) + q) * (m - 1))
                                    ck = check_lift(word, aw, M, chi, (u1, u2))
                                    d['check'] = ck
                                    tot['checked'] += ck is not None
                                    tot['checkfail'] += ck is False
                                partners.append(d)
        # ---------------------------------------------------------------- cusp classes and their lifts
        ncusp = 0
        for (u, oo) in (((1, 0), P), ((0, 1), Q)):
            p, q = basis_for_slope(*u)
            gb, qb = G.word(p), G.word(q)
            pa, qa = ab(p), ab(q)
            for m in range(3, mmaxC + 1):
                for A0 in range(oo):
                    for s0 in range(oo):
                        W = G.mul(G.pw(gb, A0), qb, *([G.mul(G.pw(gb, s0), qb)] * (m - 1)))
                        _, wc = G.cyc(W)
                        if len(wc) != L or G.necklace(wc) != neck:
                            continue
                        ncusp += 1
                        allowed = allowed_chi(wc)
                        N0 = A0 + (m - 1) * s0
                        print(f'  CUSP m={m} u={u} A0={A0} s0={s0} (mod {oo}) allowed={allowed}')
                        for t in range(m):
                            Nt = N0 + oo * t
                            v = (Nt * pa[0] + m * qa[0], Nt * pa[1] + m * qa[1])
                            if math.gcd(abs(v[0]), abs(v[1])) != 1:
                                continue
                            lf = lifts_of(v, u, allowed)
                            r = (Nt - m * s0) % (m * oo)
                            reps = sorted({r + (m * oo) * j for j in range(-3, 4)}, key=lambda z: (abs(z), z))
                            reps = [z for z in reps if abs(z) >= 3][:4]
                            for (Mu, M, chi, aw) in lf:
                                print(f'    CUSPLIFT t={t} v={v} -> slope {Mu} chi={chi} M={M} '
                                      f'progression n = {r} mod {m*oo} (e.g. {reps})')
                                d = dict(m=m, kind='cusp', src=u, n=None, slope=Mu, M=M, chi=chi,
                                         prog=(r, m * oo), reps=reps)
                                if args.check:
                                    # concrete member: s = s0 + oo*j, A = Nt - (m-1)s, for the j with smallest word
                                    best = None
                                    for j in range(-2, 3):
                                        s = s0 + oo * j
                                        A = Nt - (m - 1) * s
                                        word = cycred(wpow(p, A) + q + (wpow(p, s) + q) * (m - 1))
                                        if best is None or len(word) < len(best):
                                            best = word
                                    ck = check_lift(best, aw, M, chi, u)
                                    d['check'] = ck
                                    tot['checked'] += ck is not None
                                    tot['checkfail'] += ck is False
                                partners.append(d)
        # ---------------------------------------------------------------- summary
        keys = sorted({(d['m'], d['slope'], d['kind'], d['prog'] if d['prog'] else d['n']) for d in partners},
                      key=lambda z: (z[0], z[1], z[2], str(z[3])))
        for (m, sl, kind, extra) in keys:
            if kind == 'F':
                print(f'  PARTNER m={m} slope {sl} kind=F n={extra} type T({min(m, abs(extra))},{max(m, abs(extra))})')
            else:
                print(f'  PARTNER m={m} slope {sl} kind=cusp progression n = {extra[0]} mod {extra[1]}')
        hs = [max(abs(k[1][0]), abs(k[1][1])) for k in keys]
        nchk = sum(1 for d in partners if d.get('check') is True)
        nbad = sum(1 for d in partners if d.get('check') is False)
        print(f'  summary {lab}: Zbar-solutions m>=3,|n|>=3: {nF} in F, {ncusp} cusp classes; '
              f'partner slopes (m, slope): {len({(k[0], k[1]) for k in keys})}; max slope height {max(hs) if hs else 0}'
              + (f'; lift checks ok {nchk} failed {nbad}' if args.check else ''), flush=True)
        tot['solF'] += nF
        tot['cusp'] += ncusp
        tot['partners'] += len({(k[0], k[1]) for k in keys})
    print(f'TOTAL F-solutions {tot["solF"]} cusp classes {tot["cusp"]} partner slopes {tot["partners"]}'
          + (f' lift checks {tot["checked"]} failures {tot["checkfail"]}' if args.check else ''))


if __name__ == '__main__':
    main()
