#!/usr/bin/env python3
"""Round 41, track exact: Dehn-reduced partner certificates (DR certificates) for P3 classes (research/round-41-exact.md §1).

Setting (Rounds 38-40).  W cyclically reduced, not a proper power, R = the distinct rotations of W and W^-1, a piece = a common prefix of
two distinct elements of R, m = longest piece, P_k = longest product of k pieces inside an element of R; P3 <=> 2 P_3 < |W|.  A cyclic word
is Dehn-reduced if no cyclic subword of length > |W|/2 is a subword of an element of R.  The undirected ball of cap C of s is the component
of s in the graph of forward moves z -> cyc(rot_i(z) rot_j(W^{+-1})) (both directions) on cyclic words of length <= C.

Theorem DR (proved in the report).  Let W be P3 and not a proper power, s cyclically reduced with s != 1 in G_W, u a Dehn-reduced word
reached from s by Dehn descent, and C >= |s|.  Every partner t of s (t ~ s^{+-1} in G_W) with |t| <= L <= C lies in the undirected ball of
cap C of s iff every Dehn-reduced partner v of s with |v| <= L does.  And the set DR(s) of Dehn-reduced partners of s equals the set of
Dehn-reduced inner boundary words of the one-layer diagrams on u: annular ladders and chains of ladder beads (GL* below, singular
corners and common arcs allowed) and brick walls (two ladder layers u -> M -> v with the length bounds of the outer and inner bricks).

This file enumerates DR(s) from u by these diagram shapes (exact labels, sound by construction: every output is conjugate to u in G_W)
and compares it with the words of a cap-C ball read from `open41 --ballwords` (experiments/round41_exact_open.cpp).
Modes:
  validate BALLFILE [L]      BALLFILE = output of `open41 --ballwords` on lines "W s CAP BUDGET L" with CAP = the Theorem 3 cap: the
                             Dehn-reduced words of length <= L of each ball (= all Dehn-reduced partners of length <= L, Theorem 3) must
                             equal the enumerated DR(s) restricted to length <= L (both inclusions are reported);
  certify BALLFILE [L]       BALLFILE = `open41 --ballwords` on lines "W s CAP BUDGET L" with CAP = max(L, |s|) (the closure's family):
                             EXACT if every enumerated v in DR(s) with |v| <= L is in the ball (then the family is the exact set of partners
                             of length <= L), MISSING (with the missing words) otherwise;
  lines SIG L [BUDGET]       input for `open41 --ballwords` (certify): one line "W s CAP BUDGET L" per distinct (W, s) of the component
                             lines (C lines) of a closure signature with W P3 and not a proper power, CAP = max(L, |s|) (|s| <= 60);
  mincheck MINCAPFILE        independent Python check (forward moves only, small caps) of the least caps of `open41 --mincap`;
  info W s                   piece data, u, DR(s) by shape.
"""
import sys
from collections import Counter

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def winv(w):
    return ''.join(INV[c] for c in reversed(w))


