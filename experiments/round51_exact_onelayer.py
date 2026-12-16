#!/usr/bin/env python3
"""Round 51, track exact: an independent implementation of the one-layer identities (Lemma 1L', research/round-51-exact.md
section 2) for sigma-shell diagrams, with the sharper edge counts and the single-arc lemma S0.

Written independently of round50_exact_ring.py's sector / two-layer code.  Shared: the tiling enumerators and tile options
(round50_exact_ring.Ctx, enum_tilings, tile_options; round51_exact_bead.enum_singular, cyc_subwords), the level-A arc lemma
(round50_exact_ring.build_gamma, arcs_ok; round51_exact_bead.build_gamma_lin for beads) and ring lemma I (ring_IA, ring_IB).

For an explicit choice of a tiling (edges, B splits, column / corner splits) with doubled cost c and budget b (2 sigma, or 2 s(B) per
bead), r = b - c is twice the defect of the cells the tiling does not charge.  The checks (all proved in section 2):
  Lemma 1L' (r = 0).  For every sector path Pi (from a column-like C to the next one C', along the inner sides) with attachment points
     a_1 .. a_t, arcs w_0 .. w_t: unless an arc admits a fold (escape, see below), the regions D_j below the arcs are u-tiles with
     4 interior edges, the down-edges g_j are single edges (pieces) to u, and
        rho_0 = w_0 g_1 mu_0,  rho_j = w_j g_{j+1} mu_j g_j^-1,  rho_t = w_t mu_t g_t^-1   (t = 0: rho_0 = w_0 mu_0)
     with edge counts |w_0| = |w_t| = 3, |w_j| = 2 (0 < j < t), |w_0| = 4 if t = 0; the sector's u-arc is mu_t ... mu_0.
     For a closed Gamma (no column): every arc has 2 edges and u_cw = mu_{t-1} ... mu_0 (t = 1: rho = w_0 g mu g^-1).
     The u-arcs combine to u: u_cw = a'(C_0) M(s_{r-1}) a'(C_{r-1}) ... a'(C_1) M(s_0) (annulus with columns), a bead's u-arc
     a'(DR) M(s_k) ... M(s_0) a'(DL) a cyclic subword of u^{+-1} (and all of u_cw with the copy letters when it is the only bead).
  Lemma S0 (r = 2, t = 0).  A sector with no attachment point and r < 4: rho = Pi mu with |Pi| in {4, 5} edges, mu nonempty.
  Escapes (keep the choice; folds = a v-tile below an arc), report section 2.2 (F):
     OL_FOLD=aligned (default): some arc's piece sequence (or its inverse) equals a run of consecutive explicit pieces of a
     column-like's side (junction edges excluded) or, for arcs that are not end arcs of an open sector, of an S / B tile's inner
     side, other than its own pieces (F1, F2), and every arc containing a piece of that run has such a run as well (F3);
     OL_FOLD=loose: Round 50's test (the arc word or its inverse is any subword of a side word / a concatenation of consecutive
     inner-side pieces, other than the arc's own letters).
Orientation-permissive throughout (relators = all rotations of W^{+-1}; u-words = rotations of u^{+-1}).

Bugs fixed during Round 51 (all reported runs use the fixed program): DR splits were taken on the reversed side word; sectors
between two column-likes without inner tile were skipped; Lemma S0 with a single column used a'(C) mu a'(C) instead of a'(C) mu;
truncated singular enumerations are now reported as OPEN-LIMIT.

usage: python3 round51_exact_onelayer.py test SURVFILE [sigma]     one line per candidate: OL-DEAD / OL-OPEN, per-level reasons
       python3 round51_exact_onelayer.py controls                   Round 46's genuine sigma = 2 partners (positive controls)
       python3 round51_exact_onelayer.py one W u v [sigma]
"""
import sys, os, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round50_exact_ring as RG
import round51_exact_bead as BD
from round47_exact_wordlib import Rel, inv

FREE = RG.FREE
FOLD = os.environ.get('OL_FOLD', 'aligned')          # fold escape: 'aligned' (default) or 'loose' (Round 50's test)
COLLIKE = ('C', 'DL', 'DR', 'WC')


def rotations(u):
    s = set()
    for z in (u, inv(u)):
        for p in range(len(z)): s.add(z[p:] + z[:p])
    return s


def cyc_sub(u):
    return BD.cyc_subwords(u)


