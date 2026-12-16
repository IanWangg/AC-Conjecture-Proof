#!/usr/bin/env python3
"""Round 46 twfam: driver for round46_twfam_orbits.c (Theorem R orbits) + independent Python cross-check.

usage: python3 round46_twfam_orbitdrv.py WORDTAG BIN MODE K KM NMAX OUT [NCHECK]
  WORDTAG: c5 | m344 | m504
  prints the basis data, runs BIN, writes OUT, summarises (number of orbits, CONST orbits, minimum lengths), and
  re-computes NCHECK random orbits (and every CONST orbit) in Python with round46_twfam_gbar.py.
"""
import sys, os, subprocess, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round46_twfam_gbar import (C5, prim_basis, inverse_aut, check_inverse, rho, evalw, gpow, mul, ginv, tlen)
from round36_peak_wh import ab, cred, apply


def load_member(L):
    fn = os.path.join(HERE, '..', 'results', 'round41_twfam_short.txt')
    for ln in open(fn):
        ln = ln.strip()
        if ln and not ln.startswith('#') and len(ln.split()[-1]) == L:
            return ln.split()[-1]
    raise SystemExit('member not found')


def word(tag):
    return {'c5': lambda: C5, 'm344': lambda: load_member(344), 'm504': lambda: load_member(504)}[tag]()


def orbit_lengths(w, BX, BY, u, s, ks):
    gu, du = prim_basis(u)
    g, h = rho(gu), rho(du)
    out = []
    for k in ks:
        D = mul(gpow(h, s), gpow(g, k))
        X = evalw(BX, g, D); Y = evalw(BY, g, D)
        out.append(tlen(evalw(w, X, Y)))
    return out


def main():
    tag, binp, mode, K, KM, NMAX, out = sys.argv[1:8]
    ncheck = int(sys.argv[8]) if len(sys.argv) > 8 else 20
    w = cred(word(tag))
    v = ab(w)
    gam, dlt = prim_basis(v)
    BX, BY = inverse_aut((gam, dlt))
    assert check_inverse((gam, dlt), (BX, BY))
    # sanity: w = beta(w') with w' = beta^{-1}(w) having ab (1, 0)
    wp = apply((BX, BY), w)
    print(f'# {tag}: |w| = {len(w)}, ab = {v}, gam = {gam}, dlt = {dlt}, beta^-1 = ({BX}, {BY}), ab(w\') = {ab(wp)}')
    res = subprocess.run([binp, w, BX, BY, mode, K, KM, NMAX], capture_output=True, text=True, check=True).stdout
    open(out, 'w').write(res)
    rows = [ln.split() for ln in res.splitlines() if ln.startswith('O ')]
    KMi = int(KM)
    nconst = sum(1 for r in rows if r[-1] == 'CONST')
    mins = sorted(min(int(x) for x in r[4:4 + 2 * KMi + 1]) for r in rows)
    print(f'# orbits {len(rows)}, CONST {nconst}, smallest orbit minima {mins[:10]}')
    small = [r for r in rows if min(int(x) for x in r[4:4 + 2 * KMi + 1]) <= 34]
    print(f'# orbits with some length <= 34 in |k| <= {KMi}: {len(small)}')
    # Python cross-check
    rng = random.Random(4646)
    pick = [r for r in rows if r[-1] == 'CONST'] + rng.sample(rows, min(ncheck, len(rows)))
    bad = 0
    ks = list(range(-KMi, KMi + 1))
    for r in pick:
        u = (int(r[1]), int(r[2])); s = int(r[3])
        L = orbit_lengths(w, BX, BY, u, s, ks)
        if L != [int(x) for x in r[4:4 + 2 * KMi + 1]]:
            bad += 1
            print('MISMATCH', r, L)
    print(f'# python cross-check of {len(pick)} orbits: {bad} mismatches')
    return rows


if __name__ == '__main__':
    main()
