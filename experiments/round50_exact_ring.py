#!/usr/bin/env python3
"""Round 50, track exact: the ring / arc lemma check for sigma = 3 candidates (research/round-50-exact.md section 1).

For a candidate partner v of a strongly reduced u (W C(7), not P3, 2P2 < n) that survives the Round 49 tiling filter T_3, this program
enumerates every NON-SINGULAR T_3-tiling of v (Theorem G of Round 49, tile types S, B, C; Lemma NP: no P / DL* / DR* tiles) with every
explicit edge choice, and applies the following rigorous necessary conditions (proved in section 1 of the report):

  (V)  vertex lemma: every vertex of a non-singular sigma = 3 annulus has degree 3, except at most one of degree 4 (vertex defect
       2(d - 3), total non-shell defect exactly 3, so the doubled cost of all vertices and regions is exactly 6);
  (Col) column-side lemma: a column whose side is a single edge, at a degree-3 junction with a non-column neighbour, has a vertex of
       degree >= 4 at the lower end of that edge (on u): doubled cost + 4;
  (Arc) arc lemma: let Gamma be the inner boundary of the v-layer (the inner sides of the v-tiles, and the two side edges at a wild
       junction), with its attachment points (vertices with an edge into the rest of the diagram: the inner ends of the side edges at
       a wild junction, the internal vertices of a B tile's inner side, the ends of Gamma at a column, and possibly the unique degree-4
       vertex).  Between two consecutive attachment points the region below Gamma is a single region, so the arc of Gamma between
       them is a subword of a relator (of length <= n - 1).  A closed Gamma needs at least one attachment point (ring lemma).
  (U)  two-layer lemma (only where interior regions are excluded, see the report): the regions below the arcs are u-tiles
       rho_j = omega_j g_{j+1} mu_j g_j^-1 whose u-arcs mu_j concatenate to u^{+-1}; for SSS with every junction of degree 3 the
       explicit Ring Lemma shapes (I.A) / (I.B).

usage: python3 round50_exact_ring.py test SURVFILE [K NCH]     one line per candidate: RING-DEAD / RING-OPEN with reasons
       python3 round50_exact_ring.py one W u v                  details for one candidate
"""
import sys, os, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round49_exact_gapfilter as G
from round47_exact_wordlib import Rel, inv

FREE = -1
INF = 10 ** 9


class Ctx:
    def __init__(self, W, v, sigma=3):
        R = self.R = Rel(W); n = self.n = R.n
        self.T = G.Rl(W, len(v) - sigma * (n - R.P[3]))
        self.sub = set()                       # cyclic subwords of W, W^-1 of length 1 .. n-1
        for w in (R.W, inv(R.W)):
            ww = w + w
            for p in range(n):
                for L in range(1, n): self.sub.add(ww[p:p + L])
        self.rots = self.T.rots

    def is_piece(self, p): return self.R.pref.get(p, 0) >= 2