# --------------------------------------------------------------------------------------- explicit column-like splits (own code)
def pieces_from(C, w, first=None, kmax=5):
    """all splits of w into 1..kmax pieces (first piece of length `first` if given)"""
    out = []
    def rec(pos, parts):
        if pos == len(w):
            out.append(tuple(parts)); return
        if len(parts) >= kmax: return
        for q in range(pos + 1, len(w) + 1):
            p = w[pos:q]
            if not C.is_piece(p): break
            if not parts and first is not None and len(p) != first: continue
            rec(q, parts + [p])
    if w: rec(0, [])
    return out


def collike_splits(C, tile, eL, eR, penL, penR, maxcost):
    """explicit splits (S2 pieces top-down, a', S1 pieces bottom-up, doubled cost) of a column (c = S2 a' S1), a DL (c = S2 a', S1 = ())
    or a DR (c = a' S1, S2 = ()).  eR (eL) = the length of the first piece of S2 (last of S1) at a degree-3 junction, 0 if free.
    Feasibility: the complement of a' is not a product of <= 3 pieces (u strongly reduced).  Costs: column 2(i1 + i2 - 2), corner
    2(i - 1), + 4 for a one-edge side at a degree-3 junction with a non-column neighbour (Col)."""
    T = C.T; n = T.n; typ, i, l = tile[1], tile[2], tile[3]; c = T.rots[i][l:]; Lc = len(c)
    out = []
    if typ == 'DL':
        for x2 in range(1, Lc):
            S2, ap = c[:x2], c[x2:]
            if T.pc(i, 0, l + x2) < 4: continue
            for p2 in pieces_from(C, S2, eR if eR > 0 else None):
                k = len(p2); cost = 2 * (k - 1) + (4 if (k == 1 and penR) else 0)
                if cost <= maxcost: out.append((p2, ap, (), cost))
        return out
    if typ == 'DR':
        for x1 in range(1, Lc):
            ap, S1 = c[:Lc - x1], c[Lc - x1:]
            if T.pc(i, n - x1, n + l) < 4: continue
            for p1 in pieces_from(C, S1, None):
                if eL > 0 and len(p1[-1]) != eL: continue
                k = len(p1); cost = 2 * (k - 1) + (4 if (k == 1 and penL) else 0)
                if cost <= maxcost: out.append(((), ap, p1, cost))
        return out
    # column
    for x2 in range(1, Lc - 1):
        for x1 in range(1, Lc - x2):
            S2, ap, S1 = c[:x2], c[x2:Lc - x1], c[Lc - x1:]
            if T.pc(i, n - x1, n + l + x2) < 4: continue
            for p2 in pieces_from(C, S2, eR if eR > 0 else None, 4):
                for p1 in pieces_from(C, S1, None, 4):
                    if eL > 0 and len(p1[-1]) != eL: continue
                    i2, i1 = len(p2), len(p1)
                    cost = 2 * (i1 + i2 - 2) + (4 if (i1 == 1 and penL) else 0) + (4 if (i2 == 1 and penR) else 0)
                    if cost <= maxcost: out.append((p2, ap, p1, cost))
    return out


# ------------------------------------------------------------------------------------------------------------- paths and arcs
class Path:
    """a path of edges: edges[k] = (word, src) with src = (tile index, role, piece index) ; marks[k] = mark of the vertex before edge
    k ('A' attachment, 'N' not), for an open path also a final mark.  Arcs = maximal edge runs between 'A' marks."""
    def __init__(self):
        self.edges = []; self.marks = []
    def add(self, word, src, mark_before):
        self.edges.append((word, src)); self.marks.append(mark_before)


def arcs_of(path, closed):
    E = path.edges; m = path.marks; K = len(E)
    if closed:
        A = [k for k in range(K) if m[k] == 'A']
        if not A: return None
        arcs = []
        for a, b in zip(A, A[1:] + [A[0] + K]):
            arcs.append([E[q % K] for q in range(a, b)])
        return arcs
    cuts = [0] + [k for k in range(1, K) if m[k] == 'A'] + [K]
    return [E[a:b] for a, b in zip(cuts, cuts[1:])]


def word(es): return ''.join(e[0] for e in es)


