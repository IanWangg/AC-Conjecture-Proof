#!/usr/bin/env python3
"""Round 49 twfam: independent Python re-check of round49_twfam_pcert.c (P = 7) orbit certificates
(research/round-49-twfam.md, section 2.3).

For NSAMPLE random 'G m n s ...' lines of a pcert output file (P = 7) with ||g|| <= MAXELL, everything is recomputed
in Python, without the C program and without its quotient filter:
  * the basis (gam_u, dlt_u) by R46's Stern-Brocot prim_basis, g = rho_7(gam_u), h = rho_7(dlt_u), cyclic reduction
    g = t g~ t^-1, w' = w(BX, BY) with (BX, BY) = R46 inverse_aut(prim_basis(ab w));
  * ELL/LOX and ||g|| are compared with the C line;
  * Lemma G* (R47 section 4.1) in both directions with R47's margin rule (one margin per connector, M searched from
    |c|/ell + 2 upwards; the C program uses one margin per connector class), so the windows are computed independently;
  * EVERY k of the Python window (k = 0..13 for elliptic g) is evaluated EXACTLY in Zbar_7 * Z/2 and tested for a hit
    (||W_k|| = 22 and W_k ~ rho_7(c7)^{+-1}); the C program only evaluates the k that its quotients do not separate;
  * beyond the window the Lemma G* formula is > 22 (asserted at the thresholds; it is increasing in |k| beyond k0);
  * the number of hits is compared with the C line (all C lines of the P = 7 member boxes report 0 hits; every orbit
    with a hit, e.g. in the positive control on c7 itself, is re-checked).
The quotient actions in the C file header are re-verified as actions of Z/7 * Z/2 (a^7 = b^2 = 1) with the stated cycle
type of rho_7(c7).
usage: python3 round49_twfam_pycheck7.py WORDFILE CERTFILE NSAMPLE SEED [MAXELL]   (WORDFILE: the word w, first token)
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, ab, inv
from round46_twfam_gbar import prim_basis, inverse_aut, check_inverse
import round49_twfam_p7theory as T7

assert T7.P == 7
mul, ginv, gpow, rho, evalw, tlen, is_hit = T7.mul, T7.ginv, T7.gpow, T7.rho, T7.evalw, T7.tlen, T7.is_hit
TARGET = T7.target()[2]
assert TARGET == 22


def conj_reduce(g):
    """g = t g~ t^-1 with g~ cyclically reduced; returns (g~, t)"""
    t = []
    while len(g) >= 2 and ((g[0] == 0) == (g[-1] == 0)):
        x = [g[0]]
        g = mul(ginv(x), g, x)
        t = mul(t, x)
    return g, t


def lemma_gstar(items, g, direction, Mextra=12):
    """R47 lemma_gstar (round47_twfam_effc5.py) with the P = 7 arithmetic: returns (k0, formula, slope) such that for
    direction * k >= k0, ||W_k|| = formula(k) (g cyclically reduced, loxodromic), or None"""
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
    ell, n = len(g), len(its)
    Ms, extra = [], 0
    for j, i in enumerate(tw):
        i2 = tw[(j + 1) % len(tw)]
        c, t = [], (i + 1) % n
        while t != i2:
            it = its[t]
            c = mul(c, gpow(g, it[1]) if it[0] == 'g' else it[1])
            t = (t + 1) % n
        sl = (1 if its[i][2] > 0 else -1) * direction
        sr = (1 if its[i2][2] > 0 else -1) * direction
        pl, pr = gpow(g, sl), gpow(g, sr)
        ok = False
        for M in range(len(c) // ell + 2, len(c) // ell + Mextra):
            Tj = mul(gpow(g, sl * M), c, gpow(g, sr * M))
            if len(Tj) >= 2 * ell and Tj[:ell] == pl and Tj[-ell:] == pr:
                ok = True
                break
        if not ok:
            return None
        Ms.append(M)
        extra += len(Tj) - 2 * M * ell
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


def pimg(g, a, b):
    d = len(a)
    apow = [list(range(d))]
    for _ in range(1, 7):
        apow.append([a[i] for i in apow[-1]])
    p = list(range(d))
    for s in g:
        q = b if s == 0 else apow[s]
        p = [q[i] for i in p]
    return p


def ctype_str(p):
    seen, ct = [False] * len(p), {}
    for i in range(len(p)):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct[l] = ct.get(l, 0) + 1
    return ''.join('%d^%d.' % (l, ct[l]) for l in sorted(ct))


def check_header(fn):
    n = 0
    for ln in open(fn):
        if not ln.startswith('#'):
            break
        if ln.startswith('# Q'):
            t = ln.split()
            a = [int(v) for v in t[4][2:].split(',')]
            b = [int(v) for v in t[5][2:].split(',')]
            d = len(a)
            ap = list(range(d))
            for _ in range(7):
                ap = [a[i] for i in ap]
            assert ap == list(range(d)) and [b[b[i]] for i in range(d)] == list(range(d)), 'not a Z/7*Z/2 action'
            assert t[6] == 'ct(c7)=' + ctype_str(pimg(rho(cred(T7.C7)), a, b)), 'wrong target cycle type'
            n += 1
    return n


def main():
    wfile, fn, nsample, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    maxell = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    w = cred(open(wfile).read().split()[0])
    nq = check_header(fn)
    gam, dlt = prim_basis(ab(w))
    BX, BY = inverse_aut((gam, dlt))
    assert check_inverse((gam, dlt), (BX, BY))
    wp = red(''.join({'x': BX, 'y': BY, 'X': inv(BX), 'Y': inv(BY)}[c] for c in w))
    assert red(''.join({'x': gam, 'y': dlt, 'X': inv(gam), 'Y': inv(dlt)}[c] for c in wp)) == red(w)
    while len(wp) >= 2 and wp[0] == inv(wp[-1]):    # Lemma G* reads w' as a cyclic word: cyclically reduce it
        wp = wp[1:-1]                                 # (a conjugate; the members' w' are already cyclically reduced)
    rows = [ln.split() for ln in open(fn) if ln.startswith('G ')]
    assert all(r[4] in ('LOX', 'ELL') for r in rows) and not any('NOCERT' in r for r in rows), 'uncertified rows'
    nhitC = sum(int(r[-1]) for r in rows)

    def ell_of(r):
        return int(r[10]) if r[4] == 'LOX' else 0
    cand = [r for r in rows if ell_of(r) <= maxell]
    rnd = random.Random(seed)
    hitrows = [r for r in cand if int(r[-1]) > 0]                 # every orbit with a hit is re-checked
    others = [r for r in cand if int(r[-1]) == 0]
    sample = hitrows + rnd.sample(others, min(nsample, len(others)))
    bad = nlox = nell = nk = 0
    maxk0 = 0
    for r in sample:
        m, n, s = int(r[1]), int(r[2]), int(r[3])
        gu, du = prim_basis((m, n))
        g0, h0 = rho(gu), rho(du)
        gt, t = conj_reduce(g0)
        hc = mul(ginv(t), gpow(h0, s), t)
        items = []
        for ch in wp:
            items += {'x': [('g', 1, 0)], 'X': [('g', -1, 0)], 'y': [('c', hc), ('g', 0, 1)],
                      'Y': [('g', 0, -1), ('c', ginv(hc))]}[ch]
        if tlen(g0) == 0:
            nell += 1
            ks = range(14)
            if r[4] != 'ELL':
                bad += 1
                print('ELL/LOX MISMATCH', ' '.join(r))
                continue
        else:
            nlox += 1
            if r[4] != 'LOX' or int(r[10]) != len(gt):
                bad += 1
                print('ELL/LOX or ell MISMATCH', ' '.join(r), len(gt))
                continue
            rp, rm = lemma_gstar(items, gt, 1), lemma_gstar(items, gt, -1)
            if rp is None or rm is None:
                print('NOCERT (Python)', ' '.join(r))
                bad += 1
                continue
            (k0p, fp, slope), (k0m, fm, _) = rp, rm
            assert fp(k0p) > TARGET and fm(-k0m) > TARGET and slope > 0
            assert fp(k0p + 1) >= fp(k0p) and fm(-k0m - 1) >= fm(-k0m)
            maxk0 = max(maxk0, k0p, k0m)
            ks = range(-k0m, k0p + 1)
        found = 0
        for k in ks:
            nk += 1
            Wk = evalw(wp, gt, mul(hc, gpow(gt, k)))
            if is_hit(Wk):
                found += 1
        if found != int(r[-1]):
            bad += 1
            print('HIT MISMATCH', ' '.join(r), found)
    print(f"# pycheck7 {os.path.basename(wfile)} {os.path.basename(fn)}: {len(rows)} G lines (C hits {nhitC}); header: "
          f"{nq} actions of Z/7*Z/2 re-verified; re-checked in Python (||g|| <= {maxell}): {len(hitrows)} orbits with hits + "
          f"{len(sample) - len(hitrows)} random orbits "
          f"({nlox} loxodromic, {nell} elliptic), Python Lemma G* windows max k0 {maxk0}, {nk} window k-values all "
          f"evaluated exactly; mismatches {bad}")


if __name__ == '__main__':
    main()
