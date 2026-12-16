#!/usr/bin/env python3
"""Round 49 twfam: independent Python check of a base-point scan (round49_twfam_pcert.c -B; research/round-49-twfam.md
sections 3 and 4.1).

A base-point scan evaluates, for every primitive u = (m, n) of a box (half-plane n > 0 or u = (1, 0)), the twist orbit
W_k = w'(g, h^s g^k) only at the base points (s, k) = (+1, 0) and (-1, 1) (Lemma B).  This script checks a scan output
without the C program:
  * coverage: the set of u of the 'G' lines is exactly the set of primitive half-plane u of the box stated in the
    file's '# box' line (enumerated here from the box inequality), each u with exactly the two lines
    (s, k) = (+1, 0) and (-1, 1);
  * every 'H' line (or MAXH random ones) and NSAMPLE random hit-free 'G' lines are re-evaluated EXACTLY in Python
    (R46's Stern-Brocot basis and Nielsen inverse, the Zbar_P arithmetic of round49_twfam_p7theory.py, no quotient
    filter): the number of hits must agree with the C line;
  * the matrix M of every checked 'H' line satisfies M v = u and M d0 = s d_u + k u (v = ab w, d0 = ab dlt with
    (gam, dlt) = prim_basis(v), d_u = ab dlt_u with (gam_u, dlt_u) = prim_basis(u)).
usage: python3 round49_twfam_basecheck.py WORDFILE BASEFILE P NSAMPLE SEED [MAXH [MAXELL]]
  (MAXH: at most this many random H lines; MAXELL: the random hit-free G lines are drawn from those with ||g|| <= MAXELL;
   Python evaluation costs about |w'| ||g|| steps, so for long words both caps keep the check to minutes)
"""
import sys, os, re, random
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, ab, inv
from round46_twfam_gbar import prim_basis, inverse_aut, check_inverse
import round49_twfam_p7theory as T


def box_set(mode, K, nmin, nmax, P):
    out = set()
    for n in range(nmin, nmax + 1):
        if mode == 'box12':          # |2n - m| + |m - n| <= K: convex in m, minimum on [n, 2n]
            lo, hi = (3 * n - K) // 2 - 3, (3 * n + K) // 2 + 3
            ok = lambda m: abs(2 * n - m) + abs(m - n) <= K
        elif mode == 'box23':        # |3n - m| + |m - 2n| <= K: minimum on [2n, 3n]
            lo, hi = (5 * n - K) // 2 - 3, (5 * n + K) // 2 + 3
            ok = lambda m: abs(3 * n - m) + abs(m - 2 * n) <= K
        else:                        # |2m - P n| <= K
            lo, hi = (P * n - K) // 2 - 3, (P * n + K) // 2 + 3
            ok = lambda m: abs(2 * m - P * n) <= K
        for m in range(lo, hi + 1):
            if (n > 0 or (n == 0 and m > 0)) and gcd(m, n) == 1 and ok(m):
                out.add((m, n))
    return out


