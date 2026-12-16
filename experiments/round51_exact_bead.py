#!/usr/bin/env python3
"""Round 51, track exact: bead (singular) T_3 tilings and the arc lemma through bead corners (research/round-51-exact.md section 1).

A singular sigma = 3 diagram M for (u, v) is a cyclic chain of beads and copy segments (Round 47 section 1.4; Lemma NP of Round 49
excludes hanging discs, regions with two v-edges and bead regions holding both corners).  Its tiling (Round 49 Theorem G) reads v as
  bead_1 [F_1] bead_2 [F_2] ... bead_r [F_r]
with F_j copy segments (cyclic subwords of u^{+-1}) and every bead a sequence of >= 2 region tiles: first DL (corner region at the
corner p, e = 2, cost 2(i_p - 1)) or a region tile after a wild corner (bead-degree >= 3, cost 6); then S / B / C tiles; last DR
(cost 2(i_q - 1)) or a region tile before a wild corner (cost 6); junctions inside a bead of degree 3 (shared edge) or wild (cost 4).

This program enumerates every such tiling of v (no memo; explicit edges; canonical anchor = the smallest bead start) and applies, per
bead B with s(B) shells (proved in section 1 of the report):
  (BB)  per-bead budget: the doubled tile costs of B sum to at most 2 s(B)  [R47 bead identity #shells(B) = sum costs + sum defects,
        every summand >= 0];  so a shell-free bead is flat and a wild corner needs s(B) = 3;
  (Col) corner / column side lemma: a corner region (DL / DR) with i = 1, or a column side of one edge, at a degree-3 junction with a
        non-column neighbour has a vertex of bead-degree >= 4 at the lower end of that edge: + 4;
  (V)   at most one vertex of degree 4 in B, and only if cost(B) + 4 <= 2 s(B);
  (Arc) arc lemma in B: Gamma_B (the inner side of B's v-layer) is a union of open segments ending at DL / DR / columns / wild corners;
        between consecutive attachment points the region below Gamma_B is one region, so every arc is a relator subword (<= n - 1).
  (Sec) if cost(B) = 2 s(B) (full bead budget): the one-layer sector identity of Lemma 1L, with DL / DR as end columns: the u-arc of B
        is a'(DR) M(s_r) a'(C_r) ... a'(C_1) M(s_0) a'(DL) (orientation-permissive), and it must be a cyclic subword of u^{+-1} of
        length <= |u| - (copy letters) - (number of other beads).  Used only at level C (conditional on Lemma 1L, see the report).

usage: python3 round51_exact_bead.py test SURVFILE [K NCH]     one line per candidate: BEAD-DEAD / BEAD-OPEN with reasons
       python3 round51_exact_bead.py one W u v                  details for one candidate
"""
import sys, os, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round49_exact_gapfilter as G
import round50_exact_ring as RG
from round47_exact_wordlib import Rel, inv

FREE, CORNER = G.FREE, G.CORNER
INF = 10 ** 9
COLLIKE = ('C', 'DL', 'DR', 'WC')


def cyc_subwords(u):
    out = set()
    for w in (u, inv(u)):
        ww = w * 2
        for p in range(len(w)):
            for l in range(1, len(w) + 1): out.add(ww[p:p + l])
    return out