def fold_possible(arc, sidewords, innerwords, sidepieces=None):
    """escape test (a v-tile X below the arc: 'fold').  The arc's edges are then consecutive edges of X: consecutive pieces of a
    column-like's side S2 / S1, or consecutive pieces of a non-column tile's inner side M (section 2.4 of the report).
    FOLD = 'aligned' (default): the arc's edge sequence (or its inverse) equals a run of consecutive explicit pieces, other than the
    arc's own edges.  FOLD = 'loose' (Round 50's test): the arc word (or inverse) is any subword of a side word / a concatenation of
    consecutive inner-side pieces, other than the arc's own letters."""
    w = word(arc); iw = inv(w)
    own = set(e[1] for e in arc)
    if FOLD == 'aligned':
        es = tuple(e[0] for e in arc); ies = tuple(inv(e[0]) for e in reversed(arc))
        runs = [((k, role), pcs) for (k, role), pcs in sidepieces.items()] + [((k, 'M'), pcs) for k, pcs in innerwords.items()]
        for (k, role), pcs in runs:
            for x in range(len(pcs)):
                for y in range(x + 1, len(pcs) + 1):
                    run = tuple(pcs[x:y])
                    if run != es and run != ies: continue
                    if run == ies and own == set((k, role, q) for q in range(x, y)): continue     # the arc's own edges
                    return True
        return False
    for key, sw in sidewords.items():
        for cand in (w, iw):
            p = sw[0].find(cand)
            while p >= 0:
                # own occurrence: the arc is made of this side's own pieces at exactly this place
                ownhere = all(s[0] == key[0] and s[1] == key[1] for s in own) and p == sw[1].get(tuple(sorted(own)), -1)
                if not ownhere: return True
                p = sw[0].find(cand, p + 1)
    for key, (pieces) in innerwords.items():
        for x in range(len(pieces)):
            for y in range(x + 1, len(pieces) + 1):
                cw = ''.join(pieces[x:y])
                if cw == w or cw == iw:
                    if all(s[0] == key and s[1] == 'M' for s in own) and len(own) == y - x and \
                            sorted(s[2] for s in own) == list(range(x, y)) and cw == iw:
                        continue                                 # the arc is this tile's own inner side
                    return True
    return False


def fold_matches(arc, innerwords, sidepieces, endarc):
    """aligned fold candidates of one arc: list of (k, role, x, y) = runs of explicit pieces (column-like side pieces, junction edges
    excluded; inner-side pieces of S / B tiles unless the arc is an end arc of an open sector, whose region below touches u along an
    edge and so is not a non-column tile) equal to the arc's piece sequence or its inverse, the arc's own pieces excluded"""
    es = tuple(e[0] for e in arc); ies = tuple(inv(e[0]) for e in reversed(arc))
    own = set(e[1] for e in arc)
    runs = [((k, role), pcs) for (k, role), pcs in sidepieces.items()]
    if not endarc: runs += [((k, 'M'), pcs) for k, pcs in innerwords.items()]
    out = []
    for (k, role), pcs in runs:
        for x in range(len(pcs)):
            for y in range(x + 1, len(pcs) + 1):
                run = tuple(pcs[x:y])
                if run != es and run != ies: continue
                if run == ies and own == set((k, role, q) for q in range(x, y)): continue
                out.append((k, role, x, y))
    return out


def arc_options(C, arc, j, t, closed, sv0):
    """relator decompositions of the region below arc j: list of (g_next, mu, g_prev) (g's '' at sector ends)"""
    w = word(arc); n = C.n; out = []
    if len(w) >= n: return out
    for r in C.R.R:
        if not r.startswith(w): continue
        rest = r[len(w):]; R2 = len(rest)
        nexts = [0] if (not closed and j == t) else range(1, R2)
        for x in nexts:
            prevs = [0] if (not closed and j == 0) else range(1, R2 - x + 1)
            for y in prevs:
                mu = rest[x:R2 - y]
                if not mu: continue
                gn = rest[:x]; gp = inv(rest[R2 - y:]) if y else ''
                if gn and not C.is_piece(gn): continue          # down edges are single edges: pieces
                if gp and not C.is_piece(gp): continue
                out.append((gn, mu, gp))
    return out


