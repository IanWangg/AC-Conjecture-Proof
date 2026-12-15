#!/usr/bin/env python3
"""Round 43, track exact (research/round-43-exact.md, Question 3): synthetic brick-wall pairs and their least joining caps.

usage:
  round43_exact_brick.py gen CLASSFILE NPERCLASS SEED MINC OUT.in OUT.meta [tight]   classes (first field of each line) that are P3, not proper
        powers, with 2 P4 - |W| >= MINC; for each, inner layers of k = 1, 2, 3, 4 bricks (random chains of bricks I_j with top g_j h_j and
        nonempty piece sides, built from the relator rotations as in round41_exact_genbrick.py), middle curve M, inner word v; outer words
        u from the outer layer on M (columns with bottom = 2 .. P2 letters on M, top = |W| - P4 .. |W|/2 letters on u); keeps u, v
        cyclically reduced, Dehn-reduced and distinct up to rotation and inversion.  With `tight` every brick has arc length exactly
        |W| - P4 (its four interior edges form a longest product of 4 pieces: the case where Theorem 3's brick term is largest).  Writes `--mincap` lines "W u v CMAX BUDGET" with
        CMAX = max(|u|, |v|) + Estar(W) + 1 (Theorem 3 says the least cap is <= max(|u|, |v|) + Estar), and a metadata line per pair:
        W n m P2 P3 P4 Estar k |u| |v| lad (1 if v is also a ladder/bead partner of u: then Theorem 3's ladder case gives excess <= 2m)
        brick (1 if v is found by the brick-wall enumeration Brick(u) of Theorem DR (b): a soundness/completeness check).
  round43_exact_brick.py mid MINCAPOUT OUT.meta      for every pair: the middle curves M of the brick walls u -> M -> v (Brick(u) of Theorem
        DR (b)), the least |M|, and the two-ladder bound 2m + max(0, |M| - max(|u|, |v|)) ("PropB bound", first draft of section 3.1)
        against the observed excess.  Theorem 3' (section 3.1) predicts |M| <= min(|u|, |v|) - (number of bricks) for the middle curve of
        a reduced wall.  (The k of gen is the chain length before the cyclic reduction of M and v, not the brick count of the reduced wall.)
  round43_exact_brick.py table MINCAPOUT OUT.meta    joins the `open42 --mincap` output with the metadata: excess = least cap -
        max(|u|, |v|), compared with 2m and Estar; lines with excess > 2m (BRICK-EXCESS) are printed in full.
"""
import sys, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, cyc_reduce, winv, canon
from collections import Counter


