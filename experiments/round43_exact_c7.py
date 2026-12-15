#!/usr/bin/env python3
"""Round 43, track exact, Question 2: C(7) lines that are not P3 and whose Dehn reduction has a 3-site.

A 3-site of a cyclic word z is a cyclic subword a of z such that some element r = a b of R (rotations of W, W^-1) has b a product of
at most 3 nonempty pieces (round42_exact_c7test.three_sites, copied below).  Under P3 every 3-site is longer than |W|/2, so a
Dehn-reduced word is 3-reduced; for C(7) \\ P3 classes a Dehn-reduced word can have 3-sites, and the one-layer enumeration of Theorem DR
(b) (round41_exact_dr.Rel.DR) is not known to be complete for them (round-43-exact.md section 2).

modes:
  scan SIG N SEED L CAPADD > lines   N random component lines (W, s) of the signature SIG (C lines) are examined; for every C(7) \\ P3,
                                     non-proper-power class the Dehn reduction u of s is computed and its 3-sites listed.  Printed:
                                     "W s CAP BUDGET L" (open42 --ballwords input, CAP = max(L, |s|) + 2m + CAPADD) for the lines whose u
                                     has a 3-site; statistics on stderr.
  scanall SIG K L CAPADD [NMAX] > lines   the same for the first NMAX (default all) component lines, prefiltered by a necessary condition: a 3-site of the Dehn
                                     reduction u (|u| <= |s|) has length >= n - P3 >= K... is only possible if s shares a cyclic
                                     subword of length K with W or W^-1 (used with K = 6: every 3-site met has length >= 6; the
                                     prefilter is applied to s, so it is exact only for lines with u = s, which are reported separately)
  prefcheck SIG K NMAX               exactness of the scanall prefilter on the first NMAX component lines: every line failing it whose class
                                     is C(7) \\ P3 must have n - P3 >= K (then u = s and u has no 3-site)
  sites W z                          the 3-sites of z (arc length, complement length, start)
  compare BALLFILE L                 as round42_exact_c7test.py compare, and in addition the 3-sites of every ball-only word
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, canon, cyc_reduce
from collections import Counter


def Pk(R, k):
    n = R.n; best = 0
    for r in R.R:
        rr = r + r + r
        for start in range(n):
            pos = start
            for _ in range(k):
                j = pos
                while j < start + n and R.pref.get(rr[pos:j + 1], 0) >= 2: j += 1
                if j == pos: break
                pos = j
            best = max(best, pos - start)
    return best


def three_sites(R, z):
    """(arc length, complement length, start) of the cyclic subwords a of z that are complements (in an element of R) of a product of
    <= 3 nonempty pieces (greedy piece factorisation of the complement, as in round42_exact_c7test.three_sites)"""
    n = R.n; N = len(z); zz = z + z; out = []
    for p in range(N):
        for r in R.byfirst[zz[p]]:
            la = 0
            while la < min(N, n) and r[la] == zz[p + la]: la += 1
            for l in range(1, la + 1):
                b = r[l:]; pos = 0; k = 0
                while pos < len(b) and k < 3:
                    j = pos
                    while j < len(b) and R.pref.get(b[pos:j + 1], 0) >= 2: j += 1
                    if j == pos: break
                    pos = j; k += 1
                if pos >= len(b) and len(b) > 0: out.append((l, len(b), p))
    return out


mode = sys.argv[1]
if mode == 'scan':
    sig, N, seed, L, capadd = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    rng = random.Random(seed); lines = []
    for ln in open(sig):
        if ln.startswith('C '):
            f = ln.split(); lines.append((f[2], f[3]))
    rng.shuffle(lines); del lines[N:]; cnt = Counter()
    for W, s in lines:
        R = Rel(W); c7 = Pk(R, 6) < R.n      # no cache of Rel objects (memory)
        cnt['lines'] += 1
        if R.pp or R.p3 or not c7: continue
        cnt['C(7) not P3'] += 1
        u = R.dehn_reduce(s)
        st = three_sites(R, u)
        if not st: cnt['u 3-reduced'] += 1; continue
        cnt['u has a 3-site'] += 1
        if any(b > a for a, b, p in st): cnt['u has a lengthening 3-site'] += 1
        cap = max(L, len(s)) + 2 * R.m + capadd
        if cap > 60: cnt['cap > 60'] += 1; continue
        print(W, s, cap, 400000, L)
        print('# SITE W %s s %s u %s m %d P2 %d P3 %d n %d sites %s' % (W, s, u, R.m, R.P2, R.P3, R.n, st[:6]), file=sys.stderr)
        sys.stderr.flush()
    print('# scan:', dict(cnt), file=sys.stderr)
elif mode == 'scanall':
    from round41_exact_dr import winv
    sig, K, L, capadd = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    nmax = int(sys.argv[6]) if len(sys.argv) > 6 else None
    cnt = Counter(); seen = set()
    for ln in open(sig):
        if not ln.startswith('C '):
            continue
        if nmax is not None and cnt['lines'] >= nmax:
            break
        f = ln.split(); W, s = f[2], f[3]
        cnt['lines'] += 1
        ss = s + s[:K - 1]
        WW = W + W + winv(W) + winv(W) + W[:0]
        if not any(ss[i:i + K] in WW for i in range(len(s))):
            continue
        cnt['prefilter passed'] += 1
        if (W, s) in seen:
            continue
        seen.add((W, s))
        R = Rel(W)
        if R.pp or R.p3 or not Pk(R, 6) < R.n:
            continue
        cnt['C(7) not P3 (prefiltered)'] += 1
        u = R.dehn_reduce(s)
        if u != s: cnt['u != s (prefilter not exact)'] += 1
        st = three_sites(R, u)
        if not st:
            continue
        cnt['u has a 3-site'] += 1
        cap = max(L, len(s)) + 2 * R.m + capadd
        if cap > 60: cnt['cap > 60'] += 1; continue
        print(W, s, cap, 400000, L); sys.stdout.flush()
        print('# SITE W %s s %s u %s m %d P2 %d P3 %d n %d sites %s' % (W, s, u, R.m, R.P2, R.P3, R.n, st[:6]), file=sys.stderr)
        sys.stderr.flush()
    print('# scanall:', dict(cnt), file=sys.stderr)
elif mode == 'prefcheck':
    from round41_exact_dr import winv
    sig, K, nmax = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    cnt = Counter(); seen = {}
    for ln in open(sig):
        if not ln.startswith('C '):
            continue
        if cnt['lines'] >= nmax:
            break
        f = ln.split(); W, s = f[2], f[3]; cnt['lines'] += 1
        ss = s + s[:K - 1]; WW = W + W + winv(W) + winv(W)
        if any(ss[i:i + K] in WW for i in range(len(s))):
            continue
        cnt['failed prefilter'] += 1
        if W not in seen:
            R = Rel(W)
            seen[W] = (not R.pp and not R.p3 and Pk(R, 6) < R.n, R.n - R.P3)
        c7, gap = seen[W]
        if c7:
            cnt['C(7) not P3'] += 1
            cnt['min n-P3'] = min(cnt.get('min n-P3', 99), gap)
            if gap < K: cnt['n-P3 < K (prefilter not exact)'] += 1
    print('# prefilter check:', dict(cnt))
elif mode == 'sites':
    R = Rel(sys.argv[2]); print(three_sites(R, sys.argv[3]), 'm', R.m, 'P2', R.P2, 'P3', R.P3, 'n', R.n)
elif mode == 'compare':
    L = int(sys.argv[3]); tot = Counter()
    for ln in open(sys.argv[2]):
        if not ln.startswith('BALLW '): continue
        f = ln.split(); W, s, cap, full, words = f[1], f[2], int(f[3]), f[6] == '1', f[11:]
        R = Rel(W); tot['lines'] += 1
        A = {canon(w): w for w in words if len(w) <= L and R.is_dehn_reduced(w)}
        u, shapes, nM = R.DR(s, L); B = set(shapes)
        onlyA, onlyB = set(A) - B, B - set(A)
        tot['ball-only lines' if onlyA else 'ball subset of enumeration'] += 1
        if onlyB: tot['enumerated not in ball'] += 1
        if full: tot['ball at budget'] += 1
        ex = ''
        if onlyA:
            ex = ' BALL-ONLY ' + ' '.join('%s[3-sites %d]' % (A[c], len(three_sites(R, A[c]))) for c in sorted(onlyA)[:5])
        print('C7SITE W %s s %s cap %d full %d m %d P2 %d P3 %d n %d: Dehn-reduced<=L ball %d enumerated %d ball-only %d enum-only %d; '
              'u %s 3-sites %s%s' % (W, s, cap, int(full), R.m, R.P2, R.P3, R.n, len(A), len(B), len(onlyA), len(onlyB), u,
                                     three_sites(R, u)[:4], ex))
    print('# c7 compare:', dict(tot))