def chain_mus(C, arcs, closed, maxn=200000):
    """all mu-concatenations (mu_t ... mu_0) of consistent decompositions (closed: cyclic, t = 1 includes g on both sides)"""
    t = len(arcs) - 1
    opts = [arc_options(C, a, j, t, closed, None) for j, a in enumerate(arcs)]
    if any(not o for o in opts): return set()
    res = set()
    if closed:
        for o0 in opts[0]:
            stack = [(1, o0[0], o0[1], o0[2])]
            while stack:
                j, greq, mus, g0 = stack.pop()
                if j == t + 1:
                    if greq == g0: res.add(mus)
                    continue
                for gn, mu, gp in opts[j]:
                    if gp == greq: stack.append((j + 1, gn, mu + mus, g0))
            if len(res) > maxn: break
        return res
    stack = [(1, o[0], o[1]) for o in opts[0]]
    while stack:
        j, greq, mus = stack.pop()
        if j == t + 1: res.add(mus); continue
        for gn, mu, gp in opts[j]:
            if gp == greq: stack.append((j + 1, gn, mu + mus))
        if len(res) > maxn: break
    return res


# --------------------------------------------------------------------------------------------------- the per-choice check
def sector_paths(C, tl, ab, sel, colsel, closed_ok=True):
    """builds the sector paths (open, between consecutive column-likes) or the closed Gamma.  tl: tiles (o, typ, rot, len) in ccw
    order (cyclic for an annulus; linear for a bead, with the bead's first / last tile column-like); ab[k] = (a_k, b_{k+1}, wild) for
    the junction after tile k; sel[k] = (cost, M, cuts) for non-column tiles; colsel[k] = (S2 pieces, a', S1 pieces, cost).
    Returns (closed, [(left col index, right col index, Path)])."""
    T = C.T; K = len(tl)
    def comp(k): t = tl[k]; return T.rots[t[2]][t[3]:]
    cols = [k for k in range(K) if tl[k][1] in COLLIKE]
    def gamma_tokens(k, path, first_after_col, wild_after_col):
        # tile k (non-column): its contribution, ending at the junction after it
        if first_after_col and wild_after_col:
            b = ab[(k - 1) % K][1]; Bk = comp(k)[len(comp(k)) - b:]
            path.add(inv(Bk), (k, 'B', 0), 'N'); pend = 'A'
        else: pend = 'N' if not first_after_col else 'N'
        cost, M, cuts = sel[k]
        pos = [0] + list(cuts) + [len(M)]
        pcs = [M[pos[q]:pos[q + 1]] for q in range(len(pos) - 1)]
        for q, pc in enumerate(reversed(pcs)):
            idx = len(pcs) - 1 - q
            path.add(inv(pc), (k, 'M', idx), pend if q == 0 else 'A')
        return
    if not cols:
        if not closed_ok: return True, []
        path = Path()
        for k in range(K):
            cost, M, cuts = sel[k]
            pos = [0] + list(cuts) + [len(M)]
            pcs = [M[pos[q]:pos[q + 1]] for q in range(len(pos) - 1)]
            kp = (k - 1) % K
            mk = 'N'
            if ab[kp][2]:
                Bk = comp(k)[len(comp(k)) - ab[kp][1]:]
                path.add(inv(Bk), (k, 'B', 0), 'N'); mk = 'A'
            for q, pc in enumerate(reversed(pcs)):
                path.add(inv(pc), (k, 'M', len(pcs) - 1 - q), mk if q == 0 else 'A')
            if ab[k][2]:
                Ak = comp(k)[:ab[k][0]]
                path.add(inv(Ak), (k, 'A', 0), 'A')
        return True, [(None, None, path)]
    out = []
    linear = tl[0][1] in ('DL', 'WC')          # a bead
    pairs = list(zip(cols, cols[1:])) if linear else [(cols[q], cols[(q + 1) % len(cols)]) for q in range(len(cols))]
    for k0, k1 in pairs:
        inner = []
        k = (k0 + 1) % K
        while k != k1:
            inner.append(k); k = (k + 1) % K
        path = Path()
        p2 = colsel[k0][0] if tl[k0][1] != 'WC' else ()
        wild0 = ab[k0][2]
        upp = list(p2) if wild0 else list(p2[1:])
        idx0 = list(range(len(p2))) if wild0 else list(range(1, len(p2)))
        first = True
        for q, (pc, ix) in enumerate(zip(reversed(upp), reversed(idx0))):
            path.add(inv(pc), (k0, 'S2', ix), 'A' if q > 0 else 'A')
        mk_next = 'N'
        for k in inner:
            kp = (k - 1) % K
            if kp == k0 and wild0:
                b = ab[kp][1]; Bk = comp(k)[len(comp(k)) - b:]
                path.add(inv(Bk), (k, 'B', 0), 'N'); mk_next = 'A'
            elif kp != k0 and ab[kp][2]:
                Bk = comp(k)[len(comp(k)) - ab[kp][1]:]
                path.add(inv(Bk), (k, 'B', 0), 'N'); mk_next = 'A'
            cost, M, cuts = sel[k]
            pos = [0] + list(cuts) + [len(M)]
            pcs = [M[pos[q]:pos[q + 1]] for q in range(len(pos) - 1)]
            for q, pc in enumerate(reversed(pcs)):
                path.add(inv(pc), (k, 'M', len(pcs) - 1 - q), mk_next if q == 0 else 'A')
            mk_next = 'N'
            if ab[k][2]:
                Ak = comp(k)[:ab[k][0]]
                path.add(inv(Ak), (k, 'A', 0), 'A'); mk_next = 'N'
        q1 = colsel[k1][2] if tl[k1][1] != 'WC' else ()
        kprev = (k1 - 1) % K
        wild1 = ab[kprev][2]
        down = list(q1) if wild1 else list(q1[:-1])
        idx1 = list(range(len(q1))) if wild1 else list(range(len(q1) - 1))
        for q, (pc, ix) in enumerate(zip(reversed(down), reversed(idx1))):
            path.add(inv(pc), (k1, 'S1', ix), mk_next if q == 0 else 'A')
            mk_next = 'N'
        if not path.edges: continue                 # the two column-likes share their whole sides: empty sector, M(s) = ''
        path.marks[0] = 'A'
        out.append((k0, k1, path))
    return False, out


