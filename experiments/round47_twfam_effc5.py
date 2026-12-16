#!/usr/bin/env python3
"""Round 47 twfam: the explicit list of (i)-cosets of c5 (research/round-47-twfam.md, section 3).

(i)-coset of a word w: a coset Sigma psi of the pure stabiliser with rho psi(w) ~ rho(c5)^{+-1} in Gbar = Z/5 * Z/2.
By Lemma W (Round 46) the (i)-cosets of c5 are {Sigma psi alpha : Sigma psi an (i)-coset of w_min}, where alpha is
an automorphism with alpha(c5) ~ w_min = xYXXXYxxx (found here by Whitehead reduction, tracked).  For w_min every
part of the coset space is covered effectively (all (i)-cosets have length 34):
  core      : the 28 core cosets (Round 45 representatives, deduplicated modulo Gamma)
  {1,2}     : all Theorem R orbits with ||Bu||_1 <= 24 (K = 17 + 3 s + 1, s = 2), each with an explicit Lemma G*
              threshold (round47_twfam_xorbit cert12 24): every hit listed
  {2,5/2}   : slices k <= k1* = 2: all orbits with |2m - 5n| <= 24, |n| <= 210 (round47_twfam_xorbit certchi 24 210);
              slices k >= 3: ||W_k(V)|| >= 4(|V| - 2 s(V)) >= 4(|V| - 4) (Lemma N, k >= 2 >= k1(V)), so |V| <= 12;
              all S' with |Phi_S'(eps w_min)| <= 12 enumerated (lengths are non-decreasing along the tree), and the
              k >= 3 with ||W_k|| = 34 found from the exact affine formula;
  spines    : top.R^k (k >= 0): one family per ordering, Lemma G* threshold computed here (Python).
The hits are deduplicated modulo Gamma (exact membership test of Round 45), moved to c5 by mu(alpha), and compared
with Round 45's list (Sigma id, Sigma iota and the two orderings of the funnel edge {16/7, 7/3}).

usage: python3 round47_twfam_effc5.py CERT12_FILE CERTCHI_FILE
       python3 round47_twfam_effc5.py mcheck FILE [FILE ...]
         independent Python re-check of every 'H m n s k len eps M=...' line of the C certificates: rebuilds
         psi_k = (BX(gam_u, dlt_u^s gam_u^k), BY(...)) as words (Stern-Brocot prim_basis of Round 46, not the C code),
         compares mu(psi_k) with M and re-tests the hit; then, for one hit per (i)-coset class, the end-to-end check
         rho(psi_k o alpha)(c5) ~ rho(c5)^{+-1} on c5 itself (Lemma W made concrete).
       python3 round47_twfam_effc5.py gcheck FILE NSAMPLE SEED
         independent Python re-computation of the 'G' certificate lines of the C program for all orbits with hits and
         NSAMPLE random others: cyclic reduction g = t g~ t^-1, Lemma G* thresholds k0-, k0+ (same M search rule),
         slope, direct scan of [-k0-, k0+] and of the affine range where the formula is <= 34, minimum length, hits;
         elliptic orbits: k = 0..9 (rho(gam_u) has order 1, 2 or 5, so the cosets repeat with period dividing 10).
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv, ab
from round46_twfam_gbar import C5, mul, ginv, gpow, rho, evalw, tlen, conj_eq
from round46_twfam_near52 import EPS, subst, eps_word, Wk, blocks, G52, P2, sign_changes
from round45_twfam_funnel import in_gamma, mmul, minv, CORE_WORDS, EPS_AUT

WMIN = 'xYXXXYxxx'
RC5 = rho(cred(C5))
RC5I = ginv(RC5)
TARGET = tlen(RC5)


def is_hit(g):
    return tlen(g) == TARGET and (conj_eq(g, RC5) or conj_eq(g, RC5I))


def matrix(ix, iy):
    a, b = ab(ix), ab(iy)
    return (a[0], b[0], a[1], b[1])


def compose(phi, psi):
    """(phi o psi)(z) = phi(psi(z)); automorphisms as pairs of words (image of x, image of y)"""
    return (red(subst(psi[0], phi[0], phi[1])), red(subst(psi[1], phi[0], phi[1])))


# ------------------------------------------------------------------ Whitehead reduction of c5, tracked
def whitehead_track(w):
    moves = []
    for e1 in (-1, 0, 1):
        for e2 in (-1, 0, 1):
            if e1 == e2 == 0:
                continue
            L1 = {1: 'y', -1: 'Y', 0: ''}
            L2 = {1: 'x', -1: 'X', 0: ''}
            moves.append((red(L1[e1] + 'x' + L1[e2]), 'y'))
            moves.append(('x', red(L2[e1] + 'y' + L2[e2])))
    alpha = ('x', 'y')
    cur = cred(w)
    path = [len(cur)]
    while True:
        best = None
        for nu in moves:
            W = cred(subst(cur, nu[0], nu[1]))
            if len(W) < len(cur) and (best is None or len(W) < len(best[0])):
                best = (W, nu)
        if best is None:
            break
        cur, nu = best
        alpha = compose(nu, alpha)
        path.append(len(cur))
    assert cred(subst(w, alpha[0], alpha[1])) == cur
    return cur, alpha, path


def cyc_equal(a, b):
    return len(a) == len(b) and b in a + a


# ------------------------------------------------------------------ Lemma G* for a family prod g^(alpha + k delta) c
def lemma_gstar(items, g, direction, Mextra=12):
    """items: cyclic list of ('g', alpha, delta) and ('c', element).  Returns (k0, extra, slope) such that for all
    k with direction * k >= k0: ||W_k|| = sum_twisted |alpha + k delta| ||g|| + extra (g cyclically reduced), or None"""
    # merge consecutive g-items and fixed items
    its = []
    for it in items:
        if it[0] == 'g' and its and its[-1][0] == 'g':
            its[-1] = ('g', its[-1][1] + it[1], its[-1][2] + it[2])
        else:
            its.append(it)
    if len(its) > 1 and its[0][0] == 'g' and its[-1][0] == 'g':
        its[0] = ('g', its[0][1] + its[-1][1], its[0][2] + its[-1][2])
        its.pop()
    tw = [i for i, it in enumerate(its) if it[0] == 'g' and it[2] != 0]
    if not tw:
        return None
    ell = len(g)
    n = len(its)
    cons, Ms, extra = [], [], 0
    for j, i in enumerate(tw):
        i2 = tw[(j + 1) % len(tw)]
        c = []
        t = (i + 1) % n
        while t != i2:
            it = its[t]
            c = mul(c, gpow(g, it[1]) if it[0] == 'g' else it[1])
            t = (t + 1) % n
        sl = (1 if its[i][2] > 0 else -1) * direction
        sr = (1 if its[i2][2] > 0 else -1) * direction
        pl, pr = gpow(g, sl), gpow(g, sr)
        ok = False
        for M in range(len(c) // ell + 2, len(c) // ell + Mextra):
            T = mul(gpow(g, sl * M), c, gpow(g, sr * M))
            if len(T) >= 2 * ell and T[:ell] == pl and T[-ell:] == pr:
                ok = True
                break
        if not ok:
            return None
        Ms.append(M)
        extra += len(T) - 2 * M * ell
    k0 = 0
    for j, i in enumerate(tw):
        sj = (1 if its[i][2] > 0 else -1) * direction
        need = Ms[j - 1] + Ms[j] - sj * its[i][1]
        d = abs(its[i][2])
        k0 = max(k0, -(-need // d) if need > 0 else 0)
    slope = sum(abs(its[i][2]) for i in tw) * ell

    def formula(k):
        return sum(abs(its[i][1] + k * its[i][2]) for i in tw) * ell + extra
    return k0, formula, slope


def spine_items(U, k_symbolic=True):
    """W_k = U(g^k p, g): positive x -> g^k p, X -> p^-1 g^-k, y -> g, Y -> g^-1"""
    items = []
    for ch in U:
        if ch == 'x':
            items += [('g', 0, 1), ('c', P2)]
        elif ch == 'X':
            items += [('c', ginv(P2)), ('g', 0, -1)]
        elif ch == 'y':
            items += [('g', 1, 0)]
        else:
            items += [('g', -1, 0)]
    return items


def spine_W(U, k):
    A = mul(gpow(G52, k), P2)
    return evalw(U, A, G52)


# ------------------------------------------------------------------ main
def main():
    f12, fchi = sys.argv[1], sys.argv[2]
    hits = []          # (matrix, source)
    # 0. Whitehead reduction of c5 (tracked)
    wm, alpha, path = whitehead_track(C5)
    print(f"# Whitehead reduction of c5: lengths {path}, end word {wm}, alpha = (x -> {alpha[0]}, y -> {alpha[1]})")
    # bring the end word to w_min = xYXXXYxxx by a signed permutation if necessary
    fix = None
    for e, (ix, iy) in EPS.items():
        if cyc_equal(cred(subst(wm, ix, iy)), WMIN):
            fix = (ix, iy)
            break
    assert fix is not None, 'end word not equivalent to w_min by a signed permutation'
    alpha = compose(fix, alpha)
    assert cyc_equal(cred(subst(C5, alpha[0], alpha[1])), WMIN)
    Malpha = matrix(alpha[0], alpha[1])
    print(f"# alpha(c5) ~ {WMIN} (checked), alpha = (x -> {alpha[0]}, y -> {alpha[1]}), mu(alpha) = {Malpha}")
    # 1. core cosets
    reps = []
    for name, (Lw, Uw) in CORE_WORDS.items():
        for en, (sx, sy) in EPS_AUT.items():
            imgx = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sx]
            imgy = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sy]
            M = matrix(imgx, imgy)
            if any(in_gamma(mmul(M, minv(R)), 5) for R, _ in reps):
                continue
            reps.append((M, (imgx, imgy)))
    ncore = 0
    for M, (ix, iy) in reps:
        g = evalw(WMIN, rho(ix), rho(iy))
        if is_hit(g):
            hits.append((M, 'core'))
            ncore += 1
    print(f"# core: {len(reps)} distinct core cosets, (i)-hits of w_min: {ncore}")
    # 2./3. box orbits (Lemma G* certificates from the C program)
    for fn, tag in ((f12, '{1,2} box'), (fchi, '{2,5/2} box')):
        nh = 0
        summ = ''
        for ln in open(fn):
            if ln.startswith('H '):
                M = tuple(int(x) for x in ln.split('M=')[1].split(','))
                hits.append((M, tag))
                nh += 1
            elif ln.startswith('# cert'):
                summ = ln.strip()
        print(f"# {tag}: {nh} hits read from {os.path.basename(fn)}  [{summ}]")
    # 4. slices k >= 3 of the {2,5/2}-funnel: all S' with |Phi_S'(eps w_min)| <= 12
    MTOP = (2, 5, 1, 2)
    ML, MR = (1, 1, 0, 1), (1, 0, 1, 1)
    nS = nsl = 0
    maxdepth = 0
    for e, (ix, iy) in EPS.items():
        U = eps_word(WMIN, e)
        Meps = matrix(ix, iy)
        stack = [('', U, (1, 0, 0, 1))]
        while stack:
            S, V, MS = stack.pop()
            if len(V) > 12:
                continue
            nS += 1
            maxdepth = max(maxdepth, len(S))
            assert len(S) <= 60, 'S\' enumeration does not terminate'
            assert sign_changes(V) <= 2
            B = blocks(V)
            assert B['k1'] <= 2
            # exact affine from k = 2 (>= k1(V)): length(k) = length(2) + 4 N_long (k - 2)
            l2, l3 = tlen(Wk(V, 2)), tlen(Wk(V, 3))
            assert l3 - l2 == 4 * B['nlong']
            for k in range(3, 3 + max(0, (TARGET - l3) // max(1, 4 * B['nlong'])) + 1):
                g = Wk(V, k)
                assert tlen(g) == l2 + 4 * B['nlong'] * (k - 2)
                if is_hit(g):
                    M = mmul(mmul(mmul(MTOP, tuple(1 if i in (0, 3) else (k if i == 2 else 0) for i in range(4))),
                                  mmul(ML, MS)), Meps)
                    hits.append((M, 'slice k>=3'))
                    nsl += 1
            for c, Mc in (('L', ML), ('R', MR)):
                W = cred(subst(V, 'x', 'yx') if c == 'L' else subst(V, 'yx', 'y'))
                # Phi_{cS}(U) = c(Phi_S(U)): mu(Phi_{cS}) = mu(c) mu(Phi_S)
                stack.append((c + S, W, mmul(Mc, MS)))
    print(f"# slices k >= 3: {nS} pairs (eps, S') with |Phi_S'(eps w_min)| <= 12 (max |S'| = {maxdepth}); hits {nsl}")
    # 5. spines top.R^k, k >= 0
    nsp = 0
    for e, (ix, iy) in EPS.items():
        U = eps_word(WMIN, e)
        Meps = matrix(ix, iy)
        res = lemma_gstar(spine_items(U), G52, 1)
        assert res is not None, 'no Lemma G* certificate for a spine'
        k0, formula, slope = res
        lens = []
        k = 0
        while True:
            g = spine_W(U, k)
            L = tlen(g)
            if k >= k0:
                assert L == formula(k), (e, k, L, formula(k))
            lens.append(L)
            if is_hit(g):
                M = mmul(mmul(MTOP, (1, 0, k, 1)), Meps)
                hits.append((M, 'spine'))
                nsp += 1
            if k >= k0 and formula(k) > TARGET:
                break
            k += 1
        print(f"# spine eps={e}: Lemma G* threshold k0 = {k0}, slope {slope}; lengths k = 0..{k}: {lens}")
    print(f"# spines: hits {nsp}")
    # 6. deduplicate modulo Gamma, move to c5, compare with Round 45
    classes = []
    for M, src in hits:
        for cl in classes:
            if in_gamma(mmul(M, minv(cl[0])), 5):
                cl[1].append(src)
                break
        else:
            classes.append([M, [src]])
    print(f"# w_min: {len(hits)} hits in all, {len(classes)} distinct (i)-cosets modulo Gamma")
    R45 = {'Sigma id': (1, 0, 0, 1), 'Sigma iota': (-1, 0, 0, -1),
           "funnel {16/7,7/3} 'Y,x'": (-7, 16, -3, 7), "funnel {16/7,7/3} 'y,X'": (7, -16, 3, -7)}
    matched = set()
    for M, srcs in classes:
        Mc5 = mmul(M, Malpha)
        name = [nm for nm, R in R45.items() if in_gamma(mmul(Mc5, minv(R)), 5)]
        matched |= set(name)
        # literal check on c5 with an explicit automorphism of matrix Mc5 is not needed: Sigma = mu^-1(Gamma)
        print(f"(i)-coset of w_min M = {M} (found by {sorted(set(srcs))}, {len(srcs)} hits) -> c5 coset "
              f"Gamma {Mc5}: {name[0] if name else 'NEW (not in Round 45 list)'}")
    print(f"# c5: {len(classes)} (i)-cosets; Round 45 cosets matched: {len(matched)}/4"
          f"{'  => the (i)-cosets of c5 are exactly the 4 of Round 45' if len(classes) == 4 and len(matched) == 4 else ''}")


def cmd_mcheck(files):
    from round46_twfam_gbar import prim_basis, inverse_aut, check_inverse
    gam, dlt = prim_basis(ab(WMIN))
    BX, BY = inverse_aut((gam, dlt))
    assert check_inverse((gam, dlt), (BX, BY))
    wm, alpha, _ = whitehead_track(C5)
    for e, (ix, iy) in EPS.items():
        if cyc_equal(cred(subst(wm, ix, iy)), WMIN):
            alpha = compose((ix, iy), alpha)
            break
    assert cyc_equal(cred(subst(C5, alpha[0], alpha[1])), WMIN)
    Malpha = matrix(alpha[0], alpha[1])
    print(f"# mcheck: w_min = {WMIN}, basis (gam, dlt) = ({gam}, {dlt}), beta^-1 = ({BX}, {BY}), mu(alpha) = {Malpha}")
    rows = []
    for fn in files:
        nl = bad = 0
        for ln in open(fn):
            if not ln.startswith('H '):
                continue
            t = ln.split()
            m, n, s, k, L, eps = (int(x) for x in t[1:7])
            M = tuple(int(x) for x in ln.split('M=')[1].split(','))
            gu, du = prim_basis((m, n))
            D = (du if s > 0 else inv(du)) + (gu * k if k >= 0 else inv(gu) * (-k))
            px, py = red(subst(BX, gu, D)), red(subst(BY, gu, D))
            Mp = matrix(px, py)
            g = evalw(WMIN, rho(px), rho(py))
            ok = (Mp == M) and tlen(g) == L and is_hit(g)
            nl += 1
            if not ok:
                bad += 1
                print('MISMATCH', ln.strip(), Mp, tlen(g))
            rows.append((abs(m) + abs(n), m, n, s, k, M, px, py))
        print(f"# {os.path.basename(fn)}: {nl} H lines re-derived in Python, mismatches (matrix, length or hit) {bad}")
    # end-to-end on c5 itself: one representative per class modulo Gamma
    rows.sort()
    reps = []
    for r in rows:
        if not any(in_gamma(mmul(r[5], minv(q[5])), 5) for q in reps):
            reps.append(r)
    for _, m, n, s, k, M, px, py in reps:
        fx, fy = red(subst(alpha[0], px, py)), red(subst(alpha[1], px, py))   # phi = psi_k o alpha
        g = evalw(C5, rho(fx), rho(fy))
        print(f"# class of M = {M} (u = ({m}, {n}), s = {s}, k = {k}): phi = psi_k o alpha has |phi(x)| = {len(fx)}, "
              f"|phi(y)| = {len(fy)}, mu(phi) = {matrix(fx, fy)} = M mu(alpha): {matrix(fx, fy) == mmul(M, Malpha)}; "
              f"||rho phi(c5)|| = {tlen(g)}, ~ rho(c5)^(+-1): {is_hit(g)}; phi = ({fx}, {fy})")


def conj_reduce(g):
    """g = t g~ t^-1 with g~ cyclically reduced; returns (g~, t)"""
    t = []
    while len(g) >= 2 and ((g[0] == 0) == (g[-1] == 0)):
        x = [g[0]]
        g = mul(ginv(x), g, x)
        t = mul(t, x)
    return g, t


def cmd_gcheck(fn, nsample, seed):
    import random
    from round46_twfam_gbar import prim_basis, inverse_aut, check_inverse
    gam, dlt = prim_basis(ab(WMIN))
    BX, BY = inverse_aut((gam, dlt))
    assert check_inverse((gam, dlt), (BX, BY))
    wp = red(subst(WMIN, BX, BY))            # w_min = w'(gam, dlt)
    assert red(subst(wp, gam, dlt)) == red(WMIN)
    rows = [ln.split() for ln in open(fn) if ln.startswith('G ')]
    assert all(r[4] in ('LOX', 'ELL') for r in rows), 'uncertified rows present'
    hitrows = [r for r in rows if int(r[-1]) > 0]
    others = [r for r in rows if int(r[-1]) == 0]
    rnd = random.Random(seed)
    sample = hitrows + rnd.sample(others, min(nsample, len(others)))
    bad = nlox = nell = nk0 = 0
    for r in sample:
        m, n, s = int(r[1]), int(r[2]), int(r[3])
        gu, du = prim_basis((m, n))
        g0, h0 = rho(gu), rho(du)
        if r[4] == 'ELL':
            nell += 1
            ls, nh = [], 0
            for k in range(10):
                W = evalw(wp, g0, mul(gpow(h0, s), gpow(g0, k)))
                ls.append(tlen(W))
                nh += is_hit(W)
            ok = tlen(g0) == 0 and min(ls) == int(r[7]) and nh == int(r[11])
        else:
            nlox += 1
            gt, t = conj_reduce(g0)
            hc = mul(ginv(t), gpow(h0, s), t)
            items = []
            for ch in wp:
                items += {'x': [('g', 1, 0)], 'X': [('g', -1, 0)], 'y': [('c', hc), ('g', 0, 1)],
                          'Y': [('g', 0, -1), ('c', ginv(hc))]}[ch]
            rp, rm = lemma_gstar(items, gt, 1), lemma_gstar(items, gt, -1)
            if rp is None or rm is None:
                print('NOCERT (Python)', ' '.join(r))
                bad += 1
                continue
            k0p, fp, slope = rp
            k0m, fm, _ = rm

            def W(k):
                return evalw(wp, gt, mul(hc, gpow(gt, k)))
            lens, nh = {}, 0
            for k in range(-k0m, k0p + 1):
                lens[k] = tlen(W(k))
            for d, k0, f in ((1, k0p, fp), (-1, k0m, fm)):
                tt = k0
                while True:
                    k = d * tt
                    if tt <= k0 + 1 or f(k) <= TARGET:
                        L = tlen(W(k))
                        if L != f(k):
                            print('FORMULA MISMATCH (Python)', m, n, s, k, L, f(k))
                            bad += 1
                        if f(k) <= TARGET:
                            lens[k] = L
                    if f(k) > TARGET and tt > k0 + 1:
                        break
                    tt += 1
            for k in lens:
                if lens[k] == TARGET and is_hit(W(k)):
                    nh += 1
            ok = (slope == int(r[10]) and min(lens.values()) == int(r[12]) and nh == int(r[14]))
            nk0 += (k0m == int(r[6]) and k0p == int(r[8]))
        if not ok:
            bad += 1
            print('MISMATCH', ' '.join(r))
    print(f"# gcheck {os.path.basename(fn)}: {len(rows)} G lines, re-computed in Python: {len(hitrows)} with hits + "
          f"{len(sample) - len(hitrows)} random others ({nlox} loxodromic, {nell} elliptic); mismatches (slope, minimum "
          f"length, number of hits, formula) {bad}; identical thresholds (k0-, k0+) {nk0}/{nlox}")


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'mcheck':
        cmd_mcheck(sys.argv[2:])
    elif len(sys.argv) > 1 and sys.argv[1] == 'gcheck':
        cmd_gcheck(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    else:
        main()
