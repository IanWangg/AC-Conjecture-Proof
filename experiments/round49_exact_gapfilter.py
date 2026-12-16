#!/usr/bin/env python3
"""Round 49, track exact: the rigorous gap filter of research/round-49-exact.md section 1 (Theorem G) -- the edge-consistent
tiling test.  It decides, for a given cyclic word v, whether v admits a *tiling* (Definition G); by Theorem G every Dehn-reduced
partner v of a strongly reduced u (W C(7), not P3, 2P2 < n) whose minimal diagram has exactly sigma v-shells admits one, provided
the gap bound g_max = |v| - sigma (n - P3) is < n - m (no hanging disc on v).

A tiling is a cyclic sequence of tiles covering v, each tile t with an *occurrence*: a relator r in R with prefix t (r = t c, c
the complement), and at each vertex between consecutive tiles an *edge choice*:
  degree-3 vertex between tiles X (occurrence r_X = X c_X) and Y (r_Y = Y c_Y): a length e >= 1 with
        c_X[0:e] = (c_Y[|c_Y|-e:])^-1 and c_X[0:e] a piece   (the label of the shared interior edge);            cost 0
  wild vertex (degree >= 4): no condition, both sides free;                                                     cost 4
  bead corner (degree 2 in its bead): after a DR / DR* tile, before a DL / DL* tile, around copy segments;      cost 0
  wild corner (bead corner of bead-degree >= 3): the adjacent region tile's side is free;                       cost 6
Each region tile's complement c = A M B, A = its right edge (length e of the right vertex, or a free piece), B = its left edge:
  S  (shell, i = 3)      M a single nonempty piece                                                             cost 0
  B  ((0,1), i >= 4)     |M| >= 2, M a product of k <= 6 pieces                                                cost 2 max(0, k-2)
  C  (u-v column)        c = S2 a' S1 with S2 = A (i2-1 pieces), S1 = (i1-1 pieces) B, a' nonempty, S1 t S2 not a product
                         of <= 3 pieces (else a' is a 3-site of u)                                             cost 2 (i1+i2-2)
  DL (bead corner region, corner at the start of t): c = S a', S = A (i-1 pieces), t S not <= 3 pieces      cost 2 (i-1)
  DR (corner at the end of t): c = a' S, S = (i-1 pieces) B, S t not <= 3 pieces                              cost 2 (i-1)
  P  (region with two v-edges)  no condition on M                                                              cost 1 (0 if n - 2m <= g_max)
  DL*, DR* (bead region holding both corners)  no condition                                                    cost 3
  F  copy segment (a cyclic subword of u or u^-1) between bead corners                                         cost 0
Exactly sigma S tiles; total cost <= 2 sigma; non-shell length <= g_max; in a tiling with a bead corner every maximal run of
region tiles starts at a corner (DL, DL* or wild) and ends at one (DR, DR* or wild).

usage: python3 round49_exact_gapfilter.py test CERTFILE SIGMA [K NCH]   CERT3 lines (NEW3:words) -> KEEP / DROP per word
       python3 round49_exact_gapfilter.py one W u v L SIGMA            one word, prints a witness tiling if any
"""
import sys, os, gzip, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import Rel, inv, canon
INF = 10 ** 9
FREE, CORNER = -1, 0