def check_choice(C, tl, ab, sel, colsel, u, budget, cost, bead_info=None):
    """Lemma 1L' (r = 0) and S0 (r = 2, t = 0) on one explicit choice.  Returns (status, reason) with status 'dead' / 'alive'."""
    r = budget - cost
    if r >= 4: return 'alive', 'r>=4'
    closed, secs = sector_paths(C, tl, ab, sel, colsel)
    if not secs: return 'alive', 'no-sector'
    sidewords = {}; sidepieces = {}
    for k in range(len(tl)):
        if tl[k][1] in COLLIKE and tl[k][1] != 'WC':
            p2, ap, p1, _ = colsel[k]
            if p2: sidewords[(k, 'S2')] = (''.join(p2), {})
            if p1: sidewords[(k, 'S1')] = (''.join(p1), {})
            # aligned runs: a side edge shared with the neighbouring tile at a degree-3 junction borders that tile, never the
            # region below an arc (arcs consist of inner-side pieces, side remainders and wild-junction edges): excluded (None)
            K = len(tl); lin = tl[0][1] in ('DL', 'WC')
            hasR = not (lin and k == K - 1); hasL = not (lin and k == 0)
            if p2: sidepieces[(k, 'S2')] = ((None,) + tuple(p2[1:])) if (hasR and not ab[k][2]) else tuple(p2)
            if p1: sidepieces[(k, 'S1')] = (tuple(p1[:-1]) + (None,)) if (hasL and not ab[(k - 1) % K][2]) else tuple(p1)
    # own-occurrence positions of a side's pieces: the arc made of pieces idx.. of side key starts at offset sum(len(earlier pieces))
    for key in list(sidewords):
        k, role = key
        pcs = colsel[k][0] if role == 'S2' else colsel[k][2]
        for x in range(len(pcs)):
            for y in range(x + 1, len(pcs) + 1):
                own = tuple(sorted((k, role, q) for q in range(x, y)))
                sidewords[key][1][own] = sum(len(p) for p in pcs[:x])
    innerwords = {}
    for k in range(len(tl)):
        if tl[k][1] in ('S', 'B'):
            cost_k, M, cuts = sel[k]
            pos = [0] + list(cuts) + [len(M)]
            innerwords[k] = [M[pos[q]:pos[q + 1]] for q in range(len(pos) - 1)]
    mus_per = []
    allarcs = []
    for k0, k1, path in secs:
        arcs = arcs_of(path, closed)
        if arcs is None: return 'dead', 'ring-no-attachment'
        allarcs.append(arcs)
    if FOLD == 'aligned':
        # a fold of arc a onto pieces P of a v-tile Y glues a's edges to P's edges; the arcs b containing P's edges then have the
        # tile above a below them, i.e. they fold too: keep the choice only if some arc has a match all of whose arcs b have matches
        where = {}; flat = []
        for si, arcs in enumerate(allarcs):
            for ai, a in enumerate(arcs):
                endarc = (not closed) and (ai == 0 or ai == len(arcs) - 1)
                flat.append((a, endarc))
                for e in a: where[e[1]] = len(flat) - 1
        mt = [fold_matches(a, innerwords, sidepieces, endarc) for a, endarc in flat]
        for ix, (a, endarc) in enumerate(flat):
            for (k, role, x, y) in mt[ix]:
                bs = set(where[(k, role, q)] for q in range(x, y) if (k, role, q) in where)
                if all(mt[b] for b in bs): return 'alive', 'fold-escape'
    elif any(fold_possible(a, sidewords, innerwords, sidepieces) for arcs in allarcs for a in arcs):
        return 'alive', 'fold-escape'
    for (k0, k1, path), arcs in zip(secs, allarcs):
        t = len(arcs) - 1
        ne = [len(a) for a in arcs]
        if r == 0:
            if closed: need = [2] * len(arcs)
            elif t == 0: need = [4]
            else: need = [3] + [2] * (t - 1) + [3]
            if ne != need: return 'dead', 'edges'
        else:          # r = 2
            if closed or t > 0: return 'alive', 'r2-t>0'
            if ne[0] not in (4, 5): return 'dead', 'edges'
        mus = chain_mus(C, arcs, closed)
        if not mus: return 'dead', 'identity'
        mus_per.append((k0, k1, mus))
    # combine with u
    us = rotations(u); usub = cyc_sub(u)
    if closed:
        if any(m in us for m in mus_per[0][2]): return 'alive', 'closed-ok'
        return 'dead', 'u-closed'
    if r == 2:
        # per sector: a'(C') mu a'(C) a cyclic subword of u^{+-1}
        for k0, k1, mus in mus_per:
            a0 = colsel[k0][1] if tl[k0][1] != 'WC' else ''
            a1 = colsel[k1][1] if tl[k1][1] != 'WC' else ''
            if k0 == k1:                                 # annulus with one column: u_cw = a'(C) mu
                if not any((a0 + m) in us for m in mus): return 'dead', 'u-sector'
            elif not any((a1 + m + a0) in usub for m in mus): return 'dead', 'u-sector'
        return 'alive', 'S0-ok'
    # r = 0: all sectors determined
    if bead_info is None:
        # annulus: u_cw = a'(C_0) M(s_{r-1}) a'(C_{r-1}) ... a'(C_1) M(s_0)
        cols = [k for k in range(len(tl)) if tl[k][1] in COLLIKE]
        Ms = {}
        for k0, k1, mus in mus_per: Ms[k0] = mus
        cand = {colsel[cols[0]][1]}
        for ci in range(len(cols) - 1, 0, -1):
            mm = Ms.get(cols[ci], {''})
            cand = {x + m + colsel[cols[ci]][1] for x in cand for m in mm}
            if len(cand) > 300000: return 'alive', 'too-many'
        cand = {x + m for x in cand for m in Ms.get(cols[0], {''})}
        if any(x in us for x in cand): return 'alive', 'sector-ok'
        return 'dead', 'u-annulus'
    # bead: alpha_cw = a'(DR) M(s_k) a'(C_k) ... a'(C_1) M(s_0) a'(DL)
    cols = [k for k in range(len(tl)) if tl[k][1] in COLLIKE]
    Ms = {k0: mus for k0, k1, mus in mus_per}
    cand = {colsel[cols[-1]][1] if tl[cols[-1]][1] != 'WC' else ''}
    for ci in range(len(cols) - 2, -1, -1):
        mm = Ms.get(cols[ci], {''})
        a = colsel[cols[ci]][1] if tl[cols[ci]][1] != 'WC' else ''
        cand = {x + m + a for x in cand for m in mm}
        if len(cand) > 300000: return 'alive', 'too-many'
    only, copyw, maxlen = bead_info
    ok = False
    for x in cand:
        if len(x) > maxlen: continue
        if x not in usub and x not in us: continue
        if only:
            cps = [copyw, inv(copyw)] if copyw else ['']
            if not any((x + cp) in us or (cp + x) in us for cp in cps): continue
        ok = True; break
    return ('alive', 'bead-ok') if ok else ('dead', 'u-bead')