# ------------------------------------------------------------------------------------------- tilings (non-singular, explicit edges)
def enum_tilings(C, v, sigma=3):
    """all non-singular T_sigma tilings of v: (j0, tiles, edges) with tiles = [(offset, typ, rot, len)], edges[k] between tile k and
    k+1 (cyclic): FREE (wild junction) or the shared edge length.  Costs (without the column-side lemma) <= 2 sigma, gap <= gmax.
    Canonical anchor: the shell with the smallest start position."""
    T = C.T; N = len(v); vv = v * 2; n = T.n; budget = 2 * sigma; gmax = T.gmax
    maxt = min(n // 2, N)
    occ = {(j, l): T.occ(vv[j:j + l]) for j in range(N) for l in range(1, maxt + 1)}
    out = []
    tc = lambda t, lL, lR: T.cost(t[1], t[2], t[3], lL, lR)
    for j0 in range(N):
        for l0 in range(1, maxt + 1):
            for i0 in occ[(j0, l0)]:
                if T.pc(i0, l0, n) > 3: continue
                anchor = (0, 'S', i0, l0)
                stack = [([anchor], [], l0, 1, 0)]
                while stack:
                    tiles, edges, o, nS, gap = stack.pop()
                    pc = sum(tc(tiles[k], edges[k - 1], edges[k]) for k in range(1, len(tiles) - 1))
                    pc += 4 * sum(1 for e in edges if e == FREE)
                    if pc > budget: continue
                    if o == N:
                        if nS != sigma: continue
                        last = tiles[-1]
                        for e in [FREE] + list(range(1, T.common(last[2], last[3], i0) + 1)):
                            ed = edges + [e]
                            tot = pc + (4 if e == FREE else 0)
                            if len(tiles) >= 2: tot += tc(last, edges[-1], e)
                            tot += tc(anchor, e, ed[0])
                            if tot <= budget:
                                starts = [(j0 + t[0]) % N for t in tiles if t[1] == 'S']
                                if j0 % N == min(starts): out.append((j0, tuple(tiles), tuple(ed)))
                        continue
                    j = (j0 + o) % N; rem = N - o; last = tiles[-1]
                    for l in range(1, min(maxt, rem) + 1):
                        for iY in occ[(j, l)]:
                            ytypes = (['S'] if T.pc(iY, l, n) <= 3 else []) + ['B', 'C']
                            emax = T.common(last[2], last[3], iY)
                            for e in [FREE] + list(range(1, emax + 1)):
                                for ty in ytypes:
                                    if ty == 'S':
                                        if nS + 1 <= sigma: stack.append((tiles + [(o, 'S', iY, l)], edges + [e], o + l, nS + 1, gap))
                                    elif gap + l <= gmax:
                                        stack.append((tiles + [(o, ty, iY, l)], edges + [e], o + l, nS, gap + l))
    return out


# ------------------------------------------------------------------------------------------------------- tile data with explicit edges
def piece_splits(C, M, kmin=2, kmax=6):
    """all splits of M into kmin..kmax consecutive nonempty pieces: list of tuples of cut positions (internal)"""
    res = []
    L = len(M)
    def rec(pos, cuts):
        if pos == L:
            if kmin <= len(cuts) + 1 <= kmax: res.append(tuple(cuts[:-1]) if False else tuple(cuts))
            return
        if len(cuts) + 1 > kmax: return
        for q in range(pos + 1, L + 1):
            if not C.is_piece(M[pos:q]): break           # subwords of pieces are pieces: once not a piece, stop
            if q == L: rec(q, cuts)
            else: rec(q, cuts + [q])
    rec(0, [])
    return [r for r in res if kmin <= len(r) + 1 <= kmax]


def col_options(C, i, l, a, b, penL, penR):
    """column tile r_i[0:l) with right edge a (start of the right side S2) and left edge b (end of the left side S1):
    doubled costs 2(i1+i2-2) + 4 [i1 = 1 and penL] + 4 [i2 = 1 and penR] over feasible (i1, i2) (Round 49 feasibility test:
    S1 t S2 not a product of <= 3 pieces for some extents within the reach of i1-1 / i2-1 further pieces)"""
    T = C.T; n = T.n; c = n - l
    best = INF
    if a + b > c - 1: return INF
    for tot in range(2, 7):
        for i1 in range(1, tot):
            i2 = tot - i1
            cost = 2 * (tot - 2) + (4 if (i1 == 1 and penL) else 0) + (4 if (i2 == 1 and penR) else 0)
            if cost >= best: continue
            X = T.reach(i, l + a, i2 - 1); Y = T.reachback(i, n - b, i1 - 1)
            room = c - 1 - a - b
            ok = False
            for y in range(min(Y, room), -1, -1):
                x = min(X, room - y)
                if T.pc(i, n - b - y, n + l + a + x) >= 4: ok = True; break
            if ok: best = cost
    return best


def explicit_choices(C, tiles, edges):
    """for each junction: list of (a_k, b_{k+1}) = (right edge of tile k, left edge of tile k+1)"""
    T = C.T; n = T.n; K = len(tiles); ch = []
    for k in range(K):
        e = edges[k]; X = tiles[k]; Y = tiles[(k + 1) % K]
        if e != FREE: ch.append([(e, e)])
        else:
            As = [0] if X[1] == 'C' else list(range(1, T.mp[X[2]][X[3] % n] + 1))
            Bs = [0] if Y[1] == 'C' else list(range(1, T.maxsuf[Y[2]][n] + 1))
            # column sides at a wild junction: the side edge length matters only for the column's own cost (taken as min below)
            ch.append([(x, y) for x in As for y in Bs])
    return ch


def tile_options(C, tile, b, a, penL, penR):
    """options for one tile with left edge b and right edge a: list of (doubled cost, M or None, cuts)"""
    T = C.T; n = T.n; typ, i, l = tile[1], tile[2], tile[3]
    r = T.rots[i]; c = r[l:]
    if typ == 'C':
        if a == 0 or b == 0:
            # wild junction next to a column: side edge free -> min over lengths
            As = range(1, T.mp[i][l % n] + 1) if a == 0 else [a]
            Bs = range(1, T.maxsuf[i][n] + 1) if b == 0 else [b]
            best = min((col_options(C, i, l, x, y, penL, penR) for x in As for y in Bs), default=INF)
        else: best = col_options(C, i, l, a, b, penL, penR)
        return [(best, None, None)] if best < INF else []
    if a + b > len(c) - 1: return []
    if not C.is_piece(c[:a]) or not C.is_piece(c[len(c) - b:]): return []
    M = c[a:len(c) - b]
    if typ == 'S':
        return [(0, M, ())] if (M and C.is_piece(M)) else []
    # B tile: M split into k >= 2 pieces, doubled cost 2(k-2)
    return [(2 * (len(cuts) + 1 - 2), M, cuts) for cuts in piece_splits(C, M, 2, 6)]


# ------------------------------------------------------------------------------------------------------------------- Gamma and arcs
def build_gamma(C, tiles, ab, opts):
    """ab[k] = (a_k, b_{k+1}, wild_k); opts[k] = (cost, M, cuts) of tile k.  Returns (closed, segments): segments = list of
    (word, marks) with marks[p] = the mark of the vertex before letter p ('A' attachment, 'N' non-attachment, None no vertex); an open
    segment has len(word) + 1 marks (both ends attachment-like), a closed one len(word).
    Gamma_ccw = prod_k inv(M_k) J_k, J_k = N (degree-3 junction) or A inv(A_k) N inv(B_{k+1}) A (wild junction); a column ends the
    current path (after inv(A_k) at a wild junction) and a new path starts after it (with inv(B_{k+1}) at a wild junction)."""
    K = len(tiles); T = C.T
    comp = lambda k: T.rots[tiles[k][2]][tiles[k][3]:]
    cols = [k for k in range(K) if tiles[k][1] == 'C']
    start = (cols[0] + 1) % K if cols else 0
    segs = []; toks = []
    def flush():
        # toks -> (word, marks) for an open path; ends are attachment-like
        w = ''; m = []; pend = 'A'
        for t in toks:
            if t[0] == 'M': pend = t[1]
            else:
                word, internal = t[1], t[2]
                for q in range(len(word)):
                    m.append(pend if q == 0 else ('A' if q in internal else None)); pend = None
                w += word
        m.append('A')
        if w: m[0] = 'A'; segs.append((w, m))
    for s in range(K):
        k = (start + s) % K; t = tiles[k]; kn = (k + 1) % K
        if t[1] == 'C':
            continue
        kp = (k - 1) % K
        if tiles[kp][1] == 'C' and ab[kp][2]:
            b = ab[kp][1]; Bk = comp(k)[len(comp(k)) - b:]
            toks.append(('W', inv(Bk), set())); toks.append(('M', 'A'))
        cost, M, cuts = opts[k]
        Mi = inv(M); L = len(Mi)
        toks.append(('W', Mi, set(L - q for q in cuts)))
        if tiles[kn][1] == 'C':
            if ab[k][2]:
                Ak = comp(k)[:ab[k][0]]; toks.append(('M', 'A')); toks.append(('W', inv(Ak), set()))
            flush(); toks = []
        elif ab[k][2]:
            Ak = comp(k)[:ab[k][0]]; Bn = comp(kn)[len(comp(kn)) - ab[k][1]:]
            toks += [('M', 'A'), ('W', inv(Ak), set()), ('M', 'N'), ('W', inv(Bn), set()), ('M', 'A')]
        else:
            toks.append(('M', 'N'))
    if cols:
        if toks: flush()
        return False, segs
    # closed: the trailing mark is the mark before letter 0
    w = ''; m = []; pend = None
    for t in toks:
        if t[0] == 'M': pend = t[1]
        else:
            word, internal = t[1], t[2]
            for q in range(len(word)):
                m.append(pend if q == 0 else ('A' if q in internal else None)); pend = None
            w += word
    m[0] = pend
    return True, [(w, m)]


def is_wild(ab, k): return ab[k][2] if len(ab[k]) > 2 else False


def arcs_ok(C, closed, segs, allow_up):
    """the arc lemma: choose attachment points (all 'A' marks, optionally ONE 'N' upgraded if allow_up) such that every arc between
    consecutive attachment points is a relator subword (length <= n - 1).  Returns a witness description or None."""
    sub = C.sub
    if closed:
        w, m = segs[0]; L = len(w)
        A = [p for p in range(L) if m[p] == 'A']
        Ns = [p for p in range(L) if m[p] == 'N']
        def cyc_arcs(points):
            pts = sorted(points)
            if not pts: return False
            for x, y in zip(pts, pts[1:] + [pts[0] + L]):
                arc = (w + w)[x:y]
                if not arc or arc not in sub: return False
            return True
        if A and cyc_arcs(A): return 'arcs A%d' % len(A)
        if allow_up:
            for p in Ns:
                if cyc_arcs(A + [p]): return 'arcs A%d+up' % len(A)
        return None
    # open segments: each segment's ends are attachment-like
    def seg_ok(w, m, up):
        L = len(w); pts = [p for p in range(L + 1) if m[p] == 'A' or p == 0 or p == L]
        def ok(points):
            pts2 = sorted(set(points))
            for x, y in zip(pts2, pts2[1:]):
                if w[x:y] not in sub: return False
            return True
        if ok(pts): return True, False
        if up:
            for p in range(1, L):
                if m[p] == 'N' and ok(pts + [p]): return True, True
        return False, False
    used = False
    for w, m in segs:
        good, u2 = seg_ok(w, m, allow_up and not used)
        if not good: return None
        used = used or u2
    return 'open arcs %d' % len(segs)


# ------------------------------------------------------------------------------------------------- two-layer u-tile matching (closed)
def two_layer(C, w, m, u, allow_up, comps=None):
    """closed Gamma (ccw word w with marks m), no interior region: attachment points a_0..a_{t-1} (ccw), u-tiles
    rho_j = omega_j g_{j+1} mu_j g_j^-1 (omega_j = arc a_j -> a_{j+1}), g's nonempty, mu's nonempty, and
    u_cw = mu_{t-1} ... mu_0 a rotation of u or u^-1.  Returns a witness or None."""
    L = len(w); n = C.n
    A = [p for p in range(L) if m[p] == 'A']; Ns = [p for p in range(L) if m[p] == 'N']
    pointsets = [A] if A else []
    if allow_up: pointsets += [sorted(A + [p]) for p in Ns]
    us = set()
    for z in (u, inv(u)):
        for p in range(len(z)): us.add(z[p:] + z[:p])
    rels = C.R.R
    for pts in pointsets:
        if not pts: continue
        t = len(pts); ww = w + w
        arcs = [ww[pts[j]:(pts[(j + 1) % t] + (L if j == t - 1 else 0))] for j in range(t)]
        if t == 1: arcs = [ww[pts[0]:pts[0] + L]]
        # v-region escape (generic branch only): if some arc lies in a v-tile's complement, the region below it may be that v-tile
        if comps is not None:
            if t == 1: ne = [1 + sum(1 for q in range(1, L) if m[(pts[0] + q) % L] == 'N')]
            else: ne = [1 + sum(1 for q in range(pts[j] + 1, pts[(j + 1) % t] + (L if j == t - 1 else 0)) if m[q % L] == 'N') for j in range(t)]
            if any(om in comps or inv(om) in comps for om in arcs): return 'v-escape'      # orientation-permissive
        # options per j: list of (g_{j+1}, mu_j, g_j) from relators with prefix omega_j
        opts = []
        for om in arcs:
            o = []
            for r in rels:
                if not r.startswith(om): continue
                rest = r[len(om):]
                R2 = len(rest)
                for x in range(1, R2 - 1):          # g_{j+1} = rest[:x]
                    for y in range(1, R2 - x):       # g_j^-1 = rest[R2-y:]
                        mu = rest[x:R2 - y]
                        if not mu: continue
                        o.append((rest[:x], mu, inv(rest[R2 - y:])))
            if not o: break
            opts.append(o)
        if len(opts) < t: continue
        # chain: g_{j+1} of tile j equals g_{j+1} of tile j+1 (its own g_j); u_cw = mu_{t-1} ... mu_0
        for o0 in opts[0]:
            # DFS over j = 1 .. t-1
            stack = [(1, o0[0], o0[1], o0[2])]   # (next j, required g_j for tile j, concatenated mu (mu_{j-1}...mu_0), g_0)
            while stack:
                j, greq, mus, g0 = stack.pop()
                if j == t:
                    if greq == g0 and mus in us: return 'two-layer t=%d' % t
                    continue
                for (gn, mu, gj) in opts[j]:
                    if gj != greq: continue
                    stack.append((j + 1, gn, mu + mus, g0))
    return None


def ring_IA(C, w, m, u):
    """SSS with every junction of degree 3, R interior: rho_R = Gamma_j f k1 k2 f^-1 and rho_Q = (k1^-1 k2^-1 or k2^-1 k1^-1) g u' g^-1
    (orientation-permissive).  w = Gamma_ccw, the three 'N' marks are w_1, w_2, w_3; the attachment point is one of them."""
    L = len(w); rels = C.R.R; ww = w + w
    us = set()
    for z in (u, inv(u)):
        for p in range(len(z)): us.add(z[p:] + z[:p])
    for p in [q for q in range(L) if m[q] == 'N']:
        gam = ww[p:p + L]
        for r in rels:
            if not r.startswith(gam): continue
            rest = r[L:]; R2 = len(rest)
            for f in range(1, R2 // 2 + 1):
                if rest[R2 - f:] != inv(rest[:f]): continue
                K = rest[f:R2 - f]
                for s in range(1, len(K)):
                    k1, k2 = K[:s], K[s:]
                    if not (C.is_piece(k1) and C.is_piece(k2) and C.is_piece(rest[:f])): continue
                    for KK in (inv(k1) + inv(k2), inv(k2) + inv(k1)):
                        for r2 in rels:
                            if not r2.startswith(KK): continue
                            rest2 = r2[len(KK):]; R3 = len(rest2)
                            for g in range(1, R3 // 2 + 1):
                                if rest2[R3 - g:] != inv(rest2[:g]): continue
                                if rest2[g:R3 - g] in us: return 'IA'
    return None


def ring_IB(C, w, m, u):
    """SSS, every junction of degree 3, R touches u: rho_R = Gamma_j f u' f^-1."""
    L = len(w); rels = C.R.R; ww = w + w
    us = set()
    for z in (u, inv(u)):
        for p in range(len(z)): us.add(z[p:] + z[:p])
    for p in [q for q in range(L) if m[q] == 'N']:
        gam = ww[p:p + L]
        for r in rels:
            if not r.startswith(gam): continue
            rest = r[L:]; R2 = len(rest)
            for f in range(1, R2 // 2 + 1):
                if rest[R2 - f:] == inv(rest[:f]) and rest[f:R2 - f] in us: return 'IB'
    return None


# ------------------------------------------------------------------------------------- columns: explicit sides and the sector two-layer DP
def splits_fixed(C, S, first=None, last=None, kmax=4):
    """splits of S into kmax >= k >= 1 pieces; if first (last) is given, the first (last) piece has that length"""
    out = []
    L = len(S)
    def rec(pos, parts):
        if pos == L:
            if last is not None and len(parts[-1]) != last: return
            out.append(tuple(parts)); return
        if len(parts) >= kmax: return
        for q in range(pos + 1, L + 1):
            p = S[pos:q]
            if not C.is_piece(p): break
            if not parts and first is not None and len(p) != first: continue
            rec(q, parts + [p])
    if L == 0: return []
    rec(0, [])
    return out


def col_splits(C, tile, eL, eR, penL, penR, maxcost):
    """explicit (S2 pieces, a', S1 pieces, doubled cost) for a column tile: c = S2 a' S1; S2's first piece has length eR at a degree-3
    right junction (eR > 0), S1's last piece length eL at a degree-3 left junction; cost 2(i1 + i2 - 2) + column-side penalties"""
    T = C.T; i, l = tile[2], tile[3]; c = T.rots[i][l:]; Lc = len(c)
    out = []
    for x2 in range(1, Lc - 1):
        for x1 in range(1, Lc - x2):
            S2, ap, S1 = c[:x2], c[x2:Lc - x1], c[Lc - x1:]
            if not ap: continue
            for p2 in splits_fixed(C, S2, first=eR if eR > 0 else None):
                for p1 in splits_fixed(C, S1, last=eL if eL > 0 else None):
                    i2, i1 = len(p2), len(p1)
                    cost = 2 * (i1 + i2 - 2) + (4 if (i1 == 1 and penL) else 0) + (4 if (i2 == 1 and penR) else 0)
                    if cost <= maxcost: out.append((p2, ap, p1, cost))
    return out


def sector_words(C, Pi, marks, comps=None, colfold=None):
    """two-layer regions below an open path Pi (from u to u): attachment points = 'A' marks; regions D_0..D_t with
    rho_0 = om_0 g_1 mu_0, rho_j = om_j g_{j+1} mu_j g_j^-1, rho_t = om_t mu_t g_t^-1 (t = 0: om_0 mu_0).  Returns the set of
    concatenations mu_t ... mu_0."""
    L = len(Pi)
    if L == 0: return {''}
    pts = [p for p in range(1, L) if marks[p] == 'A']
    cuts = [0] + pts + [L]
    arcs = [Pi[a:b] for a, b in zip(cuts, cuts[1:])]
    t = len(arcs) - 1; rels = C.R.R
    if comps is not None:
        ne = [1 + sum(1 for q in range(x + 1, y) if marks[q] == 'N') for x, y in zip(cuts, cuts[1:])]
        if any(om in comps or inv(om) in comps for om in arcs[1:-1]): return None   # v-region escape (interior arcs only)
    if colfold is not None and any(colfold(x, y) for x, y in zip(cuts, cuts[1:])): return None   # column-fold escape (all arcs)
    opts = []
    for j, om in enumerate(arcs):
        o = []
        for r in rels:
            if not r.startswith(om) or len(om) >= C.n: continue
            rest = r[len(om):]; R2 = len(rest)
            gs_next = [0] if j == t else range(1, R2)
            for x in gs_next:
                gs_prev = [0] if j == 0 else range(1, R2 - x)
                for y in gs_prev:
                    mu = rest[x:R2 - y]
                    if not mu: continue
                    o.append((rest[:x], mu, inv(rest[R2 - y:]) if y else ''))
        if not o: return set()
        opts.append(o)
    res = set()
    stack = [(1, o[0], o[1]) for o in opts[0]]
    while stack:
        j, greq, mus = stack.pop()
        if j == t + 1:
            res.add(mus); continue
        for (gn, mu, gj) in opts[j]:
            if gj == greq: stack.append((j + 1, gn, mu + mus))
    return res


def inner_edge_words(tiles, sel):
    """v-region escape (report section 1.6): if the region below an arc alpha of Gamma is a v-tile X_j, then alpha with one interior
    edge on each side is a run of consecutive interior edges of X_j, so alpha is a concatenation of consecutive edges of the inner
    side M_j of X_j (shell: M_j itself; B tile: consecutive pieces of its split).  Returns the set of these words."""
    out = set()
    for t, s in zip(tiles, sel):
        if t[1] == 'C' or s[1] is None: continue
        M, cuts = s[1], s[2]
        pos = [0] + list(cuts) + [len(M)]
        for x in range(len(pos)):
            for y in range(x + 1, len(pos)): out.add(M[pos[x]:pos[y]])
    return out


def tile_i(tile, s, colsplit):
    """number of interior edge traversals of a v-tile: shell 3, B tile (cuts + 1) + 2, column i1 + i2 (6 if unknown)"""
    if tile[1] == 'S': return 3
    if tile[1] == 'B': return len(s[2]) + 3
    return len(colsplit[0]) + len(colsplit[2]) if colsplit else 6


def side_src(k, side, pieces, idxs):
    """sources of the letters of a column side as it appears in a sector path: the pieces pieces[idx] for idx in reversed(idxs), each
    inverted; letter qq of inv(pieces[idx]) is letter off(idx) + len - 1 - qq of the side word ''.join(pieces)"""
    off = [sum(len(p) for p in pieces[:i]) for i in range(len(pieces))]
    return [[(k, side, off[idx] + len(pieces[idx]) - 1 - qq) for qq in range(len(pieces[idx]))] for idx in reversed(idxs)]


def make_colfold(Pi, srcl, sidewords):
    """column-fold escape (report section 1.6): the region below an arc alpha = Pi[x:y] can be a column C_k only if alpha's edges are
    consecutive interior (side) edges of C_k, i.e. alpha or alpha^-1 is a subword of one of C_k's side words S2, S1 -- other than the
    occurrence of alpha's own letters (an arc made of C_k's own side edges has C_k above it, not below, unless C_k is on both sides)."""
    def occ(s, w):
        return [p for p in range(len(s) - len(w) + 1) if s[p:p + len(w)] == w]
    def colfold(x, y):
        a = Pi[x:y]; ia = inv(a)
        for key, s in sidewords.items():
            own = [srcl[q][2] for q in range(x, y) if srcl[q] is not None and srcl[q][:2] == key]
            selfpos = min(own) if len(own) == y - x else None
            for w in (a, ia):
                for p in occ(s, w):
                    if w == ia and p == selfpos: continue
                    return True
        return False
    return colfold


def sectors_ok(C, tiles, ab, sel, colsel, u):
    """all columns: colsel[k] = (S2 pieces, a', S1 pieces, cost).  Builds Pi for each sector (ccw from column C_i to C_{i+1}) and
    checks u_cw = a'(C_0) M(s_{r-1}) a'(C_{r-1}) ... a'(C_1) M(s_0) against the rotations of u^{+-1}."""
    K = len(tiles); T = C.T
    comp = lambda k: T.rots[tiles[k][2]][tiles[k][3]:]
    cols = [k for k in range(K) if tiles[k][1] == 'C']
    us = set()
    for z in (u, inv(u)):
        for p in range(len(z)): us.add(z[p:] + z[:p])
    Ms = []
    for ci, k0 in enumerate(cols):
        k1 = cols[(ci + 1) % len(cols)]
        toks = []          # list of (word, marks for internal letters) and marks
        p2, ap, p1, _ = colsel[k0]
        # up C_{k0}'s right side
        if ab[k0][2]:      # wild junction after the column: whole right side, then q
            up = [inv(p) for p in reversed(p2)]; toks.append(('S', up, side_src(k0, 'S2', p2, list(range(len(p2)))))); toks.append(('M', 'N'))
        else:
            up = [inv(p) for p in reversed(p2[1:])]; toks.append(('S', up, side_src(k0, 'S2', p2, list(range(1, len(p2)))))); toks.append(('M', 'N'))
        k = (k0 + 1) % K
        first = True
        while k != k1:
            if first and ab[k0][2]:
                b = ab[k0][1]; Bk = comp(k)[len(comp(k)) - b:]
                toks.append(('W', inv(Bk), set())); toks.append(('M', 'A'))
            first = False
            cost, M, cuts = sel[k]; Mi = inv(M); Lm = len(Mi)
            toks.append(('W', Mi, set(Lm - q for q in cuts)))
            kn = (k + 1) % K
            if kn == k1:
                if ab[k][2]:
                    Ak = comp(k)[:ab[k][0]]; toks += [('M', 'A'), ('W', inv(Ak), set()), ('M', 'N')]
                else: toks.append(('M', 'N'))
            elif ab[k][2]:
                Ak = comp(k)[:ab[k][0]]; Bn = comp(kn)[len(comp(kn)) - ab[k][1]:]
                toks += [('M', 'A'), ('W', inv(Ak), set()), ('M', 'N'), ('W', inv(Bn), set()), ('M', 'A')]
            else: toks.append(('M', 'N'))
            k = kn
        # down C_{k1}'s left side
        q2, aq, q1, _ = colsel[k1]
        kprev = (k1 - 1) % K
        if ab[kprev][2]: down = [inv(p) for p in reversed(q1)]
        else: down = [inv(p) for p in reversed(q1[:-1])]
        if (k0 + 1) % K == k1 and not ab[k0][2]:
            pass                       # adjacent columns at a degree-3 junction: Pi = up . N . down
        toks.append(('S', down, side_src(k1, 'S1', q1, list(range(len(q1))) if ab[kprev][2] else list(range(len(q1) - 1)))))
        # flatten
        Pi = ''; marks = []; pend = None; srcl = []
        for tk in toks:
            if tk[0] == 'M': pend = tk[1] if (pend is None or tk[1] == 'A') else pend; continue
            if tk[0] == 'S':
                for idx, p in enumerate(tk[1]):
                    for qq in range(len(p)):
                        marks.append(pend if qq == 0 else None); pend = None
                        srcl.append(tk[2][idx][qq])
                    Pi += p
                    if idx < len(tk[1]) - 1: pend = 'A'
                continue
            word, internal = tk[1], tk[2]
            for qq in range(len(word)):
                marks.append(pend if qq == 0 else ('A' if qq in internal else None)); pend = None
                srcl.append(None)
            Pi += word
        marks.append(None)
        if marks: marks[0] = None
        comps = inner_edge_words(tiles, sel)
        sidewords = {}
        for kk in cols:
            sidewords[(kk, 'S2')] = ''.join(colsel[kk][0]); sidewords[(kk, 'S1')] = ''.join(colsel[kk][2])
        sw = sector_words(C, Pi, marks, comps, make_colfold(Pi, srcl, sidewords))
        if sw is None: return 'v-escape'
        Ms.append(sw)
        if not Ms[-1]: return None
    # combine: u_cw = a'(C_0) M(s_{r-1}) a'(C_{r-1}) ... a'(C_1) M(s_0)
    r = len(cols)
    cand = {colsel[cols[0]][1]}
    for ci in range(r - 1, 0, -1):
        cand = {x + mm + colsel[cols[ci]][1] for x in cand for mm in Ms[ci]}
        if len(cand) > 200000: return 'too-many'
    cand = {x + mm for x in cand for mm in Ms[0]}
    for x in cand:
        if x in us: return 'sector'
    return None


# ---------------------------------------------------------------------------------------------------------------------- per candidate
def analyse(W, u, v, sigma=3, verbose=False):
    C = Ctx(W, v, sigma)
    T = C.T
    if not T.applicable(sigma): return 'NA', (0, {}, {})
    tilings = enum_tilings(C, v, sigma)
    alive = []; stats = collections.Counter(); used = collections.Counter()
    for j0, tiles, edges in tilings:
        K = len(tiles)
        shape = ''.join(t[1] for t in tiles); jn = ''.join('w' if e == FREE else '3' for e in edges)
        nwild = sum(1 for e in edges if e == FREE)
        choices = explicit_choices(C, tiles, edges)
        tile_alive = False; reasons = collections.Counter()
        for combo in itertools.product(*choices):
            ab = [(combo[k][0], combo[k][1], edges[k] == FREE) for k in range(K)]
            # per tile: left edge b = ab[k-1][1], right edge a = ab[k][0]; column penalties
            per = []
            okc = True
            for k in range(K):
                t = tiles[k]; kp = (k - 1) % K; kn = (k + 1) % K
                b = ab[kp][1]; a = ab[k][0]
                penL = (not ab[kp][2]) and tiles[kp][1] != 'C'
                penR = (not ab[k][2]) and tiles[kn][1] != 'C'
                o = tile_options(C, t, b, a, penL, penR)
                if not o: okc = False; break
                per.append(o)
            if not okc: reasons['edge'] += 1; continue
            for sel in itertools.product(*per):
                cost = sum(s[0] for s in sel) + 4 * nwild
                if cost > 2 * sigma: reasons['cost'] += 1; continue
                # unique degree-4 vertex: available for Gamma only if no wild junction and no column penalty used it
                colpen = any(tiles[k][1] == 'C' and sel[k][0] >= 4 and False for k in range(K))
                allow_up = (nwild == 0) and (cost + 4 <= 2 * sigma)
                closed, segs = build_gamma(C, tiles, ab, sel)
                wit = arcs_ok(C, closed, segs, allow_up)
                if not wit: reasons['arc'] += 1; continue
                # two-layer / ring-lemma refinements where they are proved
                if closed and shape == 'SSS' and nwild == 0:
                    w, m = segs[0]
                    if not (ring_IA(C, w, m, u) or ring_IB(C, w, m, u)): reasons['ringI'] += 1; continue
                elif closed and shape == 'SSS' and nwild == 1:
                    w, m = segs[0]
                    if not two_layer(C, w, m, u, False): reasons['ringII'] += 1; continue
                elif (not closed) and cost == 2 * sigma:
                    # v-region escape inside sectors_ok: an interior arc of a sector path that is an inner-edge word of a v-tile
                    found = None
                    colks = [k for k in range(K) if tiles[k][1] == 'C']
                    cs_lists = []
                    for k in colks:
                        kp = (k - 1) % K; kn = (k + 1) % K
                        eL = 0 if ab[kp][2] else ab[kp][1]; eR = 0 if ab[k][2] else ab[k][0]
                        penL = (not ab[kp][2]) and tiles[kp][1] != 'C'
                        penR = (not ab[k][2]) and tiles[kn][1] != 'C'
                        cs_lists.append(col_splits(C, tiles[k], eL, eR, penL, penR, 2 * sigma))
                    noncol = sum(sel[k][0] for k in range(K) if tiles[k][1] != 'C') + 4 * nwild
                    for combo2 in itertools.product(*cs_lists):
                        if noncol + sum(x[3] for x in combo2) != 2 * sigma: continue
                        colsel = dict(zip(colks, combo2))
                        rr = sectors_ok(C, tiles, ab, sel, colsel, u)
                        if rr: found = rr; break
                    if not found: reasons['sector'] += 1; continue
                elif closed and cost == 2 * sigma:
                    w, m = segs[0]
                    comps = inner_edge_words(tiles, sel)
                    if not two_layer(C, w, m, u, False, comps): reasons['twolayer'] += 1; continue
                tile_alive = True; reasons['ALIVE:' + wit] += 1
                break
            if tile_alive: break
        stats[(shape, jn, 'alive' if tile_alive else 'dead')] += 1
        if not tile_alive: used.update(reasons)
        if tile_alive: alive.append((shape, jn, dict(reasons)))
        if verbose: print('  tiling', shape, jn, 'alive' if tile_alive else 'dead', dict(reasons))
    return ('OPEN' if alive else 'DEAD'), (len(tilings), dict(stats), dict(used))


def main():
    mode = sys.argv[1]
    if mode == 'one':
        W, u, v = sys.argv[2:5]
        print(analyse(W, u, v, verbose=True))
        return
    if mode == 'test':
        fn = sys.argv[2]; K, NCH = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1)
        ix = -1
        for ln in open(fn):
            if not ln.startswith('SURV'): continue
            ix += 1
            if ix % NCH != K: continue
            f = ln.split(); W, u, v = f[2], f[4], f[6]
            st, info = analyse(W, u, v)
            print('RING-%s W %s u %s v %s tilings %d %s used %s' % (st, W, u, v, info[0], info[1], info[2] if len(info) > 2 else {}), flush=True)


if __name__ == '__main__':
    main()