class Rl:
    def __init__(self, W, gmax):
        R = self.R = Rel(W); n = self.n = R.n; self.m = R.m; self.gmax = gmax
        self.rots = R.R; self.idx = {r: i for i, r in enumerate(self.rots)}
        self.mp = [[R.mp[(r, p)] for p in range(n)] for r in self.rots]
        self.pcost = 1 if n - 2 * R.m > gmax else 0
        self.pcm = {}
        # maxsuf[i][p] = longest piece ending at position p (exclusive) of rotation i: r[p-k:p]
        self.maxsuf = [[0] * (n + 1) for _ in self.rots]
        for i, r in enumerate(self.rots):
            for p in range(1, n + 1):
                best = 0
                for k in range(1, p + 1):
                    if R.pref.get(r[p - k:p], 0) >= 2: best = k
                    else: break
                self.maxsuf[i][p] = best
        self.tcache = {}; self.ccache = {}; self.cmcache = {}
    def applicable(self, sigma):
        """Theorem G needs: no one-region bead (n > 2 gmax) and, for sigma = 4, no hanging disc on v (n - 2m > gmax); for sigma <= 3
        Lemma NP excludes hanging discs, regions with two v-edges and bead regions holding both corners"""
        if sigma >= 4 and self.n - (sigma - 2) * self.m <= self.gmax: return False
        return 2 * self.gmax < self.n
    def pc(self, i, a, b):
        """min number of pieces covering rotation i on [a, b) (indices may exceed n, read cyclically; b - a <= n)"""
        if b <= a: return 0
        key = (i, a % self.n, b - a)
        v = self.pcm.get(key)
        if v is not None: return v
        n = self.n; mp = self.mp[i]; pos = a; k = 0
        while pos < b:
            add = mp[pos % n]
            if add <= 0: k = INF; break
            pos += add; k += 1
        self.pcm[key] = k
        return k
    def reach(self, i, a, k):
        """max length coverable by k pieces starting at a (rotation i)"""
        n = self.n; mp = self.mp[i]; pos = a
        for _ in range(k):
            add = mp[pos % n]
            if add <= 0: break
            pos += add
        return pos - a
    def reachback(self, i, b, k):
        """max length coverable by k pieces ending at b (cyclic): greedy from the right using maxsuf"""
        n = self.n; pos = b
        for _ in range(k):
            pp = pos % n
            if pp == 0: pp = n
            add = self.maxsuf[i][pp]
            if add <= 0: break
            pos -= add
        return b - pos
    def occ(self, t):
        """rotation indices with prefix t"""
        v = self.tcache.get(t)
        if v is None:
            v = [i for i, r in enumerate(self.rots) if r.startswith(t)] if len(t) <= self.n // 2 else []
            self.tcache[t] = v
        return v
    def common(self, iX, lX, iY):
        key = (iX, lX, iY)
        v = self.cmcache.get(key)
        if v is None:
            v = self.common0(iX, lX, iY); self.cmcache[key] = v
        return v
    def common0(self, iX, lX, iY):
        """max e with c_X[0:e] = inverse of the last e letters of r_Y (rY = Y c_Y), c_X[0:e] a piece"""
        rX, rY = self.rots[iX], self.rots[iY]; n = self.n
        e = 0; lim = min(self.mp[iX][lX % n], n)
        INVC = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
        while e < lim and rX[(lX + e) % n] == INVC[rY[n - 1 - e]]: e += 1
        return e
    def sides(self, i, l, side, val):
        """candidate lengths for an edge: fixed val, or all piece lengths (free)"""
        n = self.n
        if val >= 1: return [val]
        if val == CORNER: return [0]
        if side == 'R': return list(range(self.mp[i][l % n], 0, -1))
        return list(range(self.maxsuf[i][n], 0, -1))
    def cost(self, typ, i, l, lL, lR):
        """doubled cost of tile r_i[0:l) of type typ with left / right edge choices (FREE, CORNER or a length); INF if impossible"""
        key = (typ, i, l, lL, lR)
        v = self.ccache.get(key)
        if v is None:
            v = self.cost0(typ, i, l, lL, lR); self.ccache[key] = v
        return v
    def cost0(self, typ, i, l, lL, lR):
        n = self.n; c = n - l
        if typ in ('P', 'DL*', 'DR*'):
            return {'P': self.pcost, 'DL*': 3, 'DR*': 3}[typ]
        if typ == 'DL':
            if lL != CORNER: return INF
            best = INF
            for a in self.sides(i, l, 'R', lR):
                for k in range(1, 6):
                    x = self.reach(i, l + a, k - 1)
                    tot = min(a + x, c - 1)
                    if tot < a: break
                    if self.pc(i, 0, l + tot) >= 4: best = min(best, 2 * (k - 1)); break
            return best
        if typ == 'DR':
            if lR != CORNER: return INF
            best = INF
            for b in self.sides(i, l, 'L', lL):
                for k in range(1, 6):
                    y = self.reachback(i, n - b, k - 1)
                    tot = min(b + y, c - 1)
                    if tot < b: break
                    if self.pc(i, n - tot, n + l) >= 4: best = min(best, 2 * (k - 1)); break
            return best
        if lL == CORNER or lR == CORNER: return INF
        best = INF
        for a in self.sides(i, l, 'R', lR):
            for b in self.sides(i, l, 'L', lL):
                if a + b > c: continue
                if typ == 'S':
                    if a + b <= c - 1 and self.pc(i, l + a, n - b) <= 1: return 0
                elif typ == 'B':
                    if c - a - b >= 2:
                        k = self.pc(i, l + a, n - b)
                        if k <= 6: best = min(best, 2 * max(0, k - 2))
                elif typ == 'C':
                    if a + b > c - 1: continue
                    for tot in range(2, 7):
                        if 2 * (tot - 2) >= best: break
                        hit = False
                        for i1 in range(1, tot):
                            i2 = tot - i1
                            X = self.reach(i, l + a, i2 - 1); Y = self.reachback(i, n - b, i1 - 1)
                            room = c - 1 - a - b
                            for y in range(min(Y, room), -1, -1):
                                x = min(X, room - y)
                                if self.pc(i, n - b - y, n + l + a + x) >= 4: hit = True; break
                            if hit: break
                        if hit: best = min(best, 2 * (tot - 2)); break
        return best