def free_reduce(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cyc_reduce(w):
    w = free_reduce(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == INV[w[j - 1]]:
        i += 1
        j -= 1
    return w[i:j]


def canon(w):
    """least rotation of w and of w^-1 (cyclic word up to inversion), independent of the C++ canonical form"""
    if not w:
        return w
    iv = winv(w)
    return min(min(w[i:] + w[:i] for i in range(len(w))), min(iv[i:] + iv[:i] for i in range(len(iv))))


def proper_power(w):
    n = len(w)
    return any(n % d == 0 and w == w[d:] + w[:d] for d in range(1, n))


class Rel:
    def __init__(self, W):
        W = cyc_reduce(W)
        self.W = W
        n = self.n = len(W)
        R = set()
        for v in (W, winv(W)):
            for i in range(n):
                R.add(v[i:] + v[:i])
        self.R = sorted(R)
        pref = Counter()
        for r in self.R:
            for l in range(1, n + 1):
                pref[r[:l]] += 1
        self.pref = pref                      # prefix -> number of elements of R with that prefix (subwords of R = keys)
        self.pieces = {p for p, c in pref.items() if c >= 2}
        P = [0] * 5
        for r in self.R:
            rr = r + r + r
            pos = 0
            for k in range(1, 5):
                j = pos
                if pos < n:
                    while j < pos + n and pref[rr[pos:j + 1]] >= 2:
                        j += 1
                pos = min(n, j)
                P[k] = max(P[k], pos)
        self.m, self.P2, self.P3, self.P4 = P[1], P[2], P[3], P[4]
        self.p3 = 2 * self.P3 < n
        self.pp = proper_power(W)
        self.estar = max(2 * self.m, 2 * self.P4 + 2 * self.m - n) if self.p3 else None
        self.byfirst = {c: [r for r in self.R if r[0] == c] for c in 'xXyY'}

    # ---- Dehn reduction
    def long_subword(self, z):
        """a cyclic subword of z of length > n/2 that is a subword of an element of R: (start, length) or None"""
        N = len(z)
        if N == 0:
            return None
        zz = z + z
        half = self.n / 2.0
        for p in range(N):
            k = 0
            while k < min(N, self.n) and zz[p:p + k + 1] in self.pref:
                k += 1
            if k > half:
                return p, k
        return None

    def is_dehn_reduced(self, z):
        return self.long_subword(z) is None

    def dehn_reduce(self, z):
        """Dehn descent: replace a cyclic subword a (|a| > n/2) of an element r = a b of R by b^-1 (a forward move), until Dehn-reduced"""
        z = cyc_reduce(z)
        while True:
            hit = self.long_subword(z)
            if hit is None:
                return z
            p, k = hit
            zz = z + z
            a = zz[p:p + k]
            r = next(r for r in self.R if r.startswith(a))
            b = r[k:]
            z2 = cyc_reduce(winv(b) + zz[p + k:p + len(z)])
            assert len(z2) < len(z)
            z = z2

    # ---- one-layer ladder diagrams
    def GL(self, z, topmax, botmin, botmax, topmin=1, singular=False, maxout=None):
        """Inner boundaries of annular ladders on the cyclic word z: z = a_1 ... a_n (cyclically, n >= 1), sides f_0..f_{n-1} (f_n = f_0),
        each a_i f_i c_i^-1 f_{i-1}^-1 an element of R (as a linear word starting with a_i), |a_i| in [topmin, topmax],
        |c_i| in [botmin, botmax], sides pieces of length 1..m; with singular=True also empty sides and common arcs (copy segments
        between empty sides): chains of ladder beads.  Returns the set of cyclically reduced words cyc(c_1 ... c_n) (with the copies)."""
        N = len(z)
        out = set()
        if N == 0:
            return out
        n = self.n
        zz = z + z
        m = self.m
        smin = 0 if singular else 1
        pieces = self.pieces

        def dfs(pos, consumed, fl, first_fl, parts, after_copy=False):
            if consumed == N:
                if fl == first_fl:
                    out.add(cyc_reduce(''.join(parts)))
                return
            rest = N - consumed
            if singular and fl == '' and not after_copy:
                # common arc (copy segment) between empty sides; never two copies in a row (their union is one copy)
                for k in range(1, rest + 1):
                    if consumed + k == N:
                        if first_fl == '':
                            out.add(cyc_reduce(''.join(parts) + zz[pos:pos + k]))
                    else:
                        dfs(pos + k, consumed + k, '', first_fl, parts + [zz[pos:pos + k]], True)
            flinv = winv(fl)
            lfl = len(fl)
            for r in self.byfirst[zz[pos]]:
                if lfl and not r.endswith(flinv):
                    continue
                la = 0
                lim = min(topmax, rest, n - lfl)
                while la < lim and r[la] == zz[pos + la]:
                    la += 1
                    if la < topmin:
                        continue
                    for lfr in range(smin, m + 1):
                        lc = n - la - lfr - lfl
                        if lc < botmin or lc > botmax:
                            continue
                        fr = r[la:la + lfr]
                        if lfr and fr not in pieces:
                            continue
                        c = winv(r[la + lfr:la + lfr + lc])
                        dfs(pos + la, consumed + la, fr, first_fl, parts + [c])

        # first segment: a column starting at position p (every diagram with a column is found this way); its left side is the end of r
        for p in range(N):
            for r in self.byfirst[zz[p]]:
                for lfl in range(smin, m + 1):
                    fl = winv(r[n - lfl:]) if lfl else ''
                    if lfl and fl not in pieces:
                        continue
                    la = 0
                    lim = min(topmax, N, n - lfl)
                    while la < lim and r[la] == zz[p + la]:
                        la += 1
                        if la < topmin:
                            continue
                        for lfr in range(smin, m + 1):
                            lc = n - la - lfr - lfl
                            if lc < botmin or lc > botmax:
                                continue
                            fr = r[la:la + lfr]
                            if lfr and fr not in pieces:
                                continue
                            c = winv(r[la + lfr:la + lfr + lc])
                            dfs(p + la, la, fr, fl, [c])
        return out

    def DR(self, s, Lmax=None):
        """Dehn-reduced partners of s (canonical cyclic words up to inversion) by diagram shape, restricted to length <= Lmax"""
        u = self.dehn_reduce(s)
        n = self.n
        half = n // 2
        shapes = {}
        cand = {'u': {u}}
        # annular ladders and chains of ladder beads (columns: arcs <= |W|/2 on both sides)
        cand['ladder/beads'] = self.GL(u, topmax=half, botmin=1, botmax=half, singular=True)
        # brick walls: outer layer u -> M (bottom = two pieces h g, so 2 <= |bottom| <= P2; top >= |W| - P4), inner layer M -> v
        Ms = self.GL(u, topmax=half, botmin=2, botmax=self.P2, topmin=max(1, n - self.P4))
        bw = set()
        for M in Ms:
            bw |= self.GL(M, topmax=self.P2, botmin=max(1, n - self.P4), botmax=half, topmin=2)
        cand['brick'] = bw
        res = {}
        for shape, S in cand.items():
            for v in S:
                if Lmax is not None and len(v) > Lmax:
                    continue
                if not v or not self.is_dehn_reduced(v):
                    continue
                cv = canon(v)
                shapes.setdefault(cv, set()).add(shape)
                res[cv] = v
        return u, shapes, len(Ms)


def read_balls(fn):
    for ln in open(fn):
        if not ln.startswith('BALLW '):
            continue
        f = ln.split()
        W, s, cap, lmax = f[1], f[2], int(f[3]), int(f[4])
        full = f[6] == '1'
        nb = int(f[8])
        words = f[11:]
        assert len(words) == int(f[10])
        yield W, s, cap, lmax, full, nb, words


def validate(fn, Lglob=None):
    tot = Counter()
    for W, s, cap, lmax, full, nb, words in read_balls(fn):
        L = lmax if Lglob is None else Lglob
        R = Rel(W)
        tot['lines'] += 1
        if full:
            tot['budget'] += 1
            print('VALIDATE', W, s, 'cap', cap, 'BUDGET')
            continue
        if R.pp or not R.p3:
            tot['not p3'] += 1
            continue
        A = {canon(w) for w in words if len(w) <= L and R.is_dehn_reduced(w)}
        u, shapes, nM = R.DR(s, L)
        B = set(shapes)
        onlyA, onlyB = A - B, B - A
        ok = not onlyA and not onlyB
        tot['ok' if ok else 'MISMATCH'] += 1
        tot['dr words'] += len(A)
        for v in B:
            for sh in shapes[v]:
                tot['shape ' + sh] += 1
        print('VALIDATE W %s s %s cap %d: ball %d, partners<=L %d, Dehn-reduced (ball) %d, enumerated %d, ball-only %d, enumerated-only %d, middles %d %s'
              % (W, s, cap, nb, sum(1 for w in words if len(w) <= L), len(A), len(B), len(onlyA), len(onlyB), nM, 'OK' if ok else 'MISMATCH'))
        if not ok:
            print('  ball-only', sorted(onlyA)[:10], 'enumerated-only', sorted(onlyB)[:10])
        sys.stdout.flush()
    print('# validate:', dict(tot))


def certify(fn, Lglob=None):
    tot = Counter()
    for W, s, cap, lmax, full, nb, words in read_balls(fn):
        L = lmax if Lglob is None else Lglob
        R = Rel(W)
        tot['lines'] += 1
        if R.pp or not R.p3:
            tot['not p3'] += 1
            print('CERT W %s s %s: not P3 / proper power' % (W, s))
            continue
        ball = {canon(w) for w in words}
        u, shapes, nM = R.DR(s, L)
        assert canon(u) in ball or len(s) > cap, (W, s, u)
        miss = sorted(v for v in shapes if len(v) <= L and v not in ball)
        st = 'EXACT' if not miss else 'MISSING'
        tot[st] += 1
        tot['dr words'] += len(shapes)
        print('CERT W %s s %s L %d cap %d: ball %d (full %d), u %s, Dehn-reduced partners<=L %d, missing %d %s%s'
              % (W, s, L, cap, nb, int(full), u, len(shapes), len(miss), st, (' ' + ' '.join(miss[:20])) if miss else ''))
        sys.stdout.flush()
    print('# certify:', dict(tot))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'validate':
        validate(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
    elif mode == 'certify':
        certify(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
    elif mode == 'lines':
        L = int(sys.argv[3]); bud = sys.argv[4] if len(sys.argv) > 4 else '3000000'
        seen = set(); cache = {}; cnt = Counter()
        for ln in open(sys.argv[2]):
            if not ln.startswith('C '):
                continue
            f = ln.split(); W, s = f[2], f[3]
            cnt['component lines'] += 1
            if W not in cache:
                if len(cache) > 5000:
                    cache.clear()
                R = Rel(W)
                cache[W] = (R.p3 and not R.pp)
            if not cache[W]:
                continue
            cnt['P3 lines'] += 1
            if (W, s) in seen:
                continue
            seen.add((W, s))
            if len(s) > 60:
                cnt['skipped |s| > 60'] += 1
                continue
            cnt['distinct P3 pairs'] += 1
            print(W, s, max(L, len(s)), bud, L)
        print('# lines:', dict(cnt), file=sys.stderr)
    elif mode == 'mincheck':
        # independent check of `open41 --mincap` lines (MINCAP W u v ...): Python breadth-first search with forward moves only, valid
        # while cap < (shortest word in the ball) + |W| + 2 (a B-move has length |z| + |W| + 2|q| > cap); reports the least cap
        tot = Counter()
        for ln in open(sys.argv[2]):
            if not ln.startswith('MINCAP '):
                continue
            f = ln.split()
            W, u, v = f[2], f[4], f[6]
            R = Rel(W)
            cv = canon(v)
            c0 = max(len(u), len(v))
            found = None
            for cap in range(c0, c0 + R.estar + 1):
                ball = {canon(u)}
                queue = [u]
                minlen = len(u)
                while queue:
                    z = queue.pop()
                    for i in range(len(z)):
                        rz = z[i:] + z[:i]
                        for r in R.R:
                            t = cyc_reduce(rz + r)
                            if 0 < len(t) <= cap:
                                ct = canon(t)
                                if ct not in ball:
                                    ball.add(ct)
                                    queue.append(t)
                                    minlen = min(minlen, len(t))
                assert cap < minlen + R.n + 2, 'B-moves possible: use the C++ ball'
                if cv in ball:
                    found = cap
                    break
            cpp = f[f.index('mincap') + 1]
            ok = str(found) == cpp
            tot['agree' if ok else 'DISAGREE'] += 1
            print('MINCHECK W %s u %s v %s: least cap (Python, forward moves) %s, C++ %s %s' % (W, u, v, found, cpp, 'agree' if ok else 'DISAGREE'))
        print('# mincheck:', dict(tot))
    elif mode == 'info':
        R = Rel(sys.argv[2])
        print('n', R.n, 'm', R.m, 'P2', R.P2, 'P3', R.P3, 'P4', R.P4, 'p3', R.p3, 'pp', R.pp, 'Estar', R.estar)
        u, shapes, nM = R.DR(sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else None)
        print('u', u, 'middles', nM)
        for v, sh in sorted(shapes.items(), key=lambda kv: (len(kv[0]), kv[0])):
            print(len(v), v, sorted(sh))