# ----------------------------------------------------------------------------------------------------------- per candidate
def explicit_choices_lin(C, tl, edges):
    T = C.T; n = T.n; K = len(tl); ch = []
    for k in range(K - 1):
        e = edges[k]; X = tl[k]; Y = tl[k + 1]
        if e != FREE: ch.append([(e, e, False)])
        else:
            As = [0] if X[1] in COLLIKE else list(range(1, T.mp[X[2]][X[3] % n] + 1))
            Bs = [0] if Y[1] in COLLIKE else list(range(1, T.maxsuf[Y[2]][n] + 1))
            ch.append([(x, y, True) for x in As for y in Bs])
    return ch


def run_unit(C, tl, ab, budget, base, u, bead_info, stats):
    """all explicit choices of one unit (annulus or bead) with junction data ab; returns True if some choice survives every check"""
    K = len(tl); T = C.T
    per = []
    for k in range(K):
        t = tl[k]
        if t[1] == 'WC': per.append([('WC',)]); continue
        kp = (k - 1) % K; kn = (k + 1) % K
        linear = bead_info is not None
        hasL = not (linear and k == 0); hasR = not (linear and k == K - 1)
        bL = ab[kp][1] if hasL else 0; aR = ab[k][0] if hasR else 0
        wL = ab[kp][2] if hasL else False; wR = ab[k][2] if hasR else False
        penL = hasL and (not wL) and tl[kp][1] not in COLLIKE
        penR = hasR and (not wR) and tl[kn][1] not in COLLIKE
        if t[1] in ('C', 'DL', 'DR'):
            o = collike_splits(C, t, 0 if wL else bL, 0 if wR else aR, penL, penR, budget)
            if not o: return False
            per.append([('COL', x) for x in o])
        else:
            o = RG.tile_options(C, t, bL, aR, penL, penR)
            if not o: return False
            per.append([('T', x) for x in o])
    # minimal-cost bound first
    mins = [min((x[1][3] if x[0] == 'COL' else (x[1][0] if x[0] == 'T' else 0)) for x in p) for p in per]
    if sum(mins) + base > budget: stats['cost'] += 1; return False
    for combo in itertools.product(*per):
        cost = base + sum((x[1][3] if x[0] == 'COL' else (x[1][0] if x[0] == 'T' else 0)) for x in combo)
        if cost > budget: continue
        sel = {}; colsel = {}
        for k, x in enumerate(combo):
            if x[0] == 'T': sel[k] = x[1]
            elif x[0] == 'COL': colsel[k] = x[1]; sel[k] = (x[1][3], None, None)
            else: sel[k] = (0, None, None)
        nwild = sum(1 for k in range(K if bead_info is None else K - 1) if ab[k][2])
        allow_up = (nwild == 0) and (cost + 4 <= budget)
        # arc lemma (Round 50's implementation, applied to the column-like / bead structure)
        if bead_info is None:
            tl2 = [(t[0], 'C' if t[1] in COLLIKE else t[1], t[2], t[3]) for t in tl]
            sel2 = [sel[k] for k in range(K)]
            closed, segs = RG.build_gamma(C, tl2, ab, sel2)
            wit = RG.arcs_ok(C, closed, segs, allow_up)
        else:
            closed, segs = BD.build_gamma_lin(C, tl, ab, [sel[k] for k in range(K)])
            wit = RG.arcs_ok(C, False, segs, allow_up) if segs else 'no segment'
        if not wit: stats['arc'] += 1; continue
        if closed and bead_info is None and [t[1] for t in tl] == ['S', 'S', 'S'] and nwild == 0:
            w, m = segs[0]
            if not (RG.ring_IA(C, w, m, u) or RG.ring_IB(C, w, m, u)): stats['ringI'] += 1; continue
        st, why = check_choice(C, tl, ab, sel, colsel, u, budget, cost, bead_info)
        stats[why] += 1
        if st == 'alive': return True
    return False


