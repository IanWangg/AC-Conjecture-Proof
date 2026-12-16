#!/usr/bin/env python3
"""Round 46 twfam: independent Python re-check of rows printed by round46_twfam_orbits (C).

Each row 'O m n s l_{-KM} .. l_{KM} CONST|VAR ELL|LOX [HIT ...]' is recomputed with round46_twfam_gbar (written
independently of the C code): W_k = w'(g, h^s g^k), g = rho(gam_u), h = rho(dlt_u), w' = w in the basis (gam, dlt),
lengths compared entry by entry (entries -1 = not computed in fast mode are skipped).  Also re-derives the
CONST/VAR flag and the ELL/LOX flag.

usage: python3 round46_twfam_xcheck.py TAG FILE NSAMPLE SEED [MAXHIT]   (TAG = c5, m344, m504; HIT rows (at most MAXHIT,
       random) + NSAMPLE others)
       python3 round46_twfam_xcheck.py hits TAG FILE K2      (independent enumeration of all W_0-hits with ||Bu||_1 <= K2,
       half-plane, compared with the HIT rows of a mode-12 FILE; checks the fast-mode "non-hit" verdicts there)
       python3 round46_twfam_xcheck.py box TAG K NMAX NSAMPLE SEED   (re-check of the 'chih' verdicts: random primitive
       half-plane u with |2m - 5n| <= K, 0 <= n <= NMAX (half of them with n >= NMAX/2); for both orbits s = +-1:
       g elliptic, or two different lengths among k = 0, 1, -1, 2; Stern-Brocot Christoffel words, Python group code)
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round46_twfam_gbar import prim_basis, inverse_aut, check_inverse, rho, tlen
from round46_twfam_orbitdrv import word, orbit_lengths
from round36_peak_wh import ab, cred


def main():
    tag, fn, ns, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    maxhit = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
    w = cred(word(tag))
    g, d = prim_basis(ab(w))
    bx, by = inverse_aut((g, d))
    assert check_inverse((g, d), (bx, by))
    rows = []
    rnd = random.Random(seed)
    for ln in open(fn):
        if not ln.startswith('O '):
            continue
        t = ln.split()
        m, n, s = int(t[1]), int(t[2]), int(t[3])
        ints = []
        for x in t[4:]:
            try:
                ints.append(int(x))
            except ValueError:
                break
        flags = t[4 + len(ints):]
        rows.append((m, n, s, ints, flags, 'HIT' in flags))
    hits = [r for r in rows if r[5]]
    if len(hits) > maxhit:
        hits = rnd.sample(hits, maxhit)
    others = [r for r in rows if not r[5]]
    sample = hits + rnd.sample(others, min(ns, len(others)))
    bad = 0
    for (m, n, s, ints, flags, hit) in sample:
        KM = (len(ints) - 1) // 2
        ks = [k for k in range(-KM, KM + 1) if ints[k + KM] >= 0]
        Ls = orbit_lengths(w, bx, by, (m, n), s, ks)
        mine = dict(zip(ks, Ls))
        ok = all(mine[k] == ints[k + KM] for k in ks)
        gl = tlen(rho(prim_basis((m, n))[0]))
        ok = ok and (('ELL' in flags) == (gl == 0)) and (('LOX' in flags) == (gl > 0))
        if len(set(Ls)) > 1 and 'CONST' in flags:
            ok = False
        if not ok:
            bad += 1
            print('XCHECK MISMATCH', m, n, s, ints, flags, Ls)
    print(f'# xcheck {tag} {os.path.basename(fn)}: {len(rows)} rows, re-checked {len(sample)} '
          f'({len(hits)} HIT rows + {len(sample) - len(hits)} other random rows), {bad} mismatches')


def hits_mode(tag, fn, K2):
    from round46_twfam_gbar import C5, conj_eq, ginv, rho as rh
    from math import gcd
    w = cred(word(tag))
    g, d = prim_basis(ab(w))
    bx, by = inverse_aut((g, d))
    c5 = rh(cred(C5))
    c5i = ginv(c5)
    mine = set()
    nu = 0
    for n in range(0, K2 + 1):
        for m in range(-2 * K2, 2 * K2 + 1):
            if n == 0 and m <= 0:
                continue
            if gcd(m, n) != 1 or abs(2 * n - m) + abs(m - n) > K2:
                continue
            nu += 1
            for s in (1, -1):
                gu, du = prim_basis((m, n))
                from round46_twfam_gbar import evalw, gpow, mul
                G0, H0 = rh(gu), rh(du)
                D = gpow(H0, s)
                X = evalw(bx, G0, D); Y = evalw(by, G0, D)
                W0 = evalw(w, X, Y)
                if tlen(W0) == tlen(c5) and (conj_eq(W0, c5) or conj_eq(W0, c5i)):
                    mine.add((m, n, s))
    theirs = set()
    for ln in open(fn):
        if ln.startswith('O ') and 'HIT k=0' in ln:
            t = ln.split()
            m, n, s = int(t[1]), int(t[2]), int(t[3])
            if abs(2 * n - m) + abs(m - n) <= K2 and (n > 0 or (n == 0 and m > 0)):
                theirs.add((m, n, s))
    print(f'# hits {tag}: half-plane u with ||Bu||_1 <= {K2}: {nu}; W_0-hits (Python) {len(mine)}, '
          f'(C, {os.path.basename(fn)}) {len(theirs)}, symmetric difference {len(mine ^ theirs)}')


def box_mode(tag, K, NMAX, ns, seed):
    from math import gcd
    import time
    w = cred(word(tag))
    g, d = prim_basis(ab(w))
    bx, by = inverse_aut((g, d))
    assert check_inverse((g, d), (bx, by))
    rnd = random.Random(seed)
    us = []
    while len(us) < ns:
        n = rnd.randint(NMAX // 2, NMAX) if len(us) < ns // 2 else rnd.randint(0, NMAX)
        chi = rnd.randint(-K, K)
        if (5 * n + chi) % 2:
            continue
        m = (5 * n + chi) // 2
        if (n == 0 and m <= 0) or gcd(m, n) != 1 or (m, n) in us:
            continue
        us.append((m, n))
    ell = var = const = 0
    t0 = time.time()
    for (m, n) in us:
        gu, du = prim_basis((m, n))
        if tlen(rho(gu)) == 0:
            ell += 1
            continue
        for s in (1, -1):
            Ls = []
            for k in (0, 1, -1, 2):
                Ls += orbit_lengths(w, bx, by, (m, n), s, [k])
                if len(set(Ls)) > 1:
                    break
            if len(set(Ls)) > 1:
                var += 1
            else:
                const += 1
                print('BOX CONSTANT ON WINDOW', m, n, s, Ls)
    print(f'# box {tag} K={K} NMAX={NMAX}: {len(us)} random half-plane u (max n {max(n for _, n in us)}), elliptic {ell}, '
          f'loxodromic orbits with two lengths in k in (0, 1, -1, 2) {var}, constant on that window {const} '
          f'({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    if sys.argv[1] == 'box':
        box_mode(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]))
    elif sys.argv[1] == 'hits':
        hits_mode(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    else:
        main()
