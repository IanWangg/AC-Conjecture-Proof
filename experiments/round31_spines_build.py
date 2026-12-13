#!/usr/bin/env python3
"""Round 31 `spines`: special spines of balanced presentations (r1, r2) in which r1 is a T(2,P)
torus relator (P odd >= 3), by extending the Fagan-McCammond (FM) model.

Model (FM, arXiv 2611.31420, generalised).  S = R/2Z is the P-fold circle, M = [0,1] x R modulo
g(x,y) = (1-x, y+P) is the Moebius band; the boundary point (x,y) of M has boundary coordinate
beta = y + P*x (mod 2P), lies over s = beta mod 2 in S, on sheet ("leaf") floor(beta/2) mod P.
M u S is the double mapping cylinder of Z/2 <- Z -> Z/P, i.e. a K(<u,v | u^2 = v^P>) up to
3-deformation (u = core of M, v = S).

Resolution of the P-fold line: over each s the cone on the P sheets is replaced by a trivalent
tree, encoded as a triangulation Delta(s) of a P-gon (polygon vertices 0..P-1, side q = {q,q+1}
<-> leaf q; triangles <-> internal tree vertices <-> triple lines; diagonals <-> internal tree
edges <-> internal sheets).  Delta is constant between flip times; at a flip time (a diagonal
exchange) the polyhedron has a true vertex.  Monodromy: Delta(2-) = rho^{-1}(Delta(0+)) with
rho(q) = q+1 (continuous leaf q at s = 2 is leaf q+1 at s = 0).  Default: Delta(0+) = fan at a
vertex a, P-3 flips to the fan at a-1.  For P = 3 there is one triangle and no flip (FM's case).

The second relator is a loop gamma made of m straight arcs A_i across M (pairwise disjoint in M,
FM's strip construction with P strips) joined at the vertex times c_i in S; at c_i gamma passes
through the tree Delta(c_i) from the leaf of A_{i-1}'s end to the leaf of A_i's start, crossing
one triple line per triangle on the dual path (each crossing is a true vertex).  A disc D is
attached along gamma.  Faces: D, the pieces of the internal sheets cut by gamma, and the m regions
of M between consecutive arcs (each extended through the leaf collars up to the triple lines).

Output: faces as cyclic lists of signed edge labels (Matveev form, as round25_kingtv_core and
round27_nullsector_core.SP expect).

Class of gamma [proved in research/round-31-spines.md, Lemma 2.2]: in pi_1 = <u,v | u^2 = v^P>,
gamma ~ prod_i u^{m_i} v^{k_i}, m_i = n(start A_i) - n(end A_i), k_i = (beta(end A_i) -
beta(start A_{i+1}))/2, beta normalised to [0,2P), n(x,y) = (beta - y)/P.
"""
import itertools
import os
import sys
from fractions import Fraction as Fr
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


# ----------------------------------------------------------------------------------------------
# free group words: lists of non-zero ints (1 = first generator, -1 its inverse, ...)
def winv(w):
    return [-x for x in reversed(w)]