def analyse(W, u, v, sigma=3, verbose=False):
    C = RG.Ctx(W, v, sigma); T = C.T
    if not T.applicable(sigma): return 'NA', {}
    stats = collections.Counter(); alive = 0; ntil = 0
    for j0, tiles, edges in RG.enum_tilings(C, v, sigma):
        ntil += 1
        tl = list(tiles); K = len(tl)
        nwild = sum(1 for e in edges if e == FREE)
        choices = []
        for k in range(K):
            e = edges[k]; X = tl[k]; Y = tl[(k + 1) % K]
            if e != FREE: choices.append([(e, e, False)])
            else:
                As = [0] if X[1] == 'C' else list(range(1, T.mp[X[2]][X[3] % T.n] + 1))
                Bs = [0] if Y[1] == 'C' else list(range(1, T.maxsuf[Y[2]][T.n] + 1))
                choices.append([(x, y, True) for x in As for y in Bs])
        ok = False
        for combo in itertools.product(*choices):
            if run_unit(C, tl, list(combo), 2 * sigma, 4 * nwild, u, None, stats): ok = True; break
        if verbose: print('  nonsing', ''.join(t[1] for t in tl), 'alive' if ok else 'dead')
        if ok: alive += 1
    sing = BD.enum_singular(C, v, u, sigma)
    if len(sing) > 200000: return 'OPEN-LIMIT', {'tilings': len(sing)}      # truncated enumeration: no verdict
    for j0, items in sing:
        ntil += 1
        beads = [it for it in items if it[0] == 'BEAD']
        ncopy = sum(it[2] for it in items if it[0] == 'F')
        vv = v * 2
        copyw = ''.join(vv[(j0 + it[1]) % len(v):(j0 + it[1]) % len(v) + it[2]] for it in items if it[0] == 'F')
        dead = False
        for b in beads:
            _, lc, tiles, edges, rc = b
            tl = list(tiles); ed = list(edges)
            if lc == 'w': tl = [(tiles[0][0], 'WC', -1, 0)] + tl; ed = [FREE] + ed
            if rc == 'w': tl = tl + [(tiles[-1][0] + tiles[-1][3], 'WC', -1, 0)]; ed = ed + [FREE]
            nS = sum(1 for t in tl if t[1] == 'S')
            base = 6 * ((lc == 'w') + (rc == 'w')) + 4 * sum(1 for e in edges if e == FREE)
            info = (len(beads) == 1, copyw if len(beads) == 1 else '', len(u) - ncopy - (len(beads) - 1))
            okb = False
            for combo in itertools.product(*explicit_choices_lin(C, tl, ed)):
                ab = list(combo) + [(0, 0, False)]
                if run_unit(C, tl, ab, 2 * nS, base, u, info, stats): okb = True; break
            if not okb: dead = True; break
        if verbose: print('  sing', '|'.join(''.join(t[1] for t in it[2]) if it[0] == 'BEAD' else 'F' for it in items), 'dead' if dead else 'alive')
        if not dead: alive += 1
    return ('OPEN' if alive else 'DEAD'), {'tilings': ntil, 'alive': alive, 'stats': dict(stats)}