def brick_options(R, tight=False):
    """inner bricks: r = g h t c^-1 t0^-1 read from the first letter of g (g, h, t, t0 nonempty pieces, |W| - P4 <= |c| <= |W|/2;
    tight: |c| = |W| - P4, i.e. the four interior edges of every brick form a longest product of 4 pieces)"""
    n, m = R.n, R.m
    lo, hi = n - R.P4, (n - R.P4 if tight else n // 2)
    opts = []
    for r in R.R:
        for lg in range(1, m + 1):
            g = r[:lg]
            if g not in R.pieces:
                continue
            for lh in range(1, m + 1):
                h = r[lg:lg + lh]
                if h not in R.pieces:
                    continue
                for lt in range(1, m + 1):
                    t = r[lg + lh:lg + lh + lt]
                    if t not in R.pieces:
                        continue
                    for lt0 in range(1, m + 1):
                        lc = n - lg - lh - lt - lt0
                        if lc < lo or lc > hi:
                            continue
                        t0 = winv(r[n - lt0:])
                        if t0 not in R.pieces:
                            continue
                        c = winv(r[lg + lh + lt:lg + lh + lt + lc])
                        opts.append((t0, g, h, t, c))
    return opts


def chains(opts, k, rng, limit):
    """random closed chains of k inner bricks (the side t of brick j equals the side t0 of brick j+1, cyclically): (M, v)"""
    by_t0 = {}
    for o in opts:
        by_t0.setdefault(o[0], []).append(o)
    res = set()
    tries = 0
    while len(res) < limit and tries < 50 * limit:
        tries += 1
        o = rng.choice(opts)
        ch = [o]
        ok = True
        for _ in range(k - 1):
            nxt = by_t0.get(ch[-1][3])
            if not nxt:
                ok = False
                break
            ch.append(rng.choice(nxt))
        if not ok or ch[-1][3] != ch[0][0]:
            continue
        M = ''.join(b[1] + b[2] for b in ch)
        v = ''.join(b[4] for b in ch)
        res.add((M, v))
    return list(res)


def gen(clsfile, nper, seed, minc, fin, fmeta, tight=False):
    rng = random.Random(seed)
    Ws = []
    for ln in open(clsfile):
        f = ln.split()
        if f and not f[0].startswith('#'):
            Ws.append(f[0])
    out = open(fin, 'w')
    meta = open(fmeta, 'w')
    tot = Counter()
    for W in Ws:
        R = Rel(W)
        if R.pp or not R.p3 or 2 * R.P4 - R.n < minc:
            tot['skipped class'] += 1
            continue
        tot['classes'] += 1
        n, half = R.n, R.n // 2
        opts = brick_options(R, tight)
        seen = set()
        got = 0
        for k in (1, 2, 3, 4):
            if got >= nper:
                break
            for M, v in chains(opts, k, rng, 40):
                M = cyc_reduce(M)
                v = cyc_reduce(v)
                if not M or not v or not R.is_dehn_reduced(v):
                    continue
                us = R.GL(M, topmax=R.P2, botmin=max(1, n - R.P4), botmax=(n - R.P4 if tight else half), topmin=2)
                us = [u for u in us if u and R.is_dehn_reduced(u) and canon(u) != canon(v)]
                rng.shuffle(us)
                for u in us[:3]:
                    key = (canon(u), canon(v))
                    if key in seen:
                        continue
                    seen.add(key)
                    lad = canon(v) in {canon(z) for z in R.GL(u, topmax=half, botmin=1, botmax=half, singular=True) if z}
                    Ms = R.GL(u, topmax=half, botmin=2, botmax=R.P2, topmin=max(1, n - R.P4))
                    bw = set()
                    for M2 in Ms:
                        bw |= {canon(z) for z in R.GL(M2, topmax=R.P2, botmin=max(1, n - R.P4), botmax=half, topmin=2) if z}
                    brick = canon(v) in bw
                    cmax = max(len(u), len(v)) + R.estar + 1
                    if cmax > 60:
                        tot['cap > 60'] += 1
                        continue
                    print(W, u, v, cmax, 3000000, file=out)
                    print(W, n, R.m, R.P2, R.P3, R.P4, R.estar, k, len(u), len(v), int(lad), int(brick), u, v, file=meta)
                    tot['pairs'] += 1
                    tot['k=%d' % k] += 1
                    tot['ladder too' if lad else 'brick only'] += 1
                    tot['found by Brick(u)' if brick else 'NOT found by Brick(u)'] += 1
                    got += 1
                    if got >= nper:
                        break
                if got >= nper:
                    break
    out.close()
    meta.close()
    print('#', dict(tot))


def table(fmc, fmeta):
    meta = {}
    for ln in open(fmeta):
        f = ln.split()
        meta[(f[0], f[12], f[13])] = f
    tot = Counter()
    dist = Counter()
    for ln in open(fmc):
        if not ln.startswith('MINCAP '):
            continue
        f = ln.split()
        W, u, v = f[2], f[4], f[6]
        mf = meta[(W, u, v)]
        n, m, P4, est, k, lad, brick = int(mf[1]), int(mf[2]), int(mf[5]), int(mf[6]), int(mf[7]), int(mf[10]), int(mf[11])
        tot['pairs'] += 1
        if f[10].startswith('>'):
            tot['least cap above Estar (THEOREM 3 VIOLATION or budget)'] += 1
            print('NOTFOUND', ln.strip())
            continue
        ex = int(f[12])
        tag = 'ladder' if lad else 'brick-only'
        dist[(tag, m, 2 * P4 - n, ex)] += 1
        if ex > 2 * m:
            tot['excess > 2m (%s)' % tag] += 1
            print('BRICK-EXCESS', 'W', W, 'n', n, 'm', m, 'P4', P4, 'Estar', est, 'k', k, 'u', u, 'v', v, 'least cap', f[10], 'excess', ex, '2m', 2 * m, tag)
        if ex > est:
            tot['excess > Estar (THEOREM 3 VIOLATION)'] += 1
        key = 'max (excess - 2m) (%s)' % tag
        tot[key] = ex - 2 * m if key not in tot else max(tot[key], ex - 2 * m)
        tot['max excess (%s)' % tag] = max(tot['max excess (%s)' % tag], ex)
    print('# (shape, m, 2P4-|W|, excess): count')
    for key in sorted(dist):
        print('#', key, dist[key])
    print('#', dict(tot))


def mid(fmc, fmeta):
    meta = {}
    for ln in open(fmeta):
        f = ln.split()
        meta[(f[0], f[12], f[13])] = f
    tot = Counter()
    for ln in open(fmc):
        if not ln.startswith('MINCAP '):
            continue
        f = ln.split()
        W, u, v = f[2], f[4], f[6]
        if f[10].startswith('>'):
            continue
        ex = int(f[12])
        R = Rel(W)
        n, half = R.n, R.n // 2
        cv = canon(v)
        Ms = R.GL(u, topmax=half, botmin=2, botmax=R.P2, topmin=max(1, n - R.P4))
        good = [M for M in Ms if M and cv in {canon(z) for z in R.GL(M, topmax=R.P2, botmin=max(1, n - R.P4), botmax=half, topmin=2) if z}]
        tot['pairs'] += 1
        if not good:
            tot['no middle curve found'] += 1
            continue
        Mmin = min(len(M) for M in good)
        mx = max(len(u), len(v))
        bound = 2 * R.m + max(0, Mmin - mx)
        tot['|M| <= max(|u|,|v|)' if Mmin <= mx else '|M| > max(|u|,|v|)'] += 1
        if ex > bound:
            tot['excess > Proposition B bound (ERROR)'] += 1
            print('PROPB-VIOLATION', W, u, v, 'M', Mmin, 'excess', ex, 'bound', bound)
        tot['max (|M| - max(|u|,|v|))'] = max(tot.get('max (|M| - max(|u|,|v|))', -99), Mmin - mx)
        print('MID W %s u %s v %s |u| %d |v| %d least |M| %d m %d 2P4-n %d excess %d PropB bound %d' % (W, u, v, len(u), len(v), Mmin, R.m, 2 * R.P4 - n, ex, bound))
    print('#', dict(tot))


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        gen(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7], len(sys.argv) > 8 and sys.argv[8] == "tight")
    elif sys.argv[1] == 'mid':
        mid(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'table':
        table(sys.argv[2], sys.argv[3])
