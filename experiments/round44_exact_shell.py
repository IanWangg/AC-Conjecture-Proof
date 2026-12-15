#!/usr/bin/env python3
"""Round 44, track exact: C(7) \\ P3 classes -- strongly reduced words, shells, and the one-layer enumeration DR_1.

Notation (research/round-44-exact.md section 1): R = rotations of W and W^-1, n = |W|, pieces, P_k; a k-site of a cyclic word z is a
cyclic subword a with a.p in R for a product p of at most k pieces; z is *strongly reduced* if it is Dehn-reduced (no cyclic subword of
length > n/2 that is a subword of an element of R) and has no 3-site.  DR_1(u) = {u} u Lad(u) u Brick(u) is Round 41's one-layer
enumeration (round41_exact_dr.Rel.DR).

modes:
  gen SEED NPER CLSFILE > lines        synthetic test words: for every class W of CLSFILE (lines "W tag"), NPER words u built as cyclic
                                       products of 2-3 random subwords (length n/2 - m .. n/2) of elements of R, kept if cyclically
                                       reduced, Dehn-reduced, 8 <= |u| <= 22 and not a proper power; printed as `open42 --ballwords`
                                       input "W u CAP BUDGET LM" with LM = |u| + 2m, CAP = min(36, LM + 4); the tag and whether u is
                                       strongly reduced go to the comment field of a side file (stderr)
  lines LINES SEED N LADD CAPADD > out  N random lines "W s" (closure component lines, C(7) \\ P3 classes only) as --ballwords input
                                       with u = the Dehn reduction of s, LM = max(L, |u|) ... (L = LADD), CAP = LM + 2m + CAPADD
  compare BALLFILE                     for every BALLW line: the Dehn-reduced ball words of length <= LM against DR_1(u) restricted to
                                       length <= LM; prints BALL-ONLY words (= Dehn-reduced partners outside the one-layer
                                       enumeration, i.e. counterexamples to its completeness) with their 3-sites and the class data
  sites W z                            the 3-sites of z
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, canon, cyc_reduce, winv, proper_power
from collections import Counter


def three_sites(R, z, kmax=3):
    """(arc length, complement length, start) of the cyclic subwords a of z with a.b in R, b a product of <= kmax nonempty pieces
    (greedy factorisation, optimal because subwords of pieces are pieces); copy of round43_exact_c7.three_sites with kmax"""
    n = R.n; N = len(z); zz = z + z; out = []
    for p in range(N):
        for r in R.byfirst[zz[p]]:
            la = 0
            while la < min(N, n) and r[la] == zz[p + la]: la += 1
            for l in range(1, la + 1):
                b = r[l:]; pos = 0; k = 0
                while pos < len(b) and k < kmax:
                    j = pos
                    while j < len(b) and R.pref.get(b[pos:j + 1], 0) >= 2: j += 1
                    if j == pos: break
                    pos = j; k += 1
                if pos >= len(b) and len(b) > 0: out.append((l, len(b), p))
    return out


def strongly_reduced(R, z):
    return R.is_dehn_reduced(z) and not three_sites(R, z)


mode = sys.argv[1]
if mode == 'gen':
    rng = random.Random(int(sys.argv[2])); nper = int(sys.argv[3])
    for ln in open(sys.argv[4]):
        f = ln.split()
        if not f or f[0].startswith('#'): continue
        W, tag = f[0], (f[1] if len(f) > 1 else '-')
        R = Rel(W); n = R.n; m = R.m; got = 0; tries = 0
        while got < nper and tries < 400 * nper:
            tries += 1
            k = rng.choice((2, 3)); parts = []
            for _ in range(k):
                r = rng.choice(R.R); l = rng.randint(max(1, n // 2 - m), n // 2); i = rng.randrange(n)
                parts.append((r + r)[i:i + l])
            u = cyc_reduce(''.join(parts))
            if not (8 <= len(u) <= 22) or proper_power(u) or not R.is_dehn_reduced(u): continue
            got += 1
            LM = len(u) + 2 * m; cap = min(36, LM + 4)
            print(W, u, cap, 400000, LM)
            print('# GEN %s %s tag %s strong %d m %d P2 %d P3 %d n %d' % (W, u, tag, int(strongly_reduced(R, u)), m, R.P2, R.P3, n),
                  file=sys.stderr)
elif mode == 'lines':
    fn, seed, N, L, capadd = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    rng = random.Random(seed); lines = [ln.split() for ln in open(fn)]; rng.shuffle(lines); got = 0
    for W, s in lines:
        if got >= N: break
        R = Rel(W)
        if R.pp or R.p3: continue
        u = R.dehn_reduce(s); LM = max(L, len(u)); cap = LM + 2 * R.m + capadd
        if cap > 60: continue
        got += 1
        print(W, u, cap, 400000, LM)
elif mode == 'compare':
    tot = Counter()
    for ln in open(sys.argv[2]):
        if not ln.startswith('BALLW '): continue
        f = ln.split(); W, u0, cap, LM, full, words = f[1], f[2], int(f[3]), int(f[4]), f[6] == '1', f[11:]
        R = Rel(W); tot['lines'] += 1
        strong = strongly_reduced(R, u0)
        A = {canon(w): w for w in words if len(w) <= LM and R.is_dehn_reduced(w)}
        u, shapes, nM = R.DR(u0, LM); B = set(shapes)
        onlyA, onlyB = set(A) - B, B - set(A)
        key = ('2P2<n' if 2 * R.P2 < R.n else '2P2>=n') + (' strong' if strong else ' u-3site')
        tot[key + ' lines'] += 1
        if onlyA: tot[key + ' BALL-ONLY lines'] += 1
        if onlyB: tot['enumerated not in ball (cap too small)'] += 1
        if full: tot['ball at budget'] += 1
        tot['DR1 size %d' % len(B)] += 1
        ex = ''
        if onlyA:
            ex = ' BALL-ONLY ' + ' '.join('%s[3-sites %s]' % (A[c], three_sites(R, A[c])[:3]) for c in sorted(onlyA)[:5])
        print('SHELLCMP W %s u %s cap %d LM %d full %d m %d P2 %d P3 %d n %d %s: Dehn-reduced<=LM ball %d DR1 %d ball-only %d '
              'enum-only %d%s' % (W, u0, cap, LM, int(full), R.m, R.P2, R.P3, R.n, key.replace(' ', '/'), len(A), len(B),
                                  len(onlyA), len(onlyB), ex))
        sys.stdout.flush()
    print('# shell compare:', dict(sorted(tot.items())))
elif mode == 'twolayer':
    # twolayer SEED NSPLIT CLSFILE: two-column ladders u = a1 a2, w = c1 c2 (r1 = a1 f1 c1^-1 f0^-1, r2 = a2 f0 c2^-1 f1^-1, f0, f1
    # nonempty pieces, arbitrary arc lengths >= 1), then every single relator move on w (a cyclic subword pi of w with pi q in R is
    # replaced by q^-1): v.  Printed: TWOLAYER lines for v Dehn-reduced, v != u, v not in DR_1(u) (u Dehn-reduced), with the
    # strong-reducedness of u, |pi|, and whether pi is a product of <= 3 pieces (a shell attached to the ladder).
    rng = random.Random(int(sys.argv[2])); nsplit = int(sys.argv[3]); tot = Counter()
    for ln in open(sys.argv[4]):
        f = ln.split()
        if not f or f[0].startswith('#'): continue
        W, tag = f[0], (f[1] if len(f) > 1 else '-')
        R = Rel(W); n = R.n; m = R.m; tot['classes'] += 1; seen = set(); drc = {}
        for _ in range(nsplit):
            r1 = rng.choice(R.R); F0 = rng.randint(1, m); F1 = rng.randint(1, m)
            if n - F0 - F1 - 1 < 1: continue  # (fixed in round 44: earlier the next line raised ValueError here)
            A = rng.randint(1, n - F0 - F1 - 1)
            C1 = n - A - F0 - F1
            f1 = r1[A:A + F1]; f0 = winv(r1[n - F0:])
            if f1 not in R.pieces or f0 not in R.pieces: continue
            a1 = r1[:A]; c1 = winv(r1[A + F1:A + F1 + C1])
            for r2 in R.R:
                if not r2.endswith(winv(f1)) or r2 == r1: continue
                for A2 in range(1, n - F0 - F1):
                    if r2[A2:A2 + F0] != f0: continue
                    C2 = n - A2 - F0 - F1
                    if C2 < 1: continue
                    a2 = r2[:A2]; c2 = winv(r2[A2 + F0:A2 + F0 + C2])
                    u = cyc_reduce(a1 + a2); w = cyc_reduce(c1 + c2)
                    if not u or not w or (u, w) in seen: continue
                    seen.add((u, w)); tot['ladders'] += 1
                    if not R.is_dehn_reduced(u) or proper_power(u): continue
                    tot['ladders, u Dehn-reduced'] += 1
                    cu = canon(u)
                    if cu not in drc:
                        uu, shapes, nM = R.DR(u, None); drc[cu] = set(shapes)
                    D1 = drc[cu]
                    key = ('2P2<n' if 2 * R.P2 < n else '2P2>=n') + ('/u-strong' if not three_sites(R, u) else '/u-3site')
                    N = len(w); ww = w + w
                    for p in range(N):
                        for r in R.byfirst[ww[p]]:
                            la = 0
                            while la < min(N, n) and r[la] == ww[p + la]:
                                la += 1
                                q = r[la:]
                                v = cyc_reduce(winv(q) + ww[p + la:p + N])
                                if not v or not R.is_dehn_reduced(v): continue
                                cv = canon(v); tot[key + ' moves, v Dehn-reduced'] += 1
                                if cv == cu: tot[key + ' moves, v = u'] += 1
                                elif cv in D1: tot[key + ' moves, v in DR1(u)'] += 1
                                if cv == cu or cv in D1: continue
                                k3 = three_sites(R, v)
                                pi = r[:la]
                                # is pi (the attaching path) a product of <= 3 pieces?
                                pos = 0; k = 0
                                while pos < len(pi) and k < 3:
                                    j = pos
                                    while j < len(pi) and R.pref.get(pi[pos:j + 1], 0) >= 2: j += 1
                                    if j == pos: break
                                    pos = j; k += 1
                                shell = pos >= len(pi)
                                tot[key + ' found'] += 1
                                if (cu, cv) in seen: continue
                                seen.add((cu, cv))
                                print('TWOLAYER W %s %s n %d m %d P2 %d P3 %d u %s w %s v %s |pi| %d shell %d (k %d) v-3sites %s' % (
                                    W, key, n, m, R.P2, R.P3, u, w, v, la, int(shell), k, k3[:3]))
                                sys.stdout.flush()
    print('# twolayer:', dict(sorted(tot.items())))
elif mode == 'doublecap':
    # doublecap SEED NSPLIT CLSFILE: two-column ladders u = a1 a2, w = c1 c2 as in 'twolayer'; on w every two-region disc attached
    # along a subword pi = P Q of w (P, Q nonempty): r' = P q3 d'^-1 and r'' = Q d''^-1 q3^-1 in R (q3 nonempty, |d'|, |d''| <= n/2),
    # v = w with pi replaced by d' d'' (then pi = d' d'' in G_W).  This contains the double caps of research/round-44-exact.md §1.3
    # (P = q1 q2, Q = q4 q5).  Printed: DOUBLECAP lines for v Dehn-reduced, v != u, v not in DR_1(u).
    rng = random.Random(int(sys.argv[2])); nsplit = int(sys.argv[3]); tot = Counter()
    for ln in open(sys.argv[4]):
        f = ln.split()
        if not f or f[0].startswith('#'): continue
        W = f[0]
        R = Rel(W); n = R.n; m = R.m; half = n // 2; tot['classes'] += 1; seen = set(); drc = {}
        ends = {}
        for r in R.R:
            for l3 in range(1, m + 1):
                ends.setdefault(winv(r[n - l3:]), []).append(r)       # r'' ends with q3^-1  ->  key q3
        key = ('2P2<n' if 2 * R.P2 < n else '2P2>=n')
        for _ in range(nsplit):
            r1 = rng.choice(R.R); F0 = rng.randint(1, m); F1 = rng.randint(1, m)
            if n - F0 - F1 - 1 < 1: continue  # (fixed in round 44: earlier the next line raised ValueError here)
            A = rng.randint(1, n - F0 - F1 - 1)
            C1 = n - A - F0 - F1
            f1 = r1[A:A + F1]; f0 = winv(r1[n - F0:])
            if f1 not in R.pieces or f0 not in R.pieces: continue
            a1 = r1[:A]; c1 = winv(r1[A + F1:A + F1 + C1])
            for r2 in R.R:
                if not r2.endswith(winv(f1)) or r2 == r1: continue
                for A2 in range(1, n - F0 - F1):
                    if r2[A2:A2 + F0] != f0: continue
                    C2 = n - A2 - F0 - F1
                    if C2 < 1: continue
                    a2 = r2[:A2]; c2 = winv(r2[A2 + F0:A2 + F0 + C2])
                    u = cyc_reduce(a1 + a2); w = cyc_reduce(c1 + c2)
                    if not u or not w or (u, w) in seen: continue
                    seen.add((u, w)); tot['ladders'] += 1
                    if not R.is_dehn_reduced(u) or proper_power(u): continue
                    strong = not three_sites(R, u)
                    kk = key + ('/u-strong' if strong else '/u-3site')
                    tot[kk + ' ladders'] += 1
                    cu = canon(u)
                    if cu not in drc:
                        uu, shapes, nM = R.DR(u, None); drc[cu] = set(shapes)
                    D1 = drc[cu]
                    N = len(w); ww = w + w + w
                    for p in range(N):
                        for r in R.byfirst[ww[p]]:
                            lP = 0
                            while lP < min(N - 1, n - 2) and r[lP] == ww[p + lP]:
                                lP += 1
                                for l3 in range(1, m + 1):
                                    if lP + l3 >= n: break
                                    q3 = r[lP:lP + l3]
                                    if q3 not in R.pieces: continue
                                    dp = winv(r[lP + l3:])
                                    if len(dp) > half: continue
                                    for r2b in ends.get(q3, ()):
                                        lQ = 0
                                        while lQ < min(N - lP, n - l3 - 1) and r2b[lQ] == ww[p + lP + lQ]:
                                            lQ += 1
                                            dpp = winv(r2b[lQ:n - l3])
                                            if len(dpp) > half or not dpp: continue
                                            tot[kk + ' discs'] += 1
                                            v = cyc_reduce(dp + dpp + ww[p + lP + lQ:p + N])
                                            if not v or not R.is_dehn_reduced(v): continue
                                            cv = canon(v); tot[kk + ' discs, v Dehn-reduced'] += 1
                                            if cv == cu: tot[kk + ' discs, v = u'] += 1
                                            elif cv in D1: tot[kk + ' discs, v in DR1(u)'] += 1
                                            if cv == cu or cv in D1 or (cu, cv) in seen: continue
                                            seen.add((cu, cv)); tot[kk + ' found'] += 1
                                            print('DOUBLECAP W %s %s n %d m %d P2 %d P3 %d u %s w %s v %s |P| %d |q3| %d |Q| %d d1 %s d2 %s v-3sites %s'
                                                  % (W, kk, n, m, R.P2, R.P3, u, w, v, lP, l3, lQ, dp, dpp, three_sites(R, v)[:3]))
                                            sys.stdout.flush()
    print('# doublecap:', dict(sorted(tot.items())))
elif mode == 'sites':
    R = Rel(sys.argv[2]); print(three_sites(R, sys.argv[3]), 'm', R.m, 'P2', R.P2, 'P3', R.P3, 'n', R.n)
elif mode in ('census', 'r38', 'nccmp'):
    # census PKFILE LINESFILE TAG: lines/pairs/classes by piece structure (PKFILE = round44_exact_pk output)
    # r38 SCANFILE PKFILE: Round 38's DIFFERENT lines (cap 30 vs 26) by piece structure; R38C7 lines "W s CAP" for the C(7) ones
    # nccmp SMALLBALL BIGBALL PKFILE...: balls at cap L vs a bigger cap: partners <= L only in the bigger ball (= not exact at L),
    #   and the number of Dehn-reduced words <= L in the bigger ball
    import re

    def pkcat(d):
        n = d['n']; P = [0, d['m'], d['P2'], d['P3'], d['P4'], d['P5'], d['P6']]
        if d['pp']: return 'pp'
        if 2 * P[3] < n: return 'P3'
        if P[6] < n: return 'C7-P3/2P2<n' if 2 * P[2] < n else 'C7-P3/2P2>=n'
        return 'notC7/C(%d)' % max(j for j in range(2, 8) if P[j - 1] < n)

    def readpk(fns):
        pk = {}
        for fn in fns:
            for ln in open(fn):
                f = ln.split(); pk[f[1]] = dict(zip(f[2::2], map(int, f[3::2])))
        return pk
    if mode == 'census':
        pk = readpk([sys.argv[2]]); cl = Counter(); cp = Counter(); seen = set()
        cat = {W: pkcat(d) for W, d in pk.items()}
        for ln in open(sys.argv[3]):
            W, s = ln.split(); c = cat[W]; cl[c] += 1
            if (W, s) not in seen: seen.add((W, s)); cp[c] += 1
        cc = Counter(cat.values()); tot = sum(cl.values())
        print('CENSUS', sys.argv[4], 'lines', tot, 'classes', len(pk))
        for c in sorted(cl):
            print('  %-16s lines %8d (%5.1f%%)  pairs %8d  classes %8d' % (c, cl[c], 100.0 * cl[c] / tot, cp[c], cc[c]))
    elif mode == 'r38':
        pk = readpk([sys.argv[3]]); c = Counter(); cd = Counter(); seen = set()
        for ln in open(sys.argv[2]):
            if not ln.startswith('FAMBALLS') or 'DIFFERENT' not in ln: continue
            f = ln.split(); W, s = f[2], f[4]
            k = pkcat(pk[W]); lg = 'start>26' if len(s) > 26 else 'start<=26'
            c[(k, lg)] += 1
            if (W, s) in seen: continue
            seen.add((W, s)); cd[(k, lg)] += 1
            if k.startswith('C7-P3'):
                R = Rel(W); print('R38C7', W, s, max(26, len(s)) + 2 * R.m + 4, k)
        for k in sorted(c): print('R38CLASS %-14s %-10s lines %4d distinct %4d' % (k[0], k[1], c[k], cd[k]))
    else:
        pk = readpk(sys.argv[4:])

        def readball(fn):
            d = {}
            for ln in open(fn):
                if not ln.startswith('BALLW '): continue
                f = ln.split(); d[(f[1], f[2])] = (int(f[3]), int(f[4]), f[6] == '1', set(f[11:]))
            return d
        small, big = readball(sys.argv[2]), readball(sys.argv[3]); cnt = Counter()
        for k in small:
            cs, L, fs, A = small[k]; cb, _, fb, B = big[k]; W = k[0]; cat = pkcat(pk[W]) if W in pk else '?'
            R = Rel(W); ndr = len({canon(w) for w in B if R.is_dehn_reduced(w)})
            cnt['lines'] += 1; cnt['%s lines' % cat] += 1; cnt['%s Dehn-reduced<=L in big ball: %s' % (cat, ndr if ndr < 3 else '>=3')] += 1
            if fs: cnt['small ball at budget'] += 1
            if fb: cnt['big ball at budget'] += 1
            if A - B: cnt['small not subset of big (budget)'] += 1
            if B - A:
                cnt['NOT EXACT at cap L'] += 1
                print('NONEXACT %s W %s s %s cap %d: %d words <= L; cap %d: %d words; extra %s'
                      % (cat, W, k[1], cs, len(A), cb, len(B), ' '.join(sorted(B - A, key=lambda z: (len(z), z))[:6])))
            if ndr >= 2:
                print('MULTIDR %s W %s s %s cap %d full %d Dehn-reduced<=L %s' % (cat, W, k[1], cb, int(fb), ' '.join(sorted(
                    {canon(w) for w in B if R.is_dehn_reduced(w)}, key=lambda z: (len(z), z))[:4])))
        print('# nccmp:', dict(sorted(cnt.items())))
elif mode == 'ballin':
    # ballin LINES L CAPMAX: --ballwords input "W s CAP 300000 L" with c = max(L, |s|), CAP = c (CAPMAX = 0) or min(CAPMAX, c + 2m + 4)
    L, capmax = int(sys.argv[3]), int(sys.argv[4])
    for ln in open(sys.argv[2]):
        f = ln.split()
        if len(f) < 2: continue
        W, s = f[0], f[1]; c = max(L, len(s))
        cap = c if capmax == 0 else min(capmax, c + 2 * Rel(W).m + 4)
        print(W, s, cap, 300000, L)
elif mode == 'r38balls':
    # r38balls SCANFILE: --ballwords inputs (stdout: "small" lines, stderr: "big" lines) for the distinct DIFFERENT lines of Round 38's scan:
    # cap max(26, |s|) and max(30, |s|), budget 300,000, LM 26
    seen = set()
    for ln in open(sys.argv[2]):
        if not ln.startswith('FAMBALLS') or 'DIFFERENT' not in ln: continue
        f = ln.split(); W, s = f[2], f[4]
        if (W, s) in seen: continue
        seen.add((W, s)); c = max(26, len(s))
        print('%s %s %d 300000 26' % (W, s, c)); print('%s %s %d 300000 26' % (W, s, max(30, c)), file=sys.stderr)
elif mode == 'shortestnew':
    # shortestnew SMALLBALL BIGBALL: --mincap input "W s t CAP 3000000" with t = the shortest word <= LM of the bigger ball not in the
    # smaller one (one per line), CAP = the bigger ball's cap
    def readw(fn):
        d = {}
        for ln in open(fn):
            if ln.startswith('BALLW '):
                f = ln.split(); d[(f[1], f[2])] = (int(f[3]), set(f[11:]))
        return d
    A, B = readw(sys.argv[2]), readw(sys.argv[3])
    for k in A:
        new = sorted(B[k][1] - A[k][1], key=lambda z: (len(z), z))
        if new: print(k[0], k[1], new[0], B[k][0], 3000000)
elif mode == 'excess':
    # excess MINCAPOUT PKFILE: joining cap minus max(|s|,|t|) against 2m, by class type (Theorem 3'-type cap test)
    pk = {}
    for ln in open(sys.argv[3]):
        f = ln.split(); pk[f[1]] = dict(zip(f[2::2], map(int, f[3::2])))

    def ccat(d):
        n = d['n']; P = [0, d['m'], d['P2'], d['P3'], d['P4'], d['P5'], d['P6']]
        if 2 * P[3] < n: return 'P3'
        if P[6] < n: return 'C7-P3'
        return 'C(%d)' % max(j for j in range(2, 8) if P[j - 1] < n)
    c = Counter(); worst = []
    for ln in open(sys.argv[2]):
        f = ln.split()
        if not f or f[0] != 'MINCAP': continue
        W, u, v = f[2], f[4], f[6]; d = pk[W]; m = d['m']; k = ccat(d); mc = f[f.index('mincap') + 1]
        if mc.startswith('>'):
            c[(k, 'not joined below CMAX')] += 1; continue
        ex = int(mc) - max(len(u), len(v))
        c[(k, 'excess <= 2m' if ex <= 2 * m else 'EXCESS > 2m')] += 1
        worst.append((ex - 2 * m, ex, W, u, v, 2 * m, int(mc)))
    for k in sorted(c): print('EXCESS', k[0], k[1], c[k])
    for w in sorted(worst, reverse=True)[:8]:
        print('  WORST W %s s %s t %s excess %d 2m %d mincap %d' % (w[2], w[3], w[4], w[1], w[5], w[6]))
    print('# max excess', max(w[1] for w in worst) if worst else None)
elif mode == 'c7dr1':
    # c7dr1 PAIRS MINCAPFILE: for C(7) \ P3 pairs "W s" (selected with the pk data): u = the Dehn reduction of s, whether u is strongly
    # reduced, and |DR_1(s)| (Rel.DR without length bound = ladders/beads + brick walls with Dehn-reduced inner words).  Under
    # Conjecture C7-DR (research/round-44-exact.md §1.5; for 2P2 < n) |DR_1| = 1 would make the component exact for every L (Prop. E0);
    # pairs with |DR_1| >= 2 get --mincap lines "W u0 v CMAX 3000000", CMAX = max(|u0|, |v|) + 2m + 4.  CONDITIONAL, not a certificate.
    mc = open(sys.argv[3], 'w'); cnt = Counter()
    for ln in open(sys.argv[2]):
        f = ln.split()
        if len(f) < 2 or f[0].startswith('#'): continue
        W, s = f[0], f[1]; R = Rel(W)
        if R.pp or R.p3: cnt['skipped (P3 or proper power)'] += 1; continue
        u, shapes, nM = R.DR(s, None)
        key = ('2P2<n' if 2 * R.P2 < R.n else '2P2>=n') + ('/u-strong' if not three_sites(R, u) else '/u-3site')
        k = len(shapes); cnt[key + ' pairs'] += 1; cnt[key + ' |DR1| = %s' % (k if k < 3 else '>=3')] += 1
        if k > 1:
            vs = sorted(shapes, key=lambda v: (len(v), v)); u0 = vs[0]
            for v in vs[1:]:
                mc.write('%s %s %s %d 3000000\n' % (W, u0, v, max(len(u0), len(v)) + 2 * R.m + 4))
            mc.flush()
        if cnt['pairs seen'] % 10000 == 9999: print('# progress', dict(sorted(cnt.items()))); sys.stdout.flush()
        cnt['pairs seen'] += 1
    print('# c7dr1:', dict(sorted(cnt.items())))
elif mode == 'capvertex':
    # capvertex CLSFILE: the local word configuration of a double cap (research/round-44-exact.md §1.3) at its inner vertex x, where
    # the edges q2 (D'|C_{j+1}), q3 (D'|D''), q4 (D''|C_{j+1}) meet; regions read counterclockwise, w left to right, v above w:
    #   r'  = q1 q2 q3 e'        in R, q1, q2, q3 pieces, 1 <= |e'|  <= n/2     (D'  = q1 q2 q3 d'^-1,  d'  = e'^-1 on v)
    #   r'' = q3^-1 q4 q5 e''    in R, q4, q5 pieces,     1 <= |e''| <= n/2     (D'' = q4 q5 d''^-1 q3^-1, d'' = e''^-1 on v)
    #   rC  = q4^-1 q2^-1 g a h  in R, g, h pieces (the rungs f_j, f_{j+1}), 1 <= |a| <= n/2, a not a 3-site (u strongly reduced)
    #   d' d'' without a subword of length > n/2 that is a subword of an element of R (v Dehn-reduced along the cap).
    # Necessary conditions only (the neighbouring columns C_j, C_{j+2} are not built).  Counts per class type; examples printed.
    tot = Counter(); nex = 0
    for ln in open(sys.argv[2]):
        f = ln.split()
        if not f or f[0].startswith('#'): continue
        W = f[0]; R = Rel(W)
        if R.pp or R.p3: continue
        n = R.n; m = R.m; half = n // 2; P = R.pieces; win = half + 1
        key = '2P2<n' if 2 * R.P2 < n else '2P2>=n'
        tot[key + ' classes'] += 1
        def le3(b):
            pos = 0; k = 0
            while pos < len(b) and k < 3:
                j = pos
                while j < len(b) and R.pref.get(b[pos:j + 1], 0) >= 2: j += 1
                if j == pos: return False
                pos = j; k += 1
            return pos >= len(b)
        def is3site(a):
            return any(r.startswith(a) and le3(r[len(a):]) for r in R.byfirst[a[0]])
        def dr_lin(z):
            return all(z[i:i + win] not in R.pref for i in range(len(z) - win + 1))
        cnt = Counter(); drc = {}; seenp = set()
        for r1 in R.R:
            for l1 in range(1, m + 1):
                if r1[:l1] not in P: break
                for l2 in range(1, m + 1):
                    q2 = r1[l1:l1 + l2]
                    if l1 + l2 >= n - 1 or q2 not in P: break
                    for l3 in range(1, m + 1):
                        le1 = n - l1 - l2 - l3
                        if le1 < 1: break
                        q3 = r1[l1 + l2:l1 + l2 + l3]
                        if q3 not in P: break
                        if le1 > half: continue
                        cnt['shells D\''] += 1
                        e1 = r1[l1 + l2 + l3:]; q3i = winv(q3)
                        for r2 in R.byfirst[q3i[0]]:
                            if not r2.startswith(q3i): continue
                            for l4 in range(1, m + 1):
                                q4 = r2[l3:l3 + l4]
                                if l3 + l4 >= n - 1 or q4 not in P: break
                                for l5 in range(1, m + 1):
                                    le2 = n - l3 - l4 - l5
                                    if le2 < 1: break
                                    if r2[l3 + l4:l3 + l4 + l5] not in P: break
                                    if le2 > half: continue
                                    e2 = r2[l3 + l4 + l5:]
                                    if not dr_lin(winv(e1) + winv(e2)): continue
                                    cnt['pairs D\', D\'\''] += 1
                                    pre = winv(q4) + winv(q2); L0 = len(pre)
                                    for r3 in R.byfirst[pre[0]]:
                                        if not r3.startswith(pre): continue
                                        cnt['... with q2 q4 a relator subword'] += 1
                                        for lg in range(1, m + 1):
                                            if L0 + lg >= n - 1 or r3[L0:L0 + lg] not in P: break
                                            for lh in range(1, m + 1):
                                                la = n - L0 - lg - lh
                                                if la < 1: break
                                                if la > half or r3[n - lh:] not in P: continue
                                                a = r3[L0 + lg:n - lh]
                                                cnt['... and a 4-site a <= n/2'] += 1
                                                if is3site(a): continue
                                                cnt['... a not a 3-site (full local configuration)'] += 1
                                                # close it with a two-column ladder: C_j = C_{j+2}, relator rj = g^-1 q1^-1 c'^-1 q5^-1 h^-1 aj,
                                                # u = a aj, v = d' d'' c' (w = c_{j+1} c_j, c_j = q5 c' q1, c_{j+1} = q2 q4)
                                                q1 = r1[:l1]; q5 = r2[l3 + l4:l3 + l4 + l5]; g = r3[L0:L0 + lg]; h = r3[n - lh:]
                                                pre2 = winv(g) + winv(q1); mid = winv(q5) + winv(h)
                                                # necessary for ANY ladder closure: the vertices y (C_j, D', C_{j+1}) and z (C_{j+1}, D'', C_{j+2})
                                                ys = len(pre2) < n and pre2 in R.pref; zs = len(mid) < n and mid in R.pref
                                                cnt['... vertex y possible (g^-1 q1^-1 a relator subword)'] += ys
                                                cnt['... vertex z possible (q5^-1 h^-1 a relator subword)'] += zs
                                                cnt['... both y and z possible'] += ys and zs
                                                for r4 in R.byfirst[pre2[0]]:
                                                    if not r4.startswith(pre2): continue
                                                    for k in range(len(pre2), n - len(mid)):
                                                        if r4[k:k + len(mid)] != mid: continue
                                                        aj = r4[k + len(mid):]
                                                        cp = winv(r4[len(pre2):k])
                                                        u = cyc_reduce(a + aj); v = cyc_reduce(winv(e1) + winv(e2) + cp)
                                                        cnt['two-column closures'] += 1
                                                        if not u or not v or proper_power(u) or not R.is_dehn_reduced(u) or three_sites(R, u): continue
                                                        cnt['two-column closures, u strongly reduced'] += 1
                                                        if not R.is_dehn_reduced(v): continue
                                                        cnt['two-column closures, u strongly reduced, v Dehn-reduced'] += 1
                                                        cu = canon(u); cv = canon(v)
                                                        if cu not in drc: drc[cu] = set(R.DR(u, None)[1])
                                                        if cv == cu or cv in drc[cu]:
                                                            cnt['... v = u or v in DR1(u)'] += 1; continue
                                                        cnt['... v outside DR1(u) (DOUBLECAP found)'] += 1
                                                        if (cu, cv) not in seenp:
                                                            seenp.add((cu, cv))
                                                            print('CAPCLOSED W %s %s n %d m %d P2 %d P3 %d u %s v %s (q1..q5 %s %s %s %s %s, g %s h %s, a %s aj %s)' % (
                                                                W, key, n, m, R.P2, R.P3, u, v, q1, q2, q3, q4, q5, g, h, a, aj))
                                                            sys.stdout.flush()
                                                if nex < 30:
                                                    nex += 1
                                                    print('CAPVERTEX W %s %s n %d m %d P2 %d P3 %d: r1 %s (q1 q2 q3 = %s %s %s) r2 %s (q4 q5 = %s %s) rC %s (g %s a %s h %s)' % (
                                                        W, key, n, m, R.P2, R.P3, r1, r1[:l1], q2, q3, r2, q4, r2[l3 + l4:l3 + l4 + l5], r3, r3[L0:L0 + lg], a, r3[n - lh:]))
                                                    sys.stdout.flush()
        for k, v in cnt.items(): tot[key + ' ' + k] += v
        if cnt['... a not a 3-site (full local configuration)']: tot[key + ' classes with a full local configuration'] += 1
    print('# capvertex:', dict(sorted(tot.items())))
elif mode == 'pycheck':
    # pycheck MINCAPOUT: independent Python check of `open42 --mincap` lines (forward moves = multiplication by a cyclic conjugate of
    # a relator, then cyclic reduction; valid while cap < shortest ball word + |W| + 2): v is not in the ball of u at cap K-1 but is at K
    ok = tot = 0
    for ln in open(sys.argv[2]):
        f = ln.split()
        if not f or f[0] != 'MINCAP' or f[f.index('mincap') + 1].startswith('>'): continue
        W, u, v = f[2], f[4], f[6]; R = Rel(W); cap = int(f[f.index('mincap') + 1]); tot += 1; res = {}
        for c in (cap - 1, cap):
            ball = {canon(u)}; queue = [u]; minlen = len(u)
            while queue:
                z = queue.pop()
                for i in range(len(z)):
                    rz = z[i:] + z[:i]
                    for r in R.R:
                        t = cyc_reduce(rz + r)
                        if 0 < len(t) <= c:
                            ct = canon(t)
                            if ct not in ball:
                                ball.add(ct); queue.append(t); minlen = min(minlen, len(t))
            assert c < minlen + R.n + 2, 'B-moves possible'
            res[c] = canon(v) in ball
        good = (not res[cap - 1] or cap - 1 < max(len(u), len(v))) and res[cap]; ok += good
        print('PYCHECK W %s u %s v %s: cap %d %s, cap %d %s, v Dehn-reduced %s' % (W, u, v, cap - 1, res[cap - 1], cap, res[cap],
                                                                               R.is_dehn_reduced(v)))
    print('# pycheck: %d of %d joining caps confirmed' % (ok, tot))
elif mode == 'ballpy':
    # ballpy BALLFILE MAXN: independent Python recomputation of `open42 --ballwords` balls (same forward moves as pycheck; only for
    # lines with at most MAXN words and cap < shortest ball word + |W| + 2, where no other move can stay under the cap)
    cnt = Counter(); maxn = int(sys.argv[3])
    for ln in open(sys.argv[2]):
        if not ln.startswith('BALLW '): continue
        f = ln.split(); W, s, cap, L, full, nw = f[1], f[2], int(f[3]), int(f[4]), f[6] == '1', int(f[8]); words = f[11:]
        cnt['lines'] += 1
        if full or nw > maxn: cnt['skipped (budget or size)'] += 1; continue
        R = Rel(W); ball = {canon(s)}; queue = [s]; minlen = len(s)
        while queue:
            z = queue.pop()
            for i in range(len(z)):
                rz = z[i:] + z[:i]
                for r in R.R:
                    t = cyc_reduce(rz + r)
                    if 0 < len(t) <= cap:
                        ct = canon(t)
                        if ct not in ball:
                            ball.add(ct); queue.append(t); minlen = min(minlen, len(t))
        if cap >= minlen + R.n + 2: cnt['skipped (cap too large for forward moves)'] += 1; continue
        mine = {w for w in ball if len(w) <= L}; theirs = {canon(w) for w in words}
        ok = len(ball) == nw and mine == theirs; cnt['agree' if ok else 'DISAGREE'] += 1
        if not ok: print('BALLPY DISAGREE W %s s %s cap %d: open42 %d words (%d <= L), Python %d words (%d <= L)'
                         % (W, s, cap, nw, len(theirs), len(ball), len(mine)))
    print('# ballpy:', dict(sorted(cnt.items())))
elif mode == 'newpairs':
    # newpairs SMALLBALL BIGBALL CMAX: --mincap input "W s t CMAX 3000000" for the words t <= L of the bigger ball not in the smaller
    def readw(fn):
        d = {}
        for ln in open(fn):
            if ln.startswith('BALLW '):
                f = ln.split(); d[(f[1], f[2])] = set(f[11:])
        return d
    A, B = readw(sys.argv[2]), readw(sys.argv[3])
    for k in A:
        for t in sorted(B[k] - A[k], key=lambda z: (len(z), z)):
            print(k[0], k[1], t, int(sys.argv[4]), 3000000)