def controls():
    tot = collections.Counter()
    for ln in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'round46_exact_validate.txt')):
        if not ln.startswith('PAIR'): continue
        f = ln.split()
        if '2P2<n' not in f[1]: continue
        W = f[f.index('W') + 1]; u = f[f.index('u') + 1]; v = f[f.index('v') + 1]; R = Rel(W)
        if not (R.c7() and not R.p3()): continue
        st, info = analyse(W, u, v, sigma=2)
        tot[st] += 1
        print('CTRL', st, W, u, v, info, flush=True)
    print('# controls', dict(tot))


def main():
    mode = sys.argv[1]
    if mode == 'one':
        W, u, v = sys.argv[2:5]; sig = int(sys.argv[5]) if len(sys.argv) > 5 else 3
        print(analyse(W, u, v, sig, verbose=True)); return
    if mode == 'controls': controls(); return
    if mode == 'test':
        fn = sys.argv[2]; sig = int(sys.argv[3]) if len(sys.argv) > 3 else 3
        K, NCH = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
        ix = -1
        for ln in open(fn):
            f = ln.split()
            if not f or f[0] not in ('SURV', 'W'): continue
            if f[0] == 'SURV': W, u, v = f[2], f[4], f[6]
            else: W, u, v = f[1], f[3], f[5]
            ix += 1
            if ix % NCH != K: continue
            st, info = analyse(W, u, v, sig)
            print('OL-%s W %s u %s v %s %s' % (st, W, u, v, info), flush=True)


if __name__ == '__main__':
    main()