def main():
    wfile, fn, P, nsample, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    maxh = int(sys.argv[6]) if len(sys.argv) > 6 else 10 ** 9
    maxell = int(sys.argv[7]) if len(sys.argv) > 7 else 10 ** 9
    T.P = P
    mul, ginv, gpow, rho, evalw, tlen, is_hit = T.mul, T.ginv, T.gpow, T.rho, T.evalw, T.tlen, T.is_hit
    tgt = T.target()
    w = cred(open(wfile).read().split()[0])
    v = ab(w)
    gam, dlt = prim_basis(v)
    d0 = ab(dlt)
    BX, BY = inverse_aut((gam, dlt))
    assert check_inverse((gam, dlt), (BX, BY))
    wp = red(''.join({'x': BX, 'y': BY, 'X': inv(BX), 'Y': inv(BY)}[c] for c in w))
    assert red(''.join({'x': gam, 'y': dlt, 'X': inv(gam), 'Y': inv(dlt)}[c] for c in wp)) == red(w)
    txt = open(fn).read().splitlines()
    assert any(l.startswith('# BASE POINTS ONLY') for l in txt), 'not a base-point scan'
    boxl = [l for l in txt if l.startswith('# box')][0]
    mode = boxl.split()[2]
    K = int(re.search(r'K=(\d+)', boxl).group(1))
    nmin, nmax = (int(z) for z in re.search(r'n=(\d+)\.\.(\d+)', boxl).groups())
    G = [l.split() for l in txt if l.startswith('G ')]
    H = [l.split() for l in txt if l.startswith('H ')]
    # coverage
    seen = {}
    for r in G:
        m, n, s, k = int(r[1]), int(r[2]), int(r[3]), int(r[6])
        assert r[4] == 'BASE' and r[5] == 'k'
        seen.setdefault((m, n), set()).add((s, k))
    expect = box_set(mode, K, nmin, nmax, P)
    cov_ok = set(seen) == expect and all(sk == {(1, 0), (-1, 1)} for sk in seen.values()) and len(G) == 2 * len(expect)
    # exact re-evaluation
    rnd = random.Random(seed)
    hsel = H if len(H) <= maxh else rnd.sample(H, maxh)
    hitG = {(int(r[1]), int(r[2]), int(r[3])) for r in G if int(r[-1]) > 0}
    zero = [r for r in G if int(r[-1]) == 0 and int(r[9]) <= maxell]
    zsel = rnd.sample(zero, min(nsample, len(zero)))
    bad = 0

    def evaluate(m, n, s, k):
        gu, du = prim_basis((m, n))
        g0, h0 = rho(gu), rho(du)
        c, tmat = list(g0), []
        while len(c) >= 2 and ((c[0] == 0) == (c[-1] == 0)):    # g0 = tmat c tmat^-1, c cyclically reduced
            x1 = [c[0]]
            c = mul(ginv(x1), c, x1)
            tmat = mul(tmat, x1)
        assert mul(tmat, c, ginv(tmat)) == g0
        hc = mul(ginv(tmat), gpow(h0, s), tmat)
        Wk = evalw(wp, c, mul(hc, gpow(c, k)))
        return is_hit(Wk), du

    nh = 0
    for r in hsel:
        m, n, s, k = int(r[1]), int(r[2]), int(r[3]), int(r[4])
        M = tuple(int(z) for z in r[7][2:].split(','))
        hit, du = evaluate(m, n, s, k)
        d = (s * ab(du)[0] + k * m, s * ab(du)[1] + k * n)
        Mv = (M[0] * v[0] + M[1] * v[1], M[2] * v[0] + M[3] * v[1])
        Md = (M[0] * d0[0] + M[1] * d0[1], M[2] * d0[0] + M[3] * d0[1])
        if not hit or (m, n, s) not in hitG or Mv != (m, n) or Md != d:
            bad += 1
            print('H MISMATCH', ' '.join(r), hit, Mv, Md, d)
        nh += 1
    for r in zsel:
        m, n, s, k = int(r[1]), int(r[2]), int(r[3]), int(r[6])
        hit, _ = evaluate(m, n, s, k)
        if hit:
            bad += 1
            print('G MISMATCH (Python finds a hit)', ' '.join(r))
    print(f"# basecheck P = {P} {os.path.basename(wfile)} {os.path.basename(fn)}: box {mode} K={K} n={nmin}..{nmax}: "
          f"{len(expect)} primitive half-plane u expected, {len(seen)} in the file, coverage {'OK' if cov_ok else 'FAIL'}; "
          f"target length {tgt[2]}; re-evaluated exactly: {nh} of {len(H)} H lines (hit, frame M v = u, M d0 = d) and "
          f"{len(zsel)} random hit-free G lines" + (f" (||g|| <= {maxell})" if maxell < 10 ** 9 else '') + f"; mismatches {bad}")


if __name__ == '__main__':
    main()
