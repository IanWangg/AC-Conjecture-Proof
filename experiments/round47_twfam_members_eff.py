#!/usr/bin/env python3
"""Round 47 twfam: the effective part for the members (research/round-47-twfam.md, section 3.4).

For a member w (m344, m504) this lists explicitly the (i)-cosets (rho psi(w) ~ rho(c5)^{+-1}) found
  * on the 28 core cosets (direct evaluation),
  * on the spines top.R^k (k >= 0) of the {2,5/2}-funnel (8 orderings; Lemma G* threshold, then exact affine formula),
  * in the W_0-hit orbits of the {1,2} box and of the slice-0 box: every such orbit (both s) certified by Lemma G*
    (round47_twfam_xorbit certlist), all hits read from the certificates,
and deduplicates them modulo Gamma.  The slices k >= 1 have none (Proposition A + Lemma N').  NOT covered: orbits of
the two boxes whose base point W_0 is not a hit (they can carry hits at k != 0); so this is a list of the (i)-cosets
found, not a proof that there are no others.

usage: python3 round47_twfam_members_eff.py TAG CERTLIST_FILE [CERTLIST_FILE ...]
       python3 round47_twfam_members_eff.py mcheck TAG CERTLIST_FILE [...]   (Python re-derivation of the matrices M of
       all 'H' lines from (m, n, s, k): mu(psi_k) with psi_k = (BX(gam_u, dlt_u^s gam_u^k), BY(...)), R46 prim_basis)
       python3 round47_twfam_members_eff.py ellrows BOX K NMAX   (rows 'O m n 1' for every half-plane primitive u of the
       box with rho(gam_u) elliptic; BOX = chi: |2m - 5n| <= K, 0 <= n <= NMAX; BOX = 12: |2n - m| + |m - n| <= K;
       feed them to 'xorbit certlist', which scans k = 0..9 for both s on elliptic orbits)
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import inv, cred
from round46_twfam_gbar import rho, evalw, tlen
from round46_twfam_near52 import EPS, eps_word, G52
from round46_twfam_orbitdrv import word
from round45_twfam_funnel import in_gamma, mmul, minv, CORE_WORDS, EPS_AUT
from round47_twfam_effc5 import is_hit, matrix, lemma_gstar, spine_items, spine_W, TARGET


def main():
    tag, files = sys.argv[1], sys.argv[2:]
    w = cred(word(tag))
    hits = []
    # core
    reps = []
    for name, (Lw, Uw) in CORE_WORDS.items():
        for en, (sx, sy) in EPS_AUT.items():
            imgx = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sx]
            imgy = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sy]
            M = matrix(imgx, imgy)
            if any(in_gamma(mmul(M, minv(R)), 5) for R, _ in reps):
                continue
            reps.append((M, (imgx, imgy)))
    nc = 0
    for M, (ix, iy) in reps:
        g = evalw(w, rho(ix), rho(iy))
        if is_hit(g):
            hits.append((M, 'core'))
            nc += 1
    print(f"# {tag}: |w| = {len(w)}; core: {len(reps)} cosets, (i)-hits {nc}")
    # spines
    MTOP = (2, 5, 1, 2)
    ns = 0
    for e, (ix, iy) in EPS.items():
        U = eps_word(w, e)
        Meps = matrix(ix, iy)
        res = lemma_gstar(spine_items(U), G52, 1)
        assert res is not None, 'no Lemma G* certificate for a spine'
        k0, formula, slope = res
        lens, k = [], 0
        while True:
            g = spine_W(U, k)
            L = tlen(g)
            if k >= k0:
                assert L == formula(k), (e, k, L, formula(k))
            lens.append(L)
            if is_hit(g):
                hits.append((mmul(mmul(MTOP, (1, 0, k, 1)), Meps), 'spine'))
                ns += 1
            if k >= k0 and formula(k) > TARGET:
                break
            k += 1
        print(f"# {tag} spine eps={e}: Lemma G* threshold k0 = {k0}, slope {slope}, lengths k = 0..{k}: "
              f"{lens[:4]}{' ...' if len(lens) > 4 else ''} (min {min(lens)})")
    print(f"# {tag} spines: (i)-hits {ns}")
    # certified W_0-hit orbits of the boxes
    for fn in files:
        nh = 0
        summ = ''
        for ln in open(fn):
            if ln.startswith('H '):
                hits.append((tuple(int(v) for v in ln.split('M=')[1].split(',')), os.path.basename(fn)))
                nh += 1
            elif ln.startswith('# certlist'):
                summ = ln.strip()
        print(f"# {tag} {os.path.basename(fn)}: {nh} hits  [{summ}]")
    classes = []
    for M, src in hits:
        for cl in classes:
            if in_gamma(mmul(M, minv(cl[0])), 5):
                cl[1].append(src)
                break
        else:
            classes.append([M, [src]])
    print(f"# {tag}: {len(hits)} hits, {len(classes)} distinct (i)-cosets modulo Gamma:")
    for M, srcs in classes:
        cnt = {}
        for s_ in srcs:
            cnt[s_] = cnt.get(s_, 0) + 1
        print(f"  Gamma {M}: found by {cnt}")


def cmd_mcheck(tag, files):
    from round46_twfam_gbar import prim_basis, inverse_aut, check_inverse
    from round36_peak_wh import ab
    w = cred(word(tag))
    gam, dlt = prim_basis(ab(w))
    BX, BY = inverse_aut((gam, dlt))
    assert check_inverse((gam, dlt), (BX, BY))
    abx, aby = ab(BX), ab(BY)
    for fn in files:
        n_ok = n_bad = 0
        for ln in open(fn):
            if not ln.startswith('H '):
                continue
            t = ln.split()
            m, n, s_, k = (int(v) for v in t[1:5])
            M = tuple(int(v) for v in ln.split('M=')[1].split(','))
            gu, du = prim_basis((m, n))
            a_g, a_d = ab(gu), ab(du)
            a_D = (s_ * a_d[0] + k * a_g[0], s_ * a_d[1] + k * a_g[1])       # ab(dlt_u^s gam_u^k)
            cx = (abx[0] * a_g[0] + abx[1] * a_D[0], abx[0] * a_g[1] + abx[1] * a_D[1])
            cy = (aby[0] * a_g[0] + aby[1] * a_D[0], aby[0] * a_g[1] + aby[1] * a_D[1])
            if (cx[0], cy[0], cx[1], cy[1]) == M:
                n_ok += 1
            else:
                n_bad += 1
                print('MISMATCH', ln.strip(), (cx[0], cy[0], cx[1], cy[1]))
        print(f"# mcheck {tag} {os.path.basename(fn)}: matrices re-derived in Python {n_ok + n_bad}, mismatches {n_bad} "
              f"(basis (gam, dlt) = ({gam[:20]}..., {dlt[:20]}...), beta^-1 = ({BX}, {BY}))")


def cmd_ellrows(box, K, NMAX):
    from round46_twfam_gbar import prim_basis
    from math import gcd
    nu = nel = 0
    if box == 'chi':
        rng = ((m, n) for n in range(0, NMAX + 1) for m in range((5 * n - K) // 2 - 1, (5 * n + K) // 2 + 2)
               if abs(2 * m - 5 * n) <= K)
    else:
        rng = ((m, n) for n in range(0, K + 1) for m in range(-2 * K, 2 * K + 1) if abs(2 * n - m) + abs(m - n) <= K)
    for m, n in rng:
        if (n == 0 and m <= 0) or gcd(m, n) != 1:
            continue
        nu += 1
        if tlen(rho(prim_basis((m, n))[0])) == 0:
            nel += 1
            print(f"O {m} {n} 1 ELL")
    print(f"# ellrows {box} K={K} NMAX={NMAX}: half-plane primitive u {nu}, elliptic {nel}")


if __name__ == '__main__':
    if sys.argv[1] == 'ellrows':
        cmd_ellrows(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == 'mcheck':
        cmd_mcheck(sys.argv[2], sys.argv[3:])
    else:
        main()