REG = ('S', 'B', 'C', 'P'); POCK = True

def tiling(T, v, u, sigma, witness=False):
    global REG, POCK
    POCK = sigma >= 4          # Lemma NP: no P / DL* / DR* tiles when sigma <= 3
    REG = ('S', 'B', 'C', 'P') if POCK else ('S', 'B', 'C')
    N = len(v); vv = v * 2; n = T.n; budget = 2 * sigma; gmax = T.gmax
    cyc_u = set()
    for w in (u, inv(u)):
        ww = w * 2
        for p in range(len(w)):
            for l in range(1, len(w) + 1): cyc_u.add(ww[p:p + l])
    maxt = min(n // 2, N)
    occ = {}
    for j in range(N):
        for l in range(1, maxt + 1):
            occ[(j, l)] = T.occ(vv[j:j + l])
    # anchors: a shell tile at offset 0 (rotation j0)
    # sigma >= 1: anchor at a shell tile; sigma = 0 (controls only): anchor at any region tile or at a bead start (DL)
    atypes = ('S',) if sigma >= 1 else ('B', 'C', 'DL')
    for j0 in range(N):
        for l0 in range(1, maxt + 1):
            for i0 in occ[(j0, l0)]:
                for typ0 in atypes:
                    if typ0 == 'S' and T.pc(i0, l0, n) > 3: continue
                    if l0 == N:
                        # one region carries all of v (sigma <= 1 only; never for sigma >= 2, so the C++ filter skips it): its two
                        # ends meet at one vertex, a degree-3 vertex (an edge shared with itself) or a wild vertex
                        if typ0 == 'DL' or (1 if typ0 == 'S' else 0) != sigma: continue
                        if any(T.cost(typ0, i0, l0, e, e) <= budget for e in range(1, T.common(i0, l0, i0) + 1)) or \
                                T.cost(typ0, i0, l0, FREE, FREE) + 4 <= budget:
                            return [(0, 0, 0, 0, None, False, None), (N, 0, 0, 0, (typ0, i0, l0, FREE), False, FREE)] if witness else True
                        continue
                    r = search(T, v, vv, j0, l0, i0, sigma, budget, gmax, maxt, occ, cyc_u, witness, typ0)
                    if r: return r
    return False

def search(T, v, vv, j0, l0, i0, sigma, budget, gmax, maxt, occ, cyc_u, witness, typ0='S'):
    """one anchor tile (typ0, rotation i0, length l0) at offset 0 of the rotation of v starting at j0.  The anchor's own cost is
    charged at the closure (both of its edges known then).  state: (o, nS, cost, gap, pend, cs, eA) with pend = (typ, i, l, lL) of the
    tile ending at offset o (or ('K',) / ('F',) at a corner / after a copy segment), cs = a bead corner has been passed, eA = the
    anchor's right edge (FREE / CORNER / length), None while the anchor is pending."""
    N = len(v); n = T.n
    start = (l0, 1 if typ0 == 'S' else 0, 0, 0 if typ0 == 'S' else l0, (typ0, i0, l0, None), typ0 == 'DL', None)
    seen = {start: None}; stack = [start]
    def push(ns, st):
        if ns[2] > budget or ns[3] > gmax or ns[1] > sigma: return
        if ns not in seen:
            seen[ns] = st; stack.append(ns)
    def fin(typ, i, l, lL, lR, eA):
        # cost of finalising the tile (typ, i, l, lL) with right edge lR; the anchor (lL None) is charged later
        if lL is None: return 0
        return T.cost(typ, i, l, lL, lR)
    while stack:
        st = stack.pop()
        o, nS, cost, gap, pend, cs, eA = st
        j = (j0 + o) % N; rem = N - o
        if o == N:
            if nS != sigma: continue
            ok = False
            if pend[0] in ('K', 'F'):
                if typ0 == 'DL': ok = True                       # the anchor DL starts its bead at this corner
                elif cost + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget: ok = True   # the anchor starts a bead at a wild corner
            elif typ0 != 'DL':
                typ, iX, lX, lLX = pend
                if typ not in ('DR', 'DR*'):
                    # wild vertex at the closure
                    if cost + T.cost(typ, iX, lX, lLX, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 4 <= budget: ok = True
                    # degree-3 vertex: shared edge of length e
                    if not ok:
                        cx = None
                        for e in range(1, T.common(iX, lX, i0) + 1):
                            if cost + T.cost(typ, iX, lX, lLX, e) + T.cost(typ0, i0, l0, e, eA) <= budget: ok = True; break
                    # wild corner at the closure (singular)
                    if not ok and cs and cost + T.cost(typ, iX, lX, lLX, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget: ok = True
            if ok and (pend[0] in ('K', 'F') or True):
                # an annulus tiling has no corner; a singular one must have one (cs) -- a wild-corner closure creates one
                return chain(seen, st) if witness else True
            continue
        if pend[0] in ('K', 'F'):
            # start a bead: DL / DL* (left side = corner) or a wild corner followed by a region tile (left side free)
            for l in range(1, min(maxt, rem) + 1):
                for iY in occ[(j, l)]:
                    push((o + l, nS, cost, gap + l, ('DL', iY, l, CORNER), cs, eA), st)
                    if POCK: push((o + l, nS, cost, gap + l, ('DL*', iY, l, CORNER), cs, eA), st)
                    for typ in REG:
                        if typ == 'S':
                            if T.pc(iY, l, n) <= 3: push((o + l, nS + 1, cost + 6, gap, ('S', iY, l, FREE), cs, eA), st)
                        else: push((o + l, nS, cost + 6, gap + l, (typ, iY, l, FREE), cs, eA), st)
            if pend[0] == 'K':
                for l in range(1, rem + 1):
                    if vv[j:j + l] in cyc_u: push((o + l, nS, cost, gap + l, ('F',), True, eA), st)
                    else: break
            continue
        typ, iX, lX, lLX = pend
        isA = lLX is None
        if typ in ('DR', 'DR*'):
            if isA: continue
            c = T.cost(typ, iX, lX, lLX, CORNER) if typ == 'DR' else 3
            push((o, nS, cost + c, gap, ('K',), True, eA), st)
            continue
        # wild corner after a region tile
        c = fin(typ, iX, lX, lLX, FREE, eA)
        push((o, nS, cost + c + 6, gap, ('K',), True, FREE if isA else eA), st)
        # next tile Y at a degree-3 vertex (shared edge e) or at a wild vertex
        cfree = fin(typ, iX, lX, lLX, FREE, eA)
        for l in range(1, min(maxt, rem) + 1):
            for iY in occ[(j, l)]:
                ytypes = ['S', 'B', 'C', 'P', 'DR', 'DR*'] if T.pc(iY, l, n) <= 3 else ['B', 'C', 'P', 'DR', 'DR*']
                if not POCK: ytypes = [t for t in ytypes if t not in ('P', 'DR*')]
                emax = T.common(iX, lX, iY)
                for e in range(1, emax + 1):
                    c = fin(typ, iX, lX, lLX, e, eA)
                    if cost + c > budget: continue
                    ne = e if isA else eA
                    for ty in ytypes:
                        if ty == 'S': push((o + l, nS + 1, cost + c, gap, ('S', iY, l, e), cs, ne), st)
                        else: push((o + l, nS, cost + c, gap + l, (ty, iY, l, e), cs, ne), st)
                if cost + cfree + 4 <= budget:
                    ne = FREE if isA else eA
                    for ty in ytypes:
                        if ty == 'S': push((o + l, nS + 1, cost + cfree + 4, gap, ('S', iY, l, FREE), cs, ne), st)
                        else: push((o + l, nS, cost + cfree + 4, gap + l, (ty, iY, l, FREE), cs, ne), st)
    return False

def chain(seen, st):
    out = []; x = st
    while x is not None: out.append(x); x = seen.get(x)
    return out[::-1]

def fmt(T, v, j0, ch):
    vv = v * 2; out = []
    for a, b in zip(ch, ch[1:]):
        p = b[4]
        if p[0] in ('K', 'F'): out.append(('|' + p[0] + ':' + vv[j0 + a[0]:j0 + b[0]]) if b[0] > a[0] else '|' + p[0]); continue
        out.append(f'{vv[j0 + a[0]:j0 + b[0]]}[{p[0]} lL={p[3]} c={b[2]}]')
    return ' '.join(out)

def main():
    mode = sys.argv[1]
    if mode == 'one':
        W, u, v, L, sig = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
        R = Rel(W); T = Rl(W, len(v) - sig * (R.n - R.P[3]))
        print('n', R.n, 'm', R.m, 'P', R.P[1:8], 'gmax', T.gmax, 'applicable', T.applicable(sig), 'pcost', T.pcost)
        res = tiling(T, v, u, sig, witness=True)
        if res:
            print('KEEP'); first = res[0]; print('  anchor', first, fmt(T, v, 0, res))
        else: print('DROP')
        return
    if mode == 'test':
        fn = sys.argv[2]; sig = int(sys.argv[3]); K, NCH = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
        op = gzip.open if fn.endswith('.gz') else open
        tot = kept = 0; cache = {}; ix = -1
        for ln in op(fn, 'rt'):
            if not ln.startswith('CERT3'): continue
            ix += 1
            if ix % NCH != K: continue
            f = ln.split(); W = f[2]; u = f[f.index('u') + 1]
            vs = [t[5:] for t in f if t.startswith('NEW3:')]
            if not vs: continue
            for v in vs:
                R = Rel(W) if W not in cache else None
                key = (W, len(v))
                if key not in cache:
                    RR = Rel(W); cache[key] = Rl(W, len(v) - sig * (RR.n - RR.P[3]))
                T = cache[key]
                if not T.applicable(sig):
                    print('HANG W', W, 'u', u, 'v', v); tot += 1; kept += 1; continue
                k = tiling(T, v, u, sig)
                tot += 1; kept += bool(k)
                print('KEEP' if k else 'DROP', 'W', W, 'u', u, 'v', v); sys.stdout.flush()
            if len(cache) > 50: cache = {}
        print('# sigma', sig, 'words', tot, 'kept', kept)
if __name__ == '__main__':
    main()
