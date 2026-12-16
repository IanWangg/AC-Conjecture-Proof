#!/usr/bin/env python3
"""Round 45, track exact: the two-layer enumeration DR_2 for C(7) \\ P3 classes (research/round-45-exact.md).

Notation as in Rounds 38-44 (round41_exact_dr.py): W cyclically reduced, not a proper power, n = |W|, R = rotations of W and W^-1,
pieces, m, P_k; Dehn-reduced = no cyclic subword longer than n/2 that is a subword of an element of R; a k-site of z is a cyclic subword a
with a.p in R, p a product of <= k pieces; strongly reduced = Dehn-reduced and no 3-site.  DR_1(u) = {u} u Lad(u) u Brick(u) (Round 41).

New here (Theorem S of the report):
  * a *core* of u is the inner word w = c_1 ... c_J of an annular ladder (or bead chain) on u, with the J junctions of w (the points
    where the rungs end) -- arcs on u at most n/2, inner edges c_i of ANY length (a covered column may have |c_i| > n/2);
  * a *strip* on a core w is a one-layer disc diagram attached along an arc pi = pi_1 ... pi_t of w (not all of w):
    regions r_s = pi_s g_s delta_s^-1 g_{s-1}^-1 in R (read from the first letter of pi_s), g_0 = g_t = empty, g_1..g_{t-1} nonempty
    pieces, 1 <= |delta_s| <= n/2, and every closed segment [l_{s-1}, l_s] contains at most one junction of w (the covering lemma:
    a column of the core covered by one region alone would be a 3-site of u); its result is v = w[pi -> delta_1 ... delta_t];
  * a *layer* on a core w is the same all the way round w (an annular one-layer diagram: straddlers and fan shells).
DR_2(u) = DR_1(u) u {Dehn-reduced results of strips and layers on the cores of u}.  Every word produced is conjugate to u in G_W
(sound by construction: pi_s = g_{s-1} delta_s g_s^-1 in G_W).  Theorem S (report section 1, proof sketch): for C(7) with 2P_2 < n,
u strongly reduced, every Dehn-reduced partner v with |v| < 3(n - P_3) joined to u by a non-singular diagram is in DR_2(u).

modes:
  info W s [LMAX]                      DR_1 and DR_2 of the Dehn reduction of s, by shape
  pairs FILE                           FILE lines "W u v ..." (e.g. results/round44_exact_twolayer.txt TWOLAYER / CAPCLOSED lines):
                                       is v in DR_1(u)? in DR_2(u)? (with the shape that produced it)
  compare BALLFILE                     `open42 --ballwords` output on lines "W u CAP BUDGET LM": Dehn-reduced ball words <= LM against
                                       DR_2(u) <= LM (both inclusions); BALL-ONLY words are Dehn-reduced partners outside DR_2
  lines LINES SEED N L CAPADD KIND     N random closure lines "W s" (C(7) \\ P3, KIND = lt (2P2 < n) / ge / any) as --ballwords input
                                       "W u CAP BUDGET LM", u = Dehn reduction of s, LM = max(L, |u|), CAP = LM + 2m + CAPADD (<= 60)
  certify LINES L [K NCHUNK]           Theorem S certificate for closure lines "W s" at cap L (see the report, sections 1.6, 2.3)
  nccmp PAIRS LINES SMALL BIG          non-C(7) lines: balls at cap max(L, |s|) vs cap + 4 (report section 3)
environment: TLIM = seconds per (W, u) in compare / certify (default 60 / 20); DR2SING=1 = cores with empty rungs (degree-4 vertices
of u) and copy segments (one-layer beads), slower.
Status of Theorem S (report section 1): the defect budget and the core lemma (a), (b) are proved; the strip / layer classification
is a proof sketch; empty rungs and singular diagrams are open (covered by DR2SING=1 only for empty rungs and one-layer beads).
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round41_exact_dr import Rel, canon, cyc_reduce, winv, proper_power
from collections import Counter


def three_sites(R, z, kmax=3):
    """cyclic subwords a of z with a.b in R, b a product of <= kmax nonempty pieces (greedy factorisation; as Round 44)"""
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


def cores(R, z, topmax=None, singular=True, maxcores=200000, botmax=None, maxlong=None, longthr=None):
    """annular ladders / bead chains on the cyclic word z (as Rel.GL, arcs on z of length 1..topmax, sides pieces (empty only at bead
    corners), inner edges c_i of length 1..n-1): returns a dict w -> (junction set, forbidden set) for the cores whose concatenated inner
    word w is cyclically reduced; junctions = the positions of w between consecutive parts, forbidden = interior positions of copy
    segments (arcs common to u and v; a strip may not cover them)"""
    n = R.n; N = len(z); zz = z + z; m = R.m; pieces = R.pieces
    if topmax is None: topmax = n // 2
    if botmax is None: botmax = min(n - 1, max(n // 2 + m, 4 * m))  # Theorem S: strip end columns <= n/2 + m, covered columns <= 4m
    if longthr is None: longthr = n // 2
    if maxlong is None: maxlong = 2 if 2 * m <= longthr else N + 1   # columns longer than longthr: strip ends / fan columns only
    smin = 0 if singular else 1
    out = {}

    def emit(parts, kinds):
        parts = [winv(p[0][p[1]:p[1] + p[2]]) if isinstance(p, tuple) else p for p in parts]
        w = ''.join(parts)
        if not w or cyc_reduce(w) != w or len(out) >= maxcores: return
        jn = set(); fb = set(); p = 0
        for c, k in zip(parts, kinds):
            jn.add(p % len(w))
            if k == 'copy':
                for i in range(1, len(c)): fb.add((p + i) % len(w))
            p += len(c)
        key = w
        if key not in out: out[key] = (frozenset(jn), frozenset(fb), tuple(len(c) for c, k in zip(parts, kinds) if k == 'col'))

    def dfs(pos, consumed, fl, first_fl, parts, kinds, after_copy=False, nlong=0):
        if consumed == N:
            if fl == first_fl: emit(parts, kinds)
            return
        rest = N - consumed
        if singular and fl == '' and not after_copy:
            for k in range(1, rest + 1):
                if consumed + k == N:
                    if first_fl == '': emit(parts + [zz[pos:pos + k]], kinds + ['copy'])
                else:
                    dfs(pos + k, consumed + k, '', first_fl, parts + [zz[pos:pos + k]], kinds + ['copy'], True, nlong)
        flinv = winv(fl); lfl = len(fl)
        for r in R.byfirst[zz[pos]]:
            if lfl and not r.endswith(flinv): continue
            la = 0; lim = min(topmax, rest, n - lfl)
            while la < lim and r[la] == zz[pos + la]:
                la += 1
                for lfr in range(smin, m + 1):
                    lc = n - la - lfr - lfl
                    if lc < 1 or lc > botmax: continue
                    nl = nlong + (lc > longthr)
                    if nl > maxlong: continue
                    fr = r[la:la + lfr]
                    if lfr and fr not in pieces: continue
                    dfs(pos + la, consumed + la, fr, first_fl, parts + [(r, la + lfr, lc)], kinds + ['col'], False, nl)

    for p in range(N):
        for r in R.byfirst[zz[p]]:
            for lfl in range(smin, m + 1):
                fl = winv(r[n - lfl:]) if lfl else ''
                if lfl and fl not in pieces: continue
                la = 0; lim = min(topmax, N, n - lfl)
                while la < lim and r[la] == zz[p + la]:
                    la += 1
                    for lfr in range(smin, m + 1):
                        lc = n - la - lfr - lfl
                        if lc < 1 or lc > botmax: continue
                        fr = r[la:la + lfr]
                        if lfr and fr not in pieces: continue
                        dfs(p + la, la, fr, fl, [(r, la + lfr, lc)], ['col'], False, int(lc > longthr))
    return out


def strips(R, w, jn, fb, botmax=None, maxt=None, L=None):
    """results v of all strips on the cyclic core word w (junction set jn, forbidden set fb): one-layer disc diagrams attached along an
    arc pi of w (|pi| < |w|), regions r_s = pi_s g_s delta_s^-1 g_{s-1}^-1 in R (g_0 = g_t = empty, other sides nonempty pieces,
    1 <= |delta_s| <= botmax), at most one junction in every closed segment; returns {v: t}"""
    n = R.n; N = len(w); m = R.m; pieces = R.pieces
    if botmax is None: botmax = n // 2
    out = {}
    # with |v| <= L: v = (w outside pi) + delta_1 ... delta_t, |delta_1|, |delta_t| >= n - P3 (end 3-shells), |delta_s| >= 1
    lam = None if L is None else L - 2 * (n - R.P3)
    if lam is not None and lam < 0: return out
    for a0 in range(N):
        ww = w[a0:] + w[:a0]
        J = sorted(((j - a0) % N) for j in jn)
        Jset = set(J)
        F = set(((f - a0) % N) for f in fb)
        if 0 in F: continue

        def njn(lo, hi):     # junctions in the closed interval [lo, hi] (positions of ww; hi < N; position N would be 0 again)
            return sum(1 for j in J if lo <= j <= hi)

        def dfs(pos, gp, parts, dl=0):
            if maxt is not None and len(parts) >= maxt: return
            if L is not None and dl + (n - R.P3) * (1 if parts else 2) > L: return   # reserve the last end shell
            gpinv = winv(gp); lgp = len(gp)
            for r in R.byfirst[ww[pos]]:
                if lgp and not r.endswith(gpinv): continue
                la = 0; lim = min(N - 1 - pos, n - lgp - 1)
                while la < lim and r[la] == ww[pos + la]:
                    la += 1
                    end = pos + la
                    if any((pos < f < end) for f in F): break
                    nj = njn(pos, end)
                    if nj > 1: break
                    inner = [j for j in J if pos < j < end]
                    if inner:
                        jj = inner[0]
                        if ww[pos:jj] not in pieces or ww[jj:end] not in pieces: continue
                    elif ww[pos:end] not in pieces:
                        break
                    # end the strip here (g_t empty)
                    ld = n - la - lgp
                    if 1 <= ld <= botmax and (L is None or (N - end <= lam and dl + ld + N - end <= L)):
                        d = winv(r[la:la + ld])
                        v = cyc_reduce(''.join(parts) + d + ww[end:])
                        if v and v not in out: out[v] = len(parts) + 1
                    # continue with a nonempty side g_s
                    for lg in range(1, m + 1):
                        ld = n - la - lg - lgp
                        if ld < 1: break
                        if ld > botmax: continue
                        g = r[la:la + lg]
                        if g not in pieces: continue
                        d = winv(r[la + lg:la + lg + ld])
                        if end < N - 1:
                            dfs(end, g, parts + [d], dl + ld)
        dfs(0, '', [])
    return out


def layers(R, w, jn, fb, botmax=None, L=None):
    """annular one-layer diagrams on the cyclic core word w: segments with at most one junction in each closed segment, nonempty piece
    sides, arcs 1..botmax on the inner side; copy segments are not allowed (a layer covers all of w); returns the set of inner words"""
    if fb: return set()
    n = R.n; N = len(w); m = R.m; pieces = R.pieces; ww = w + w
    if botmax is None: botmax = n // 2
    J = sorted(jn); out = set()

    def njn(lo, hi):     # junctions of w in the closed cyclic interval [lo, hi] (absolute positions, hi - lo < N)
        return sum(1 for j in J for k in (j, j + N, j + 2 * N) if lo <= k <= hi)

    def segpieces(lo, hi):   # the segments of ww[lo:hi] between junctions are pieces
        cuts = sorted(set([lo, hi] + [k for j in J for k in (j, j + N, j + 2 * N) if lo < k < hi]))
        return all(ww[a:b] in pieces for a, b in zip(cuts, cuts[1:]))

    def dfs(start, pos, gp, g0, parts, dl=0):
        if L is not None and dl > L: return
        consumed = pos - start
        if consumed == N:
            if gp == g0: out.add(cyc_reduce(''.join(parts)))
            return
        gpinv = winv(gp); lgp = len(gp)
        for r in R.byfirst[ww[pos]]:
            if not r.endswith(gpinv): continue
            la = 0; lim = min(N - consumed, n - lgp - 1)
            while la < lim and r[la] == ww[pos + la]:
                la += 1
                if njn(pos, pos + la) > 1: break
                if not segpieces(pos, pos + la): continue
                for lg in range(1, m + 1):
                    ld = n - la - lg - lgp
                    if ld < 1: break
                    if ld > botmax: continue
                    g = r[la:la + lg]
                    if g not in pieces: continue
                    if pos + la - start == N and g != g0: continue
                    dfs(start, pos + la, g, g0, parts + [winv(r[la + lg:la + lg + ld])], dl + ld)

    for p in range(N):          # first segment starts at p; its left side g0 is the end of r
        for r in R.byfirst[ww[p]]:
            for lg0 in range(1, m + 1):
                g0 = winv(r[n - lg0:])
                if g0 not in pieces: continue
                la = 0; lim = min(N, n - lg0 - 1)
                while la < lim and r[la] == ww[p + la]:
                    la += 1
                    if njn(p, p + la) > 1: break
                    if not segpieces(p, p + la): continue
                    for lg in range(1, m + 1):
                        ld = n - la - lg - lg0
                        if ld < 1: break
                        if ld > botmax: continue
                        g = r[la:la + lg]
                        if g not in pieces: continue
                        if la == N and g != g0: continue
                        dfs(p, p + la, g, g0, [winv(r[la + lg:la + lg + ld])], ld)
    return out


def DR2(R, s, Lmax=None, withlayers=True, maxcores=200000, singular=False):
    """DR_1 (round41_exact_dr.Rel.DR) plus strips and layers on the ladder/bead cores of u; returns u, {canon v: set of shapes}, info"""
    u, shapes, nM = R.DR(s, None)
    shapes = {k: set(v) for k, v in shapes.items()}
    n, m = R.n, R.m
    # column bounds (report section 1.5): strip cores -- untouched columns total <= lam = Lmax - 2(n - P3), end columns <= lam + m
    # (<= lam + 2m when the strip wraps round), middle columns <= 2m, at most 2 columns longer than max(lam, 2m); layer cores --
    # columns <= a_C m with sum(a_C - 2) <= 2: all <= 4m, at most 2 longer than 2m
    if Lmax is None:
        C = cores(R, u, maxcores=maxcores, singular=singular)
        sok = lok = lambda cl: True
    else:
        lam = Lmax - 2 * (n - R.P3)
        bs = min(n - 1, lam + 2 * m) if lam >= 0 else 0
        bl = min(n - 1, 4 * m)
        C = cores(R, u, maxcores=maxcores, singular=singular, botmax=max(bs, bl), longthr=max(lam, 2 * m), maxlong=2)

        def sok(cl):
            return lam >= 0 and max(cl) <= bs and sum(1 for c in cl if c > max(lam, 2 * m)) <= 2

        def lok(cl):
            return max(cl) <= bl and sum(1 for c in cl if c > 2 * m) <= 2
    info = Counter(); info['cores'] = len(C)
    for w, (jn, fb, cl) in C.items():
        if sok(cl):
            info['strip cores'] += 1
            for v, t in strips(R, w, jn, fb, L=Lmax).items():
                if Lmax is not None and len(v) > Lmax: continue
                if not R.is_dehn_reduced(v): continue
                shapes.setdefault(canon(v), set()).add('strip%d' % min(t, 9))
        if withlayers and lok(cl):
            info['layer cores'] += 1
            for v in layers(R, w, jn, fb, L=Lmax):
                if not v or (Lmax is not None and len(v) > Lmax): continue
                if not R.is_dehn_reduced(v): continue
                shapes.setdefault(canon(v), set()).add('layer')
    if Lmax is not None:
        shapes = {k: v for k, v in shapes.items() if len(k) <= Lmax}
    return u, shapes, info


def Pk(R, K):
    """P_K: the longest product of K pieces inside an element of R (greedy factorisation, as Rel.__init__ for K <= 4)"""
    n = R.n; best = 0
    for r in R.R:
        rr = r + r + r; pos = 0
        for k in range(1, K + 1):
            j = pos
            if pos < n:
                while j < pos + n and R.pref[rr[pos:j + 1]] >= 2: j += 1
            pos = min(n, j)
        best = max(best, pos)
    return best


def pkcat(R):
    if R.pp: return 'pp'
    if R.p3: return 'P3'
    return '2P2<n' if 2 * R.P2 < R.n else '2P2>=n'


if __name__ == '__main__':
    mode = sys.argv[1]
    SING = os.environ.get('DR2SING', '0') == '1'   # cores with empty rungs (degree-4 vertices of u) and copy segments (beads)
    if mode == 'info':
        R = Rel(sys.argv[2]); L = int(sys.argv[4]) if len(sys.argv) > 4 else None
        u, shapes, info = DR2(R, sys.argv[3], L)
        print('n', R.n, 'm', R.m, 'P2', R.P2, 'P3', R.P3, 'P4', R.P4, pkcat(R), 'u', u, 'strong', strongly_reduced(R, u), dict(info))
        for v, sh in sorted(shapes.items(), key=lambda kv: (len(kv[0]), kv[0])):
            print(len(v), v, sorted(sh))
    elif mode == 'pairs':
        tot = Counter()
        for ln in open(sys.argv[2]):
            f = ln.split()
            if not f or f[0] not in ('TWOLAYER', 'CAPCLOSED'): continue
            W = f[2]; u = f[f.index('u') + 1]; v = f[f.index('v') + 1]
            R = Rel(W); cv = canon(v)
            u0, sh1, _ = R.DR(u, None)
            in1 = cv in sh1
            u2, sh2, info = DR2(R, u, None)
            in2 = cv in sh2
            key = '%s %s' % (f[0], pkcat(R))
            tot[key + ' pairs'] += 1; tot[key + ' in DR1'] += in1; tot[key + ' in DR2'] += in2
            print('PAIR %s W %s u %s v %s |v| %d strong %d: in DR1 %d, in DR2 %d %s cores %d'
                  % (key.replace(' ', '/'), W, u, v, len(v), int(strongly_reduced(R, u)), in1, in2,
                     sorted(sh2.get(cv, [])), info['cores']))
            sys.stdout.flush()
        print('# pairs:', dict(sorted(tot.items())))
    elif mode == 'lines':
        fn, seed, N, L, capadd, kind = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
        rng = random.Random(seed); lines = [ln.split()[:2] for ln in open(fn)]; rng.shuffle(lines); got = 0; cache = {}
        for W, s in lines:
            if got >= N: break
            if W not in cache:
                R = Rel(W); cache[W] = R
            R = cache[W]
            if R.pp or R.p3: continue
            if Pk(R, 6) >= R.n: continue          # not C(7)
            c = pkcat(R)
            if kind == 'lt' and c != '2P2<n': continue
            if kind == 'ge' and c != '2P2>=n': continue
            u = R.dehn_reduce(s)
            LM = max(L, len(u)) if L > 0 else max(len(u), 3 * (R.n - R.P3) - 1)   # L = 0: the whole range sigma <= 2 of Theorem S
            cap = LM + 2 * R.m + capadd
            if cap > 60: continue
            got += 1
            print(W, u, cap, 400000, LM)
    elif mode == 'compare':
        tot = Counter()
        TLIM = int(os.environ.get('TLIM', '60'))
        import signal

        class Timeout(Exception): pass

        def _alarm(sig, frame): raise Timeout()
        signal.signal(signal.SIGALRM, _alarm)
        for ln in open(sys.argv[2]):
            if not ln.startswith('BALLW '): continue
            f = ln.split(); W, u0, cap, LM, full, words = f[1], f[2], int(f[3]), int(f[4]), f[6] == '1', f[11:]
            R = Rel(W); tot['lines'] += 1
            strong = strongly_reduced(R, u0)
            LM = min(LM, 3 * (R.n - R.P3) - 1)     # Theorem S covers |v| < 3(n - P3) (at most two shells)
            if LM < len(u0): tot['u longer than 3(n-P3)-1'] += 1; continue
            A = {canon(w): w for w in words if len(w) <= LM and R.is_dehn_reduced(w)}
            signal.alarm(TLIM)
            try:
                u, shapes, info = DR2(R, u0, LM, singular=SING)
                signal.alarm(0)
            except Timeout:
                tot['SKIP-TIME'] += 1; print('DR2CMP W %s u %s SKIP-TIME %d s' % (W, u0, TLIM)); continue
            _, sh1, _ = R.DR(u0, LM)
            B = set(shapes); B1 = set(sh1)
            onlyA, onlyB = set(A) - B, B - set(A)
            key = pkcat(R) + (' strong' if strong else ' u-3site')
            tot[key + ' lines'] += 1
            if onlyA: tot[key + ' BALL-ONLY lines'] += 1
            if onlyB: tot[key + ' enumerated not in ball (cap too small or budget)'] += 1
            if full: tot['ball at budget'] += 1
            if set(A) - B1: tot[key + ' ball words outside DR1 (lines)'] += 1
            tot['|DR2<=LM| %d' % len(B)] += 1
            ex = ''
            if onlyA:
                ex = ' BALL-ONLY ' + ' '.join('%s[3-sites %s]' % (A[c], three_sites(R, A[c])[:2]) for c in sorted(onlyA)[:5])
            extra = sorted(set(A) - B1)
            print('DR2CMP W %s u %s cap %d LM %d full %d m %d P2 %d P3 %d n %d %s: Dehn-reduced<=LM ball %d DR1 %d DR2 %d ball-only %d '
                  'enum-only %d outside-DR1 %d%s%s' % (W, u0, cap, LM, int(full), R.m, R.P2, R.P3, R.n, key.replace(' ', '/'), len(A),
                                                       len(B1), len(B), len(onlyA), len(onlyB), len(extra),
                                                       (' ' + ' '.join('%s%s' % (c, sorted(shapes.get(c, []))) for c in extra[:4])) if extra else '',
                                                       ex))
            sys.stdout.flush()
        print('# dr2 compare:', dict(sorted(tot.items())))
    elif mode == 'certify':
        # certify LINES L [K NCHUNK]: closure lines "W s" (distinct pairs); for C(7) \\ P3 classes with 2P2 < n:
        #   SKIP-SIGMA   floor(L/(n-P3)) > 2 (outside Theorem S);  U3SITE  the Dehn reduction u has a 3-site (outside Theorem S);
        #   EXACT1       DR_2(u) restricted to length <= L is {u}: every Dehn-reduced partner of length <= L is u (Theorem S), so the
        #                cap-L component of s contains every partner of length <= L (Theorem DR (a) + Dehn descent);
        #   MULTI        DR_2(u) <= L has further words (listed; they must be joined to u inside cap L: `open42 --mincap`)
        fn, L = sys.argv[2], int(sys.argv[3])
        K, NCH = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
        TLIM = int(os.environ.get('TLIM', '20'))
        import signal

        class Timeout(Exception): pass

        def _alarm(sig, frame): raise Timeout()
        signal.signal(signal.SIGALRM, _alarm)
        tot = Counter(); cache = {}; seen = set(); idx = -1; ucache = {}
        for ln in open(fn):
            f = ln.split()
            if len(f) < 2: continue
            W, s0 = f[0], f[1]
            if (W, s0) in seen: continue
            seen.add((W, s0)); idx += 1
            if idx % NCH != K: continue
            if W not in cache:
                if len(cache) > 20000: cache.clear()
                R = Rel(W); cache[W] = (R, (not R.pp and not R.p3 and Pk(R, 6) < R.n and 2 * R.P2 < R.n))
            R, ok = cache[W]
            if not ok: continue
            tot['pairs C7-P3 2P2<n'] += 1
            sig = L // (R.n - R.P3)
            if sig > 2:
                tot['SKIP-SIGMA'] += 1; print('CERT2 W %s s %s L %d sigma %d SKIP-SIGMA' % (W, s0, L, sig)); continue
            u = R.dehn_reduce(s0)
            if not strongly_reduced(R, u):
                tot['U3SITE'] += 1; print('CERT2 W %s s %s L %d sigma %d u %s U3SITE' % (W, s0, L, sig, u)); continue
            ku = (W, canon(u))
            if ku in ucache:
                res = ucache[ku]
            else:
                signal.alarm(TLIM)
                try:
                    res = DR2(R, u, L, singular=SING)
                    signal.alarm(0)
                except Timeout:
                    res = None
                if len(ucache) > 200000: ucache.clear()
                ucache[ku] = res
            if res is None:
                tot['SKIP-TIME'] += 1; print('CERT2 W %s s %s L %d sigma %d u %s SKIP-TIME %d s' % (W, s0, L, sig, u, TLIM)); continue
            uu, shapes, info = res
            others = sorted((v for v in shapes if v != canon(u)), key=lambda z: (len(z), z))
            st = 'EXACT1' if not others else 'MULTI'
            tot[st] += 1
            if others:
                for v in others:
                    for sh in shapes[v]: tot['MULTI shape ' + sh.rstrip('0123456789') ] += 1
            print('CERT2 W %s s %s L %d sigma %d u %s cores %d DR2<=L %d %s%s' % (W, s0, L, sig, u, info['cores'], 1 + len(others), st,
                  (' ' + ' '.join('%s%s' % (v, sorted(shapes[v])) for v in others[:6])) if others else ''))
            sys.stdout.flush()
        print('# certify:', dict(sorted(tot.items())))
    elif mode == 'nccmp':
        # nccmp PAIRS LINES SMALLBALL BIGBALL: PAIRS lines "W s C(k)" (distinct non-C(7) pairs), LINES the closure lines "W s" (for the
        # line multiplicities); balls `open42 --ballwords` at cap max(L, |s|) and at cap + 4: a word <= L in the bigger ball only means
        # the component is NOT exact at L; also the number of Dehn-reduced partners <= L found in the bigger ball
        cat = {}
        for ln in open(sys.argv[2]):
            f = ln.split(); cat[(f[0], f[1])] = f[2]
        mult = Counter()
        for ln in open(sys.argv[3]):
            f = ln.split()
            if (f[0], f[1]) in cat: mult[(f[0], f[1])] += 1

        def readball(fn):
            d = {}
            for ln in open(fn):
                if not ln.startswith('BALLW '): continue
                f = ln.split(); d[(f[1], f[2])] = (int(f[3]), int(f[4]), f[6] == '1', f[11:])
            return d
        small, big = readball(sys.argv[4]), readball(sys.argv[5])
        cnt = Counter(); lcnt = Counter(); R = None; nonex = []; multi = []
        for k in small:
            W, s0 = k; c = cat.get(k, '?'); ml = mult[k]
            cs, L, fs, A = small[k]; cb, _, fb, B = big[k]
            if R is None or R.W != W: R = Rel(W)
            A = set(A); B = set(B)
            dr = {canon(w) for w in B if R.is_dehn_reduced(w)}
            cnt[(c, 'pairs')] += 1; lcnt[(c, 'lines')] += ml
            if fs or fb:
                cnt[(c, 'budget')] += 1; lcnt[(c, 'budget')] += ml
            if B - A:
                tag = 'NONEXACT' if not fs else 'NONEXACT?(small at budget)'
                cnt[(c, tag)] += 1; lcnt[(c, tag)] += ml
                nonex.append((R.n, W, s0, c, cs, cb, len(A), len(B), sorted(B - A, key=lambda z: (len(z), z))[:4], fs, fb, ml, tag))
            elif not fs and not fb:
                cnt[(c, 'same')] += 1; lcnt[(c, 'same')] += ml
            nd = len(dr) if len(dr) < 3 else 3
            cnt[(c, 'DR%d' % nd)] += 1; lcnt[(c, 'DR%d' % nd)] += ml
            if len(dr) >= 2: multi.append((R.n, W, s0, c, cb, sorted(dr, key=lambda z: (len(z), z))[:4], ml))
        for x in sorted(nonex):
            print('%s %s n %d W %s s %s cap %d: %d words <= L (full %d); cap %d: %d words (full %d); extra %s lines %d'
                  % ('NONEXACT' if not x[9] else 'INCONCL', x[3], x[0], x[1], x[2], x[4], x[6], int(x[9]), x[5], x[7], int(x[10]),
                     ' '.join(x[8]), x[11]))
        for x in sorted(multi)[:200]:
            print('MULTIDR %s n %d W %s s %s cap %d Dehn-reduced<=L %s lines %d' % (x[3], x[0], x[1], x[2], x[4], ' '.join(x[5]), x[6]))
        print('# MULTIDR total', len(multi), '(first 200 by n listed)')
        for c in sorted(set(k[0] for k in cnt)):
            print('# nccmp %-6s' % c, ' '.join('%s %d/%d' % (t, cnt[(c, t)], lcnt[(c, t) if t != 'pairs' else (c, 'lines')])
                                                for t in ('pairs', 'same', 'NONEXACT', 'NONEXACT?(small at budget)', 'budget',
                                                          'DR0', 'DR1', 'DR2', 'DR3')), '(pairs/lines)')
    else:
        raise SystemExit('unknown mode ' + mode)