# ------------------------------------------------------------------------------------------------------- enumeration (singular)
def enum_singular(C, v, u, sigma=3, limit=200000):
    """all singular T_sigma tilings of v.  Returns a list of (j0, items): items is the cyclic sequence (from offset 0 = position j0) of
    ('F', o, l) copy segments and ('BEAD', lc, tiles, edges, rc) beads: lc / rc in {'p', 'w'} (degree-2 corner / wild corner),
    tiles = [(o, typ, rot, len)], edges[k] between tiles k and k+1 (FREE or the shared edge length).  Pruned by the global cost <= 2
    sigma (tile costs with free unknown sides), the gap <= gmax and the per-bead budget at bead closure."""
    T = C.T; N = len(v); vv = v * 2; n = T.n; budget = 2 * sigma; gmax = T.gmax
    maxt = min(n // 2, N)
    occ = {(j, l): T.occ(vv[j:j + l]) for j in range(N) for l in range(1, maxt + 1)}
    cu = cyc_subwords(u)
    out = []

    def tile_cost(t, lL, lR):
        return T.cost(t[1], t[2], t[3], lL, lR)

    def bead_cost(lc, tiles, edges, rc):
        """doubled cost of a closed bead (tile costs with the explicit edges, wild junctions 4, wild corners 6)"""
        K = len(tiles); tot = 4 * sum(1 for e in edges if e == FREE) + 6 * ((lc == 'w') + (rc == 'w'))
        for k, t in enumerate(tiles):
            lL = (CORNER if lc == 'p' else FREE) if k == 0 else edges[k - 1]
            lR = (CORNER if rc == 'p' else FREE) if k == K - 1 else edges[k]
            c = tile_cost(t, lL, lR)
            if c >= INF: return INF
            tot += c
        return tot

    for j0 in range(N):
        # state: (o, items, cdone, nS, gap, cur, lastF); cur = None (between beads) or (lc, tiles, edges, sb, bcost, lL) with bcost the
        # doubled cost of the finalised tiles of the open bead (+ its wild junctions and a wild left corner) and lL the left edge of its
        # last tile (CORNER, FREE or a length)
        stack = [(0, (), 0, 0, 0, None, False)]
        while stack:
            o, items, cdone, nS, gap, cur, lastF = stack.pop()
            if cdone > budget or gap > gmax or nS > sigma: continue
            if len(out) > limit: return out
            j = (j0 + o) % N; rem = N - o
            if cur is None:
                if o == N:
                    if nS == sigma and items: out.append((j0, items))
                    continue
                if o > 0 and not lastF:
                    for l in range(1, rem + 1):
                        if vv[j:j + l] in cu:
                            stack.append((o + l, items + (('F', o, l),), cdone, nS, gap + l, None, True))
                        else: break
                for l in range(1, min(maxt, rem) + 1):
                    for iY in occ[(j, l)]:
                        stack.append((o + l, items, cdone, nS, gap + l, ('p', ((o, 'DL', iY, l),), (), 0, 0, CORNER), False))
                        tys = (['S'] if T.pc(iY, l, n) <= 3 else []) + ['B', 'C']
                        for ty in tys:
                            s = 1 if ty == 'S' else 0
                            if cdone + 6 > budget: continue
                            stack.append((o + l, items, cdone, nS + s, gap + (0 if s else l), ('w', ((o, ty, iY, l),), (), s, 6, FREE), False))
                continue
            lc, tiles, edges, sb, bcost, lL = cur
            last = tiles[-1]
            if len(tiles) >= 2 or lc == 'w':
                for rc in ('p', 'w'):
                    if rc == 'p' and last[1] != 'DR': continue
                    if rc == 'w' and last[1] in ('DL', 'DR'): continue
                    if len(tiles) < 2: continue
                    cX = tile_cost(last, lL, CORNER if rc == 'p' else FREE)
                    if cX >= INF: continue
                    bc = bcost + cX + (6 if rc == 'w' else 0)
                    if bc > 2 * sb: continue                    # per-bead budget (BB)
                    stack.append((o, items + (('BEAD', lc, tiles, edges, rc),), cdone + bc, nS, gap, None, False))
            if last[1] == 'DR' or o == N: continue
            for l in range(1, min(maxt, rem) + 1):
                for iY in occ[(j, l)]:
                    tys = (['S'] if T.pc(iY, l, n) <= 3 else []) + ['B', 'C', 'DR']
                    emax = T.common(last[2], last[3], iY)
                    for e in [FREE] + list(range(1, emax + 1)):
                        cX = tile_cost(last, lL, e)
                        if cX >= INF: continue
                        nb = bcost + cX + (4 if e == FREE else 0)
                        for ty in tys:
                            s = 1 if ty == 'S' else 0
                            if cdone + nb > budget or nb > 2 * (sb + s + (sigma - nS - s)): continue
                            stack.append((o + l, items, cdone, nS + s, gap + (0 if s else l),
                                          (lc, tiles + ((o, ty, iY, l),), edges + (e,), sb + s, nb, e), False))
    # canonical anchor: j0 = the smallest bead start
    res = []
    for j0, items in out:
        starts = [(j0 + it[2][0][0]) % N for it in items if it[0] == 'BEAD']
        if j0 % N == min(starts): res.append((j0, items))
    return res


# ------------------------------------------------------------------------------------------------------------ per-bead analysis
def corner_options(C, tile, a, b, penR, penL):
    """DL (corner at the left end): c = S a', S = A (i-1 pieces), A of length a (a = 0: free), t S not <= 3 pieces; doubled cost
    2(i - 1) + 4 [i = 1 and penR].  DR symmetric with B of length b and penL.  Returns the minimal doubled cost (INF if none)."""
    T = C.T; n = T.n; typ, i, l = tile[1], tile[2], tile[3]; c = n - l
    best = INF
    if typ == 'DL':
        As = range(1, T.mp[i][l % n] + 1) if a == 0 else [a]
        for x0 in As:
            if x0 > c - 1: continue
            for k in range(1, 6):
                cost = 2 * (k - 1) + (4 if (k == 1 and penR) else 0)
                if cost >= best: continue
                x = T.reach(i, l + x0, k - 1); tot = min(x0 + x, c - 1)
                if T.pc(i, 0, l + tot) >= 4: best = cost
    else:
        Bs = range(1, T.maxsuf[i][n] + 1) if b == 0 else [b]
        for y0 in Bs:
            if y0 > c - 1: continue
            for k in range(1, 6):
                cost = 2 * (k - 1) + (4 if (k == 1 and penL) else 0)
                if cost >= best: continue
                y = T.reachback(i, n - y0, k - 1); tot = min(y0 + y, c - 1)
                if T.pc(i, n - tot, n + l) >= 4: best = cost
    return best


def analyse_bead(C, bead, u, spare_u, want_sector=True, ucopy=None):
    """one bead: returns (status, reason) with status 'dead' or 'alive' (some explicit choice passes)."""
    _, lc, tiles, edges, rc = bead
    T = C.T; n = T.n
    nS = sum(1 for t in tiles if t[1] == 'S'); budget = 2 * nS
    # pseudo tile list for Gamma: wild corners become zero-width column-like tiles 'WC'
    tl = list(tiles); ed = list(edges)
    if lc == 'w': tl = [(tiles[0][0], 'WC', -1, 0)] + tl; ed = [FREE] + ed
    if rc == 'w': tl = tl + [(tiles[-1][0] + tiles[-1][3], 'WC', -1, 0)]; ed = ed + [FREE]
    K = len(tl)
    # the closing junction (last -> first) is a corner: not a junction of the bead; mark it degree-3-like between column-likes
    ed_c = ed + ['CLOSE']
    base = 6 * ((lc == 'w') + (rc == 'w')) + 4 * sum(1 for e in edges if e == FREE)
    # explicit choices per junction k (between tl[k] and tl[k+1]), k = 0 .. K-2
    choices = []
    for k in range(K - 1):
        e = ed[k]; X = tl[k]; Y = tl[k + 1]
        if e != FREE: choices.append([(e, e, False)])
        else:
            As = [0] if X[1] in COLLIKE else list(range(1, T.mp[X[2]][X[3] % n] + 1))
            Bs = [0] if Y[1] in COLLIKE else list(range(1, T.maxsuf[Y[2]][n] + 1))
            choices.append([(x, y, True) for x in As for y in Bs])
    reasons = collections.Counter()
    for combo in itertools.product(*choices):
        ab = list(combo) + [(0, 0, False)]                    # closing pseudo-junction
        per = []; ok = True
        for k in range(K):
            t = tl[k]
            if t[1] == 'WC': per.append([(0, None, None)]); continue
            bL = ab[k - 1][1] if k > 0 else 0
            aR = ab[k][0] if k < K - 1 else 0
            wildL = ab[k - 1][2] if k > 0 else False
            wildR = ab[k][2] if k < K - 1 else False
            nbL = tl[k - 1][1] if k > 0 else None
            nbR = tl[k + 1][1] if k < K - 1 else None
            penL = (k > 0) and (not wildL) and nbL not in COLLIKE
            penR = (k < K - 1) and (not wildR) and nbR not in COLLIKE
            if t[1] in ('DL', 'DR'):
                c = corner_options(C, t, aR if not wildR else 0, bL if not wildL else 0, penR, penL)
                if c >= INF: ok = False; break
                per.append([(c, None, None)])
            else:
                o = RG.tile_options(C, t, bL, aR, penL, penR)
                if not o: ok = False; break
                per.append(o)
        if not ok: reasons['edge'] += 1; continue
        for sel in itertools.product(*per):
            cost = sum(s[0] for s in sel) + base
            if cost > budget: reasons['cost'] += 1; continue
            nwild = sum(1 for k in range(K - 1) if ab[k][2])
            allow_up = (nwild == 0) and (cost + 4 <= budget)
            tl2 = [(t[0], 'C' if t[1] in COLLIKE else t[1], t[2], t[3]) for t in tl]
            # Gamma_B: open segments (the pseudo-closing junction joins two column-likes, so it never enters a segment)
            closed, segs = build_gamma_lin(C, tl, ab, sel)
            wit = RG.arcs_ok(C, False, segs, allow_up) if segs else 'no segment'
            if not wit: reasons['arc'] += 1; continue
            if S0 and budget - cost < 4:
                r0 = sector0_bead(C, tl, ab, sel, cost, budget, u, ucopy)
                if r0 is None: reasons['sector0'] += 1; continue
                wit += ' ' + r0
            reasons['ALIVE:' + wit] += 1
            return 'alive', dict(reasons)
    return 'dead', dict(reasons)


S0 = True          # apply Lemma S0 (single-arc sectors, remaining budget < 4); level B2 in the report


def side_splits(C, tile, which, e, pen, kmax=5):
    """explicit splits of a column-like's side facing a sector.  which = 'R' (right side: DL's S, a column's S2) or 'L' (left side:
    DR's S, a column's S1); e = the junction edge length (0 = wild / free).  Returns a list of (pieces from the junction downward as
    they appear in the relator reading of the side, a', doubled cost of the tile).  For a column only the side facing the sector is
    split here; its other side is taken with its minimal cost (added by the caller)."""
    T = C.T; n = T.n; typ, i, l = tile[1], tile[2], tile[3]; c = T.rots[i][l:]; Lc = len(c)
    out = []
    if typ == 'DL' or (typ == 'C' and which == 'R'):
        for p2 in RG.splits_fixed(C, c[:Lc - 1], first=e if e > 0 else None, kmax=kmax) if False else []: pass
        res = []
        def rec(pos, parts):
            if parts:
                ap_end = Lc if typ == 'DL' else None
                res.append((tuple(parts), pos))
            if len(parts) >= kmax: return
            for q in range(pos + 1, Lc):
                p = c[pos:q]
                if not C.is_piece(p): break
                if not parts and e > 0 and len(p) != e: continue
                rec(q, parts + [p])
        rec(0, [])
        for parts, pos in res:
            k = len(parts)
            if typ == 'DL':
                ap = c[pos:]
                if not ap or T.pc(i, 0, l + pos) < 4: continue
                out.append((parts, ap, 2 * (k - 1) + (4 if (k == 1 and pen) else 0)))
            else:
                out.append((parts, pos, None))       # column: a' depends on the other side (caller)
        return out
    # left side: DR's S = (pieces) B, a column's S1; pieces listed from the junction downward (B first)
    res = []
    def rec2(end, parts):
        if parts: res.append((tuple(parts), end))
        if len(parts) >= kmax: return
        for q in range(end - 1, 0, -1):
            p = c[q:end]
            if not C.is_piece(p): break
            if not parts and e > 0 and len(p) != e: continue
            rec2(q, parts + [p])
    rec2(Lc, [])
    for parts, end in res:
        k = len(parts)
        if typ == 'DR':
            ap = c[:end]
            if not ap or T.pc(i, n - (Lc - end), n + l) < 4: continue
            out.append((parts, ap, 2 * (k - 1) + (4 if (k == 1 and pen) else 0)))
        else:
            out.append((parts, end, None))
    return out


def sector0_bead(C, tl, ab, sel, cost, budget, u, ucopy):
    """Lemma S0 on every sector of a bead (between consecutive column-likes) whose junctions are all of degree 3 and whose inner
    tiles are all shells: for every explicit split of the two column-likes with at most one side edge below the junction (t = 0),
    within the budget, a relator r = Pi mu (mu nonempty) must exist with a'(C') mu a'(C) a cyclic subword of u^{+-1}; for a bead that
    is the only bead and has a single sector, u_cw = a'(DR) mu a'(DL) followed by the copy letters (orientation-permissive).
    Splits with >= 2 side edges below a junction (t >= 1) are not constrained (escape).  Column-fold escape as in Round 50.
    Returns a witness string, or None if some sector has no consistent choice."""
    T = C.T; n = T.n; K = len(tl)
    us = set()
    for z in (u, inv(u)):
        for p in range(len(z)): us.add(z[p:] + z[:p])
    usub = cyc_subwords(u)
    cols = [k for k in range(K) if tl[k][1] in COLLIKE]
    tags = []
    for a, b in zip(cols, cols[1:]):
        inner = list(range(a + 1, b))
        if not inner: continue
        if tl[a][1] == 'WC' or tl[b][1] == 'WC': tags.append('wc'); continue
        if any(ab[k][2] for k in range(a, b)): tags.append('wild'); continue
        if any(tl[k][1] != 'S' for k in inner): tags.append('Btile'); continue
        # explicit splits of the left column-like (right side) and the right one (left side)
        A = tl[a]; Bt = tl[b]
        penA = True; penB = True              # neighbours inside the sector are shells (non-columns) at degree-3 junctions
        eA = ab[a][0]; eB = ab[b - 1][1]
        minA = sel[a][0]; minB = sel[b][0]
        LA = side_splits(C, A, 'R', eA, penA); LB = side_splits(C, Bt, 'L', eB, penB)
        ok = False; esc = False
        for pa, apA_or_pos, cA in LA:
            for pb, apB_or_pos, cB in LB:
                # costs: corners explicit; columns: approximate with the minimal cost of the whole column (lower bound)
                ca = cA if cA is not None else minA
                cb = cB if cB is not None else minB
                tot = cost - minA - minB + ca + cb
                if tot > budget: continue
                if len(pa) >= 3 or len(pb) >= 3 or tot + 4 <= budget:
                    esc = True; break                       # t >= 1 or room for a degree-4 vertex: Lemma S0 does not apply
                up = [inv(p) for p in reversed(pa[1:])]
                down = [inv(p) for p in reversed(pb[1:])][::-1]
                down = [inv(p) for p in pb[1:]][::-1]
                Pi = ''.join(up) + ''.join(inv(sel[k][1]) for k in inner) + ''.join(inv(p) for p in reversed(pb[1:]))
                # column-fold escape: Pi or Pi^-1 inside a column-like's side word (other than its own occurrence) -> keep
                if A[1] == 'C' or Bt[1] == 'C':
                    esc = True; break                       # columns: explicit a' needs both sides; not constrained here
                if len(Pi) >= n: continue
                mus = set()
                for r in C.R.R:
                    if r.startswith(Pi) and len(r) > len(Pi): mus.add(r[len(Pi):])
                apA = apA_or_pos; apB = apB_or_pos
                for mu in mus:
                    seg = apB + mu + apA
                    if seg not in usub: continue
                    if len(cols) == 2 and ucopy is not None:
                        # the only bead with a single sector: u_cw = seg followed by the copy letters (any orientation)
                        cps = [ucopy, inv(ucopy)] if ucopy else ['']
                        if not any((seg + cp) in us or (inv(seg) + cp) in us or (cp + seg) in us for cp in cps): continue
                    ok = True; break
                if ok: break
            if ok or esc: break
        if esc: tags.append('esc'); continue
        if not ok: return None
        tags.append('S0')
    return 'S0[' + ','.join(tags) + ']'


def build_gamma_lin(C, tl, ab, sel):
    """open segments of Gamma_B for a linear bead tile list (column-likes: C, DL, DR, WC)"""
    T = C.T
    def comp(k):
        t = tl[k]; return T.rots[t[2]][t[3]:]
    segs = []; toks = []
    def flush():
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
    K = len(tl)
    for k in range(K):
        t = tl[k]
        if t[1] in COLLIKE: continue
        if k > 0 and tl[k - 1][1] in COLLIKE and ab[k - 1][2]:
            b = ab[k - 1][1]; Bk = comp(k)[len(comp(k)) - b:]
            toks.append(('W', inv(Bk), set())); toks.append(('M', 'A'))
        cost, M, cuts = sel[k]; Mi = inv(M); L = len(Mi)
        toks.append(('W', Mi, set(L - q for q in cuts)))
        kn = k + 1
        if kn >= K or tl[kn][1] in COLLIKE:
            if kn < K and ab[k][2]:
                Ak = comp(k)[:ab[k][0]]; toks.append(('M', 'A')); toks.append(('W', inv(Ak), set()))
            flush(); toks = []
        elif ab[k][2]:
            Ak = comp(k)[:ab[k][0]]; Bn = comp(kn)[len(comp(kn)) - ab[k][1]:]
            toks += [('M', 'A'), ('W', inv(Ak), set()), ('M', 'N'), ('W', inv(Bn), set()), ('M', 'A')]
        else:
            toks.append(('M', 'N'))
    if toks: flush()
    return False, segs


def analyse(W, u, v, sigma=3, verbose=False, limit=200000):
    C = RG.Ctx(W, v, sigma)
    T = C.T
    if not T.applicable(sigma): return 'NA', {}
    tilings = enum_singular(C, v, u, sigma, limit)
    if len(tilings) > limit: return 'LIMIT', {'tilings': len(tilings)}
    alive = 0; stats = collections.Counter(); used = collections.Counter()
    cache = {}
    for j0, items in tilings:
        beads = [it for it in items if it[0] == 'BEAD']
        ncopy = sum(it[2] for it in items if it[0] == 'F')
        shape = '|'.join((it[1] + ''.join(t[1][0] if t[1] not in ('DL', 'DR') else ('L' if t[1] == 'DL' else 'R') for t in it[2]) + it[4])
                         if it[0] == 'BEAD' else 'F%d' % it[2] for it in items)
        dead = False; why = None
        for b in beads:
            uc = None
            if len(beads) == 1:
                vv = v * 2
                uc = ''.join(vv[(j0 + it[1]) % len(v):(j0 + it[1]) % len(v) + it[2]] for it in items if it[0] == 'F')
            key = (b[1], b[2], b[3], b[4], uc)
            if key not in cache: cache[key] = analyse_bead(C, b, u, len(u) - ncopy, ucopy=uc)
            st, rs = cache[key]
            if st == 'dead':
                dead = True; why = rs; break
        stats[(shape, 'dead' if dead else 'alive')] += 1
        if dead: used.update(why)
        else: alive += 1
        if verbose: print('  tiling j0=%d %s %s %s' % (j0, shape, 'dead' if dead else 'ALIVE', why if dead else ''))
    return ('OPEN' if alive else 'DEAD'), {'tilings': len(tilings), 'shapes': dict(stats), 'used': dict(used)}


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
            f = ln.split()
            if not f or f[0] not in ('SURV', 'W'): continue
            if f[0] == 'SURV': W, u, v = f[2], f[4], f[6]
            else: W, u, v = f[1], f[3], f[5]
            ix += 1
            if ix % NCH != K: continue
            st, info = analyse(W, u, v)
            print('BEAD-%s W %s u %s v %s %s' % (st, W, u, v, info), flush=True)


if __name__ == '__main__':
    main()