def freered(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def cycred(w):
    w = freered(w)
    while len(w) >= 2 and w[0] == -w[-1]:
        w = w[1:-1]
    return w


def parse(s, letters="xy"):
    out = []
    for ch in s:
        if ch in letters:
            out.append(letters.index(ch) + 1)
        elif ch.lower() in letters:
            out.append(-(letters.index(ch.lower()) + 1))
        else:
            raise ValueError(ch)
    return out


def wstr(w, letters="xy"):
    return "".join(letters[abs(x) - 1] if x > 0 else letters[abs(x) - 1].upper() for x in w)


def subst(w, images):
    """images: dict gen -> word."""
    out = []
    for x in w:
        out += images[x] if x > 0 else winv(images[-x])
    return freered(out)


# ----------------------------------------------------------------------------------------------
# normal forms in the torus knot group G_P = <u, v | u^2 = v^P> = Z *_Z Z (u = 1, v = 2)
def torus_nf(w, P):
    """Return (e, syl): c^e times the cyclically reduced alternating syllable sequence syl
    (('u',1) or ('v',b), 1 <= b <= P-1), c = u^2 = v^P central.  Two elements whose cyclically
    reduced forms have length >= 2 are conjugate iff the e agree and the syllable sequences are
    cyclic rotations of each other (conjugacy theorem for amalgamated products; C is central)."""
    e = 0
    syl = []
    for x in w:
        t, mod = ('u', 2) if abs(x) == 1 else ('v', P)
        d = 1 if x > 0 else -1
        if syl and syl[-1][0] == t:
            syl[-1][1] += d
        else:
            syl.append([t, d])
        q, r = divmod(syl[-1][1], mod)
        e += q
        syl[-1][1] = r
        if r == 0:
            syl.pop()
    while len(syl) >= 2 and syl[0][0] == syl[-1][0]:
        t = syl[0][0]
        mod = 2 if t == 'u' else P
        syl[0][1] += syl[-1][1]
        syl.pop()
        q, r = divmod(syl[0][1], mod)
        e += q
        syl[0][1] = r
        if r == 0:
            syl.pop(0)
    return e, tuple((t, b) for t, b in syl)


def torus_conj_key(w, P):
    e, syl = torus_nf(w, P)
    n = len(syl)
    if n == 0:
        return (e, ())
    return (e, min(syl[r:] + syl[:r] for r in range(n)))


def torus_conjugate_pm(w1, w2, P):
    """True iff w1 is conjugate to w2 or w2^{-1} in G_P (needs syllable length >= 2 or exact match)."""
    k1 = torus_conj_key(w1, P)
    return k1 == torus_conj_key(w2, P) or k1 == torus_conj_key(winv(w2), P)


# ----------------------------------------------------------------------------------------------
# triangulations of the P-gon
def side(q, P):
    return frozenset((q % P, (q + 1) % P))


def tri_edges(t):
    a, b, c = sorted(t)
    return [frozenset((a, b)), frozenset((b, c)), frozenset((a, c))]


def is_side(e, P):
    a, b = sorted(e)
    return (b - a) % P in (1, P - 1)


def fan(a, P):
    return {frozenset((a % P, (a + j) % P, (a + j + 1) % P)) for j in range(1, P - 1)}


def rot(t, k, P):
    return frozenset((x + k) % P for x in t)


def diag_sideA(d, P):
    """the polygon vertices strictly inside the short arc of the diagonal d (P odd)."""
    a, b = sorted(d)
    inner = set(range(a + 1, b))
    outer = {x % P for x in range(b + 1, a + P)}
    assert len(inner) != len(outer)
    return inner if len(inner) < len(outer) else outer


def flip(T, d):
    ts = [t for t in T if d <= t]
    assert len(ts) == 2, (d, T)
    t1, t2 = ts
    (b,) = t1 - d
    (e,) = t2 - d
    a, c = sorted(d)
    n1 = frozenset((a, b, e))
    n2 = frozenset((c, b, e))
    T2 = (T - {t1, t2}) | {n1, n2}
    return T2, (t1, t2), (n1, n2), frozenset((b, e))


def fan_flip_sequence(a, P):
    """diagonals to flip, in order, taking fan(a) to fan(a-1)."""
    seq = []
    T = fan(a, P)
    for j in range(P - 2, 1, -1):
        d = frozenset((a % P, (a + j) % P))
        seq.append(d)
        T, _, _, _ = flip(T, d)
    assert T == fan(a - 1, P), (T, fan(a - 1, P))
    return seq


def dual_path(T, q_in, q_out, P):
    """triangles and crossed diagonals on the dual path from side q_in to side q_out."""
    adj = defaultdict(list)
    tl = list(T)
    for t in tl:
        for e in tri_edges(t):
            if not is_side(e, P):
                adj[e].append(t)
    start = [t for t in tl if side(q_in, P) <= t][0]
    goal = [t for t in tl if side(q_out, P) <= t][0]
    prev = {start: None}
    stack = [start]
    while stack:
        t = stack.pop()
        for e in tri_edges(t):
            if is_side(e, P):
                continue
            for t2 in adj[e]:
                if t2 not in prev:
                    prev[t2] = (t, e)
                    stack.append(t2)
    path = [goal]
    diags = []
    while path[-1] != start:
        t, e = prev[path[-1]]
        diags.append(e)
        path.append(t)
    path.reverse()
    diags.reverse()
    return path, diags


# ----------------------------------------------------------------------------------------------
class UF:
    def __init__(self):
        self.p = {}

    def f(self, a):
        self.p.setdefault(a, a)
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def u(self, a, b):
        ra, rb = self.f(a), self.f(b)
        if ra != rb:
            self.p[ra] = rb


def strip_arcs(P, seq, offset=None):
    """FM's strip construction with P strips: arc i from (x_i, i/m - j_i) to (1-x_i, (i+1)/m - j_i),
    x_i = (i + j_i) mod 2, so that the vertex v_i sits at c_i = i/m + (i mod 2) in S = R/2Z.
    All heights are shifted by `offset` (default 1/(2m)), an isotopy that moves the vertex times off
    s = 0 (where the sweep is cut) without changing any leaf."""
    m = len(seq)
    if offset is None:
        offset = Fr(1, 2 * m)
    arcs = []
    for i, j in enumerate(seq):
        x0 = (i + j) % 2
        arcs.append(((x0, Fr(i, m) - j + offset), (1 - x0, Fr(i + 1, m) - j + offset)))
    return arcs


def bpt(pt, P):
    """boundary coordinate beta in [0, 2P), time s in [0,2), leaf, and n with g^n(pt) on side 0."""
    x, y = pt
    beta = (y + P * x) % (2 * P)
    n = (beta - y) / P
    assert n == int(n)
    return beta, beta % 2, int(beta // 2), int(n)


def arcs_disjoint(arcs, P):
    lifts = []
    for idx, (a, b) in enumerate(arcs):
        for k in range(-2, 3):
            pa = (a[0] if k % 2 == 0 else 1 - a[0], a[1] + P * k)
            pb = (b[0] if k % 2 == 0 else 1 - b[0], b[1] + P * k)
            lifts.append((idx, pa, pb, k))
    lifts.sort(key=lambda L: (L[1][1] + L[2][1]) / 2)
    for sd in (0, 1):
        hs = [L[1][1] if L[1][0] == sd else L[2][1] for L in lifts]
        if not all(hs[q] < hs[q + 1] for q in range(len(hs) - 1)):
            return False, lifts
    return True, lifts


def gamma_word(arcs, P):
    """the class of gamma as a word in u = 1, v = 2 (Lemma 2.2)."""
    m = len(arcs)
    w = []
    for i in range(m):
        ba, sa, la, na = bpt(arcs[i][0], P)
        bb, sb, lb, nb = bpt(arcs[i][1], P)
        bn, sn, ln, nn = bpt(arcs[(i + 1) % m][0], P)
        assert sb == sn, "arcs do not close up"
        mi = na - nb
        ki = (bb - bn) / 2
        assert ki == int(ki)
        ki = int(ki)
        w += [1] * mi if mi > 0 else [-1] * (-mi)
        w += [2] * ki if ki > 0 else [-2] * (-ki)
    return freered(w)


def build_spine(P, arcs, fan_vertex=0, flip_times=None, check=True):
    """Build the special polyhedron for the arc system `arcs` (list of ((x,y),(x',y'))).
    flip_times: list of P-3 times in (0,2) (distinct from the vertex times), increasing.
    Returns (faces, info)."""
    m = len(arcs)
    ok, lifts = arcs_disjoint(arcs, P)
    if not ok:
        raise ValueError("arcs cross")
    # vertex times and leaves
    cs = []
    lin, lout = [], []
    for i in range(m):
        ba, sa, la, na = bpt(arcs[i][0], P)
        bp, sp_, lp, np_ = bpt(arcs[i - 1][1], P)
        if sa != sp_:
            raise ValueError("arcs do not close up")
        cs.append(sa)
        lout.append(la)
        lin.append(lp)
    if len(set(cs)) != m:
        raise ValueError("vertex times not distinct")
    for i in range(m):
        if lin[i] == lout[i]:
            raise ValueError("U-turn at a vertex")
    nfl = P - 3
    flips = fan_flip_sequence(fan_vertex, P) if P > 3 else []
    if flip_times is None:
        flip_times = [Fr(2 * (k + 1), 2 * nfl + 2) + Fr(1, 997) for k in range(nfl)]
    assert len(flip_times) == nfl
    for f in flip_times:
        if f in cs or not (0 < f < 2):
            raise ValueError("bad flip time")
    events = sorted([(c, 'x', i) for i, c in enumerate(cs)] + [(f, 'f', k) for k, f in enumerate(flip_times)])
    if [e[2] for e in events if e[1] == 'f'] != list(range(nfl)):
        raise ValueError("flip times not increasing")

    nid = [0]

    def new_id():
        nid[0] += 1
        return nid[0]
    T = set(fan(fan_vertex, P)) if P > 3 else {frozenset((0, 1, 2))}
    T0 = set(T)
    cur = {}             # triangle -> current segment id
    init_seg = {}        # triangle at s=0 -> its first segment id
    pieces = []          # closed pieces: dict(d, bot, top, A, B)
    openp = {}           # diagonal -> open piece
    leafline = defaultdict(list)   # side q -> [(start time, seg id)]
    nverts = [0]
    gamma_b = {}         # (i, p) -> segment id of the gamma piece crossing the p-th diagonal at c_i

    def register(t, sid, time):
        for e in tri_edges(t):
            if is_side(e, P):
                q = min(e) if (max(e) - min(e)) == 1 else max(e)
                leafline[q].append((time, sid))
            else:
                pc = openp[e]
                if t_in_sideA(t, e):
                    pc['A'].append(sid)
                else:
                    pc['B'].append(sid)

    def t_in_sideA(t, d):
        (third,) = t - d
        return third in diag_sideA(d, P)

    # init
    for d in [e for t in T for e in tri_edges(t) if not is_side(e, P)]:
        if d not in openp:
            openp[d] = dict(d=d, bot=('cut0', d), top=None, A=[], B=[])
    for t in sorted(T, key=sorted):
        sid = new_id()
        cur[t] = sid
        init_seg[t] = sid
        register(t, sid, Fr(0))
    path_info = {}
    for (time, kind, idx) in events:
        if kind == 'f':
            d = flips[idx]
            T2, (t1, t2), (n1, n2), dn = flip(T, d)
            nverts[0] += 1
            pc = openp.pop(d)
            pc['top'] = ('flip',)
            pieces.append(pc)
            for t in (t1, t2):
                del cur[t]
            T = T2
            openp[dn] = dict(d=dn, bot=('flip',), top=None, A=[], B=[])
            for t in (n1, n2):
                sid = new_id()
                cur[t] = sid
                register(t, sid, time)
        else:
            i = idx
            tris, diags = dual_path(T, lin[i], lout[i], P)
            path_info[i] = (tris, diags)
            nverts[0] += len(tris)
            for p_, d in enumerate(diags):
                b = new_id()
                gamma_b[(i, p_)] = b
                # gamma goes from tris[p_] to tris[p_+1]
                A_to_B = t_in_sideA(tris[p_], d)
                pc = openp.pop(d)
                pc['top'] = ('g', b, not A_to_B)   # top: word goes B -> A; + if gamma goes B->A
                pieces.append(pc)
                openp[d] = dict(d=d, bot=('g', b, A_to_B), top=None, A=[], B=[])
            for t in tris:
                sid = new_id()
                cur[t] = sid
                register(t, sid, time)
    # end of period: glue s=2 to s=0 via rho
    uf = UF()
    assert {rot(t, 1, P) for t in T} == T0, "monodromy mismatch"
    for t in T:
        uf.u(cur[t], init_seg[rot(t, 1, P)])
    # pieces open at s=2 merge with pieces open at s=0 (bot = cut0) of rho(d)
    first = {}
    rest = []
    for pc in pieces:
        if pc['bot'][0] == 'cut0':
            first[pc['bot'][1]] = pc
        else:
            rest.append(pc)
    for d, pc in list(openp.items()):
        if pc['bot'][0] == 'cut0':
            first.setdefault(d, None)
    merged = []
    finals = list(openp.values())
    used_first = set()
    for pc in finals:
        dd = frozenset(rot(pc['d'], 1, P))
        nxt = first.get(dd)
        if nxt is None:
            # the s=0 piece of rho(d) is itself still open (diagonal never cut in the period)
            nxt = openp.get(dd)
            if nxt is None or nxt['bot'][0] != 'cut0':
                raise ValueError("no s=0 piece for %s" % sorted(dd))
        used_first.add(dd)
        merged.append((pc, nxt))
    # chains: a final piece whose successor is also final (never cut) must be followed further
    final_set = {id(pc) for pc in finals}
    succ = {id(a): b for a, b in merged}
    heads = [pc for pc in finals if pc['bot'][0] != 'cut0']
    newpieces = list(rest)
    seen_final = set()
    for h in heads:
        chain = [h]
        x = h
        while True:
            y = succ[id(x)]
            if id(y) in final_set:
                if id(y) in seen_final or y is h:
                    raise ValueError("annular sheet")
                chain.append(y)
                seen_final.add(id(y))
                x = y
            else:
                chain.append(y)
                break
        A, B = [], []
        for c in chain:
            A += c['A']
            B += c['B']
        newpieces.append(dict(d=h['d'], bot=h['bot'], top=chain[-1]['top'], A=A, B=B))
        seen_final.add(id(h))
    for pc in finals:
        if pc['bot'][0] == 'cut0' and id(pc) not in seen_final:
            raise ValueError("annular sheet (uncut diagonal)")
    pieces = newpieces

    def canon(sid):
        return uf.f(sid)

    def dedupe(seq):
        out = []
        for s_ in seq:
            c = canon(s_)
            if not out or out[-1] != c:
                out.append(c)
        return out
    faces = []
    for pc in pieces:
        w = []
        if pc['bot'][0] == 'g':
            w.append(pc['bot'][1] if pc['bot'][2] else -pc['bot'][1])
        w += dedupe(pc['B'])
        if pc['top'][0] == 'g':
            w.append(pc['top'][1] if pc['top'][2] else -pc['top'][1])
        w += [-s_ for s_ in reversed(dedupe(pc['A']))]
        faces.append(w)
    # gamma arc segments a_i
    gamma_a = {i: new_id() for i in range(m)}
    # disc
    D = []
    for i in range(m):
        tris, diags = path_info[i]
        D += [gamma_b[(i, p_)] for p_ in range(len(diags))]
        D.append(gamma_a[i])
    faces.append(D)

    # leaf lines as functions of beta
    for q in leafline:
        leafline[q].sort(key=lambda z: z[0])

    def side_path(b1, b2):
        """segments along the leaf lines for boundary coordinates beta in [b1, b2] (reals)."""
        out = []
        k = int(b1 // 2)
        while 2 * k < b2:
            q = k % P
            lo = max(b1, 2 * k) - 2 * k
            hi = min(b2, 2 * k + 2) - 2 * k
            L = leafline[q]
            for idx2, (st, sid) in enumerate(L):
                en = L[idx2 + 1][0] if idx2 + 1 < len(L) else Fr(2)
                # segment occupies [st, en); include if it meets [lo, hi) with positive length
                if en > lo and st < hi:
                    out.append(sid)
            k += 1
        return dedupe(out)
    # M regions
    for q in range(len(lifts) - 1):
        lo, hi = lifts[q], lifts[q + 1]
        if lo[3] != 0:
            continue

        def ends(L):
            p_ = {L[1][0]: L[1][1], L[2][0]: L[2][1]}
            return p_[0], p_[1]
        lo0, lo1 = ends(lo)
        hi0, hi1 = ends(hi)
        w = [gamma_a[lo[0]] if lo[1][0] == 0 else -gamma_a[lo[0]]]
        w += side_path(lo1 + P, hi1 + P)
        w.append(gamma_a[hi[0]] if hi[1][0] == 1 else -gamma_a[hi[0]])
        w += [-s_ for s_ in reversed(side_path(lo0, hi0))]
        faces.append(w)
    # relabel edges 1..E
    labels = {}
    out = []
    for f in faces:
        g = []
        for x in f:
            c = canon(abs(x))
            if c not in labels:
                labels[c] = len(labels) + 1
            g.append(labels[c] if x > 0 else -labels[c])
        out.append(g)
    info = dict(P=P, m=m, V=nverts[0], flips=nfl, crossings=sum(len(path_info[i][0]) for i in range(m)),
                cs=[str(c) for c in cs], lin=lin, lout=lout)
    return out, info


# ----------------------------------------------------------------------------------------------
# Q**-verification: Tietze eliminations, Whitehead reduction, conjugacy in G_P
def tietze_to_two(ngens, rels, log=None, rng=None):
    """Eliminate generators using relators in which they occur exactly once (each such step is a
    Q**-sequence: automorphism g -> g w^{-1}, deletion of g from the other relators by
    multiplication with conjugates of g^{+-1}, destabilisation).  Returns (gens, rels)."""
    rels = [cycred(r) for r in rels]
    gens = set(range(1, ngens + 1))
    while len(gens) > 2:
        best = None
        for ri, r in enumerate(rels):
            cnt = defaultdict(int)
            for x in r:
                cnt[abs(x)] += 1
            for g_, c in cnt.items():
                if c == 1:
                    cand = (len(r) if rng is None else rng.random(), ri, g_)
                    if best is None or cand < best:
                        best = cand
        if best is None:
            break
        _, ri, g_ = best
        r = rels[ri]
        pos = [k for k, x in enumerate(r) if abs(x) == g_][0]
        rr = r[pos:] + r[:pos]          # rr = g^{e} w
        if rr[0] < 0:
            rr = winv(rr)
            pos = [k for k, x in enumerate(rr) if abs(x) == g_][0]
            rr = rr[pos:] + rr[:pos]
        assert rr[0] == g_
        val = winv(rr[1:])               # g = w^{-1}
        newrels = []
        for k, s_ in enumerate(rels):
            if k == ri:
                continue
            t = []
            for x in s_:
                if x == g_:
                    t += val
                elif x == -g_:
                    t += winv(val)
                else:
                    t.append(x)
            newrels.append(cycred(t))
        if log is not None:
            log.append((g_, rr))
        rels = newrels
        gens.discard(g_)
    return sorted(gens), rels


def relabel_two(gens, rels):
    mp = {g_: k + 1 for k, g_ in enumerate(gens)}
    return [[mp[abs(x)] * (1 if x > 0 else -1) for x in r] for r in rels]


def whitehead_moves():
    """generators of Aut(F2) acting on words in 1, 2 (Nielsen moves)."""
    a, b = 1, 2
    A, B = -1, -2
    imgs = [
        {1: [a, b], 2: [b]}, {1: [a, B], 2: [b]}, {1: [b, a], 2: [b]}, {1: [B, a], 2: [b]},
        {1: [a], 2: [b, a]}, {1: [a], 2: [b, A]}, {1: [a], 2: [a, b]}, {1: [a], 2: [A, b]},
        {1: [b], 2: [a]}, {1: [A], 2: [b]}, {1: [a], 2: [B]},
    ]
    return imgs


def compose(f, g):
    """(f o g)(x) = f(g(x)) as image dicts."""
    return {k: subst(g[k], f) for k in (1, 2)}


def find_auto_to(word, target, maxlen_extra=0, max_nodes=200000):
    """Find alpha in Aut(F2) with alpha(word) cyclically equal to target^{+-1} (as cyclic words),
    by greedy Whitehead reduction followed by BFS at minimal length.  Returns image dict or None."""
    def cyc_eq(w1, w2):
        if len(w1) != len(w2):
            return False
        if not w1:
            return True
        s1 = w1 + w1
        n = len(w2)
        return any(s1[k:k + n] == w2 for k in range(n))
    tgt = cycred(target)
    tgts = [tgt, cycred(winv(tgt))]
    ident = {1: [1], 2: [2]}
    moves = whitehead_moves()
    cur, cw = ident, cycred(word)
    improved = True
    while improved:
        improved = False
        for mv in moves:
            nw = cycred(subst(cw, mv))
            if len(nw) < len(cw):
                cur, cw = compose(mv, cur), nw
                improved = True
                break
    if len(cw) != len(tgt):
        return None
    from collections import deque
    seen = {tuple(cw)}
    dq = deque([(cw, cur)])
    while dq and len(seen) < max_nodes:
        w, al = dq.popleft()
        for t in tgts:
            if cyc_eq(w, t):
                return al
        for mv in moves:
            nw = cycred(subst(w, mv))
            if len(nw) == len(w) and tuple(nw) not in seen:
                seen.add(tuple(nw))
                dq.append((nw, compose(mv, al)))
    return None


def verify_spine(faces, P, r2_uv, SPclass, tries=200, seed=31):
    """verify_spine_once with the deterministic elimination order, then randomised orders."""
    import random
    rng = random.Random(seed)
    res = verify_spine_once(faces, P, r2_uv, SPclass, None)
    k = 0
    while not res['ok'] and k < tries:
        k += 1
        res = verify_spine_once(faces, P, r2_uv, SPclass, rng)
    res['attempts'] = k + 1
    return res


def cell_presentation(faces, rng=None):
    """pi_1 presentation of the polyhedron given by its disk words: generators = edges of the
    singular graph outside a spanning tree (random if rng is given), relators = disk words.
    Vertices are read off the corners exactly as in round25_kingtv_core.from_matveev."""
    def end_of(x):
        return (abs(x), 1) if x > 0 else (abs(x), 0)

    def start_of(x):
        return (abs(x), 0) if x > 0 else (abs(x), 1)
    uf = UF()
    edges = sorted({abs(x) for f in faces for x in f})
    for f in faces:
        n = len(f)
        for k in range(n):
            uf.u(end_of(f[k]), start_of(f[(k + 1) % n]))
    vert = {}
    for e in edges:
        for sd in (0, 1):
            r = uf.f((e, sd))
            vert.setdefault(r, len(vert))
    ends = {e: (vert[uf.f((e, 0))], vert[uf.f((e, 1))]) for e in edges}
    order = list(edges)
    if rng is not None:
        rng.shuffle(order)
    tuf = UF()
    tree = set()
    for e in order:
        a, b = ends[e]
        if tuf.f(a) != tuf.f(b):
            tuf.u(a, b)
            tree.add(e)
    gens = [e for e in edges if e not in tree]
    gi = {e: k + 1 for k, e in enumerate(gens)}
    rels = [[(gi[abs(x)] if x > 0 else -gi[abs(x)]) for x in f if abs(x) in gi] for f in faces]
    return len(gens), rels


def verify_spine_once(faces, P, r2_uv, SPclass, rng):
    """Compute the cellular presentation of the polyhedron, Tietze-reduce it to two generators,
    find an automorphism taking one relator to u^2 v^{-P} and test whether the other is conjugate
    to r2_uv^{+-1} in G_P.  Returns a dict with the evidence."""
    if rng is None:
        S = SPclass(faces, "spine")
        ng, rels = S.presentation()
    else:
        ng, rels = cell_presentation(faces, rng)
    log = []
    gens, rels2 = tietze_to_two(ng, rels, log, rng)
    res = dict(ngens=ng, nrels=len(rels), after=len(gens), rels2=None, ok=False, cell_presentation=rels,
               tietze_log=[(g_, wstr(r, "abcdefghijklmnopqrstuvwxyz" * 0 + "".join(chr(97 + q % 26) for q in range(64)))
                            if False else r) for g_, r in log])
    if len(gens) != 2 or len(rels2) != 2:
        res['reason'] = "Tietze stopped at %d generators" % len(gens)
        return res
    rr = relabel_two(gens, rels2)
    res['rels2'] = [wstr(r, "ab") for r in rr]
    torus = [1, 1] + [-2] * P
    for i in (0, 1):
        al = find_auto_to(rr[i], torus)
        if al is None:
            continue
        other = cycred(subst(rr[1 - i], al))
        if torus_conjugate_pm(other, r2_uv, P):
            res.update(ok=True, auto={k: wstr(v, "uv") for k, v in al.items()}, torus_index=i,
                       other_uv=wstr(other, "uv"))
            return res
        res['other_uv_fail'] = wstr(other, "uv")
    res['reason'] = "no automorphism/conjugacy match"
    return res


# ----------------------------------------------------------------------------------------------
def search_strips(P, r2uv, m=None, limit=50, maxnodes=5_000_000):
    """All FM strip sequences j in {0..P-1}^m whose loop is conjugate to r2uv^{+-1} in G_P and whose
    arcs are disjoint.  Pruned by the syllable residues of the target (up to rotation/inversion)."""
    targets = []
    for w in (r2uv, winv(r2uv)):
        e, syl = torus_nf(w, P)
        vs = [b for t, b in syl if t == 'v']
        if syl and syl[0][0] == 'v':
            syl = syl[1:] + syl[:1]
        vs = [b for t, b in syl if t == 'v']
        n = len(vs)
        for r in range(n):
            targets.append((e, tuple(vs[r:] + vs[:r])))
    targets = sorted(set(targets))
    if m is None:
        m = len(targets[0][1])
    key_targets = {torus_conj_key(r2uv, P), torus_conj_key(winv(r2uv), P)}
    found = []
    nodes = [0]
    # precompute per-position quantities from (i, j_i): start/end beta
    def ends(i, j):
        x0 = (i + j) % 2
        off = Fr(1, 2 * m)
        a = (x0, Fr(i, m) - j + off)
        b = (1 - x0, Fr(i + 1, m) - j + off)
        return a, b
    pre = {}
    for i in range(m):
        for j in range(P):
            a, b = ends(i, j)
            ba, sa, la, na = bpt(a, P)
            bb, sb, lb, nb = bpt(b, P)
            pre[(i, j)] = (ba, bb, na - nb)
    for (e, vs) in targets:
        def rec(i, seq):
            nodes[0] += 1
            if nodes[0] > maxnodes or len(found) >= limit:
                return
            if i == m:
                # closing residue
                bb = pre[(m - 1, seq[-1])][1]
                ba0 = pre[(0, seq[0])][0]
                k = (bb - ba0) / 2
                if int(k) % P != vs[m - 1] % P:
                    return
                arcs = strip_arcs(P, seq)
                if not arcs_disjoint(arcs, P)[0]:
                    return
                if torus_conj_key(gamma_word(arcs, P), P) in key_targets:
                    found.append(tuple(seq))
                return
            for j in range(P):
                if i >= 1:
                    bb = pre[(i - 1, seq[-1])][1]
                    ba = pre[(i, j)][0]
                    k = (bb - ba) / 2
                    if k != int(k) or int(k) % P != vs[i - 1] % P:
                        continue
                rec(i + 1, seq + [j])
        rec(0, [])
    return sorted(set(found)), nodes[0]


def vertex_count(P, arcs, fan_vertex, flip_times):
    m = len(arcs)
    cs, lin, lout = [], [], []
    for i in range(m):
        ba, sa, la, na = bpt(arcs[i][0], P)
        bp, sp_, lp, np_ = bpt(arcs[i - 1][1], P)
        cs.append(sa)
        lout.append(la)
        lin.append(lp)
    flips = fan_flip_sequence(fan_vertex, P) if P > 3 else []
    T = set(fan(fan_vertex, P)) if P > 3 else {frozenset((0, 1, 2))}
    ev = sorted([(c, 'x', i) for i, c in enumerate(cs)] + [(f, 'f', k) for k, f in enumerate(flip_times)])
    V = len(flips)
    for t, kind, idx in ev:
        if kind == 'f':
            T = flip(T, flips[idx])[0]
        else:
            if lin[idx] == lout[idx]:
                return None
            V += len(dual_path(T, lin[idx], lout[idx], P)[0])
    return V


def best_resolution(P, arcs):
    """minimise the vertex count over fan vertices and flip placements (flips between vertex times)."""
    m = len(arcs)
    cs = sorted(bpt(arcs[i][0], P)[1] for i in range(m))
    nfl = P - 3
    slots = [cs[0] / 2] + [(cs[q] + cs[q + 1]) / 2 for q in range(m - 1)] + [(cs[-1] + 2) / 2]
    best = None
    for a in range(P):
        for comb in itertools.combinations_with_replacement(range(len(slots)), nfl):
            times = []
            cnt = defaultdict(int)
            for sl in comb:
                cnt[sl] += 1
            for sl in sorted(cnt):
                lo = cs[sl - 1] if sl > 0 else Fr(0)
                hi = cs[sl] if sl < m else Fr(2)
                for r in range(cnt[sl]):
                    times.append(lo + (hi - lo) * Fr(r + 1, cnt[sl] + 1))
            V = vertex_count(P, arcs, a, times)
            if V is not None and (best is None or V < best[0]):
                best = (V, a, times)
    return best
