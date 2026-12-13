#!/usr/bin/env python3
"""Round 27 `nullsector`: core library.

Contents
  * GF(q), q = p or p^2, exact arithmetic with lookup tables (elements are ints 0..q-1;
    for q = p^2 the element a + b*s, s^2 = NR (a fixed non-residue), is encoded as a + p*b).
  * an INDEPENDENT state-sum evaluator for special polyhedra given by disk words
    (Matveev / FQW encoding).  Vertex K4-colourings and twistedness are recomputed here from
    scratch (corner tracing; twistedness via the parity union-find on the dual face pairing),
    canonical S4-orbit representatives are recomputed here, and the sum is evaluated by
    backtracking over the 2-cells with pruning at completed edges and vertices.  Nothing is
    imported from round25_statesum_core for the evaluation itself; that module (and
    round26_nogo_oriented) serve as the *first* implementation for the cross-check.
  * the test set: 306 enumerated polyhedra (round-25 statesum), abalone, Bing's house, the
    Fagan-McCammond surfaces Y3, Y5, Y7, Y9, the 19 acyclic <=2-vertex polyhedra and the 16 torsion
    controls of round-25 kingtv, King's lens-space spines and their connected sums, the FQW test
    surfaces (incl. the Poincare-sphere spine 5.28.136) and all FQW surfaces of complexity <= 4.
  * the null-sector points: Fibonacci mod 5 (round-26 nogo prime 30) and Ver_7^+ (round-26 nogo
    SO(3)_5-ansatz prime 29 over F_7), in the variable names of round25_statesum_core.Labels:
    V + canonical colouring (arc order 01,02,03,12,13,23, lexicographically minimal under S4),
    w<i>, t<i>.

Labels: trivial involution, L = {0..m-1}.  State sum
    Z(P) = sum_c prod_f w(c_f) t(c_f)^[f twisted] prod_v V(colouring at v).
"""
from __future__ import annotations

import itertools
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
FQW_DATA = os.environ.get(
    "FQW_DATA", "/tmp/claude-0/s/481689775154/scratchpad/statesum/ext/fake-surfaces/data")


# ----------------------------------------------------------------------------------------------
# finite fields
def _is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


class GF:
    """GF(p) (deg 1) or GF(p^2) (deg 2) with add/mul/inv tables.  Elements: ints 0..q-1."""

    def __init__(self, p, deg=1, nr=None):
        assert _is_prime(p) and deg in (1, 2)
        self.p, self.deg = p, deg
        self.q = p ** deg
        if deg == 2:
            if nr is None:
                nr = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1) if p > 2 else None
            assert p > 2, "GF(4) not needed here"
            self.nr = nr
        q = self.q
        self.add_t = [[self._add(a, b) for b in range(q)] for a in range(q)]
        self.mul_t = [[self._mul(a, b) for b in range(q)] for a in range(q)]
        self.neg_t = [self._neg(a) for a in range(q)]
        self.inv_t = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul_t[a][b] == 1:
                    self.inv_t[a] = b
                    break

    # raw arithmetic on (a, b) pairs
    def split(self, x):
        return (x % self.p, x // self.p) if self.deg == 2 else (x, 0)

    def join(self, a, b=0):
        a %= self.p
        b %= self.p
        return a + self.p * b if self.deg == 2 else a

    def _add(self, x, y):
        a, b = self.split(x)
        c, d = self.split(y)
        return self.join(a + c, b + d)

    def _neg(self, x):
        a, b = self.split(x)
        return self.join(-a, -b)

    def _mul(self, x, y):
        a, b = self.split(x)
        c, d = self.split(y)
        if self.deg == 1:
            return (a * c) % self.p
        return self.join(a * c + self.nr * b * d, a * d + b * c)

    # public helpers
    def __call__(self, n):
        return n % self.p if self.deg == 1 else self.join(n, 0)

    def s(self):
        """the square root of the fixed non-residue (deg 2 only)"""
        assert self.deg == 2
        return self.join(0, 1)

    def add(self, x, y):
        return self.add_t[x][y]

    def sub(self, x, y):
        return self.add_t[x][self.neg_t[y]]

    def mul(self, x, y):
        return self.mul_t[x][y]

    def inv(self, x):
        assert x != 0
        return self.inv_t[x]

    def pow(self, x, e):
        r = 1
        if e < 0:
            x, e = self.inv(x), -e
        while e:
            if e & 1:
                r = self.mul_t[r][x]
            x = self.mul_t[x][x]
            e >>= 1
        return r

    def sqrt(self, x):
        for y in range(self.q):
            if self.mul_t[y][y] == x:
                return y
        return None

    def frob(self, x):
        return self.pow(x, self.p)

    def fmt(self, x):
        if self.deg == 1:
            v = x if x <= self.p // 2 else x - self.p
            return str(v)
        a, b = self.split(x)
        if b == 0:
            return self.fmt_base(a)
        return f"{self.fmt_base(a)}{'+' if True else ''}{self.fmt_base(b)}*s"

    def fmt_base(self, a):
        return str(a if a <= self.p // 2 else a - self.p)


# ----------------------------------------------------------------------------------------------
# S4-orbits of K4 colourings (independent re-implementation)
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
_PIDX = {}
for _k, (_a, _b) in enumerate(PAIRS):
    _PIDX[(_a, _b)] = _k
    _PIDX[(_b, _a)] = _k
_ACTIONS = []
for _pi in itertools.permutations(range(4)):
    # relabel node x -> pi[x]: colour of pair k moves to pair (pi[a], pi[b])
    _ACTIONS.append([_PIDX[(_pi[a], _pi[b])] for (a, b) in PAIRS])


def canon(col):
    best = None
    for act in _ACTIONS:
        new = [0] * 6
        for k in range(6):
            new[act[k]] = col[k]
        t = tuple(new)
        if best is None or t < best:
            best = t
    return best


def node_triads(col):
    """sorted triads at the four nodes 0..3 of a K4 colouring (arc order PAIRS)."""
    out = []
    for x in range(4):
        out.append(tuple(sorted(col[_PIDX[(x, y)]] for y in range(4) if y != x)))
    return out


class Point:
    """A numerical datum (V, w, t) over a GF, with V given on canonical colourings."""

    def __init__(self, F, m, Vvals, w, t, name=""):
        self.F, self.m, self.name = F, m, name
        self.Vc = {}
        for col in itertools.product(range(m), repeat=6):
            self.Vc[col] = Vvals.get(canon(col), 0)
        self.w = list(w)
        self.t = list(t)

    def V(self, col):
        return self.Vc[tuple(col)]

    def supported_triads(self):
        sup = set()
        for col, v in self.Vc.items():
            if v:
                sup |= set(node_triads(col))
        return sorted(sup)

    def bubble(self, tau):
        """B(tau) = sum_{x,y,z} w(x)w(y)w(z) V(a,b,c,x,y,z)^2 (round-26 nogo Lemma 1.2)."""
        F = self.F
        a, b, c = tau
        tot = 0
        for x, y, z in itertools.product(range(self.m), repeat=3):
            v = self.V((a, b, c, x, y, z))
            if v:
                tot = F.add(tot, F.mul(F.mul(F.mul(self.w[x], self.w[y]), self.w[z]), F.mul(v, v)))
        return tot


# ----------------------------------------------------------------------------------------------
# special polyhedra from disk words (independent re-implementation)
class SP:
    """Special polyhedron from disk words.  Ends: (e, 0) tail, (e, 1) head; +e runs tail->head.
    A corner joins the arrival end of letter x to the departure end of the following letter y."""

    def __init__(self, disks, name=""):
        self.name = name
        self.disks = [tuple(int(x) for x in d) for d in disks]
        occ = defaultdict(list)
        for i, d in enumerate(self.disks):
            for p, x in enumerate(d):
                assert x != 0
                occ[abs(x)].append((i, p))
        for e, l in occ.items():
            if len(l) != 3:
                raise ValueError(f"edge {e} occurs {len(l)} times")
        self.occ = dict(occ)
        self.edges = sorted(occ)
        arr = lambda x: (x, 1) if x > 0 else (-x, 0)   # noqa: E731
        dep = lambda x: (x, 0) if x > 0 else (-x, 1)   # noqa: E731
        # union-find on ends via corners
        par = {}

        def f(a):
            par.setdefault(a, a)
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            return a
        corners = []
        for i, d in enumerate(self.disks):
            L = len(d)
            for p in range(L):
                a, b = arr(d[p]), dep(d[(p + 1) % L])
                corners.append((a, b, i, p))
                ra, rb = f(a), f(b)
                if ra != rb:
                    par[ra] = rb
        cls = defaultdict(list)
        for e in self.edges:
            for s in (0, 1):
                cls[f((e, s))].append((e, s))
        self.verts = sorted(sorted(v) for v in cls.values())
        self.vof = {en: k for k, v in enumerate(self.verts) for en in v}
        # K4 colouring spec: per vertex, list of 6 disk indices in PAIRS order (ends sorted)
        self.arcs = []
        for k, v in enumerate(self.verts):
            if len(v) != 4:
                raise ValueError("vertex with %d ends" % len(v))
            idx = {en: j for j, en in enumerate(v)}
            arcs = [None] * 6
            for (a, b, i, p) in corners:
                if self.vof[a] != k:
                    continue
                kk = _PIDX[(idx[a], idx[b])]
                if arcs[kk] is not None:
                    raise ValueError("link not K4")
                arcs[kk] = i
            if None in arcs:
                raise ValueError("link not K4")
            self.arcs.append(arcs)
        self.corners = corners
        self.tw = self._twisted_dual()

    @property
    def nv(self):
        return len(self.verts)

    @property
    def chi(self):
        return len(self.verts) - len(self.edges) + len(self.disks)

    def _twisted_dual(self):
        """Twistedness by the stripe transport, computed through the corners at each end:
        at end n with the three occurrences o1,o2,o3 of its edge, the corner structure at the
        vertex pairs each occurrence o of the edge with a far end per disk; we transport the
        two 'other' occurrences along the boundary of each disk and record the parity."""
        # at each end, map occurrence -> (far end, far occurrence) through its corner
        at = defaultdict(dict)
        for (a, b, i, p) in self.corners:
            L = len(self.disks[i])
            at[a][(i, p)] = (b, (i, (p + 1) % L))
            at[b][(i, (p + 1) % L)] = (a, (i, p))
        arr = lambda x: (x, 1) if x > 0 else (-x, 0)   # noqa: E731
        dep = lambda x: (x, 0) if x > 0 else (-x, 1)   # noqa: E731
        out = []
        for i, d in enumerate(self.disks):
            L = len(d)

            def others(p):
                return [o for o in self.occ[abs(d[p])] if o != (i, p)]
            cur = tuple(others(0))
            start = cur
            for p in range(L):
                pn = (p + 1) % L
                a, b = arr(d[p]), dep(d[pn])
                # far ends (at the vertex) of the corners of the two 'other' sheets at end a
                g = [at[a][o][0] for o in cur]
                r, s = others(pn)
                fr, fs = at[b][r][0], at[b][s][0]
                if (fr, fs) == (g[0], g[1]):
                    cur = (r, s)
                elif (fr, fs) == (g[1], g[0]):
                    cur = (s, r)
                else:
                    raise RuntimeError("transport failed")
            out.append(cur != start)
        return out

    def homology(self):
        """(b1, torsion of H1, b2) over Z (Smith normal form)."""
        V, E, F = len(self.verts), len(self.edges), len(self.disks)
        eidx = {e: k for k, e in enumerate(self.edges)}
        d1 = [[0] * E for _ in range(V)]
        for e in self.edges:
            d1[self.vof[(e, 1)]][eidx[e]] += 1
            d1[self.vof[(e, 0)]][eidx[e]] -= 1
        d2 = [[0] * F for _ in range(E)]
        for i, d in enumerate(self.disks):
            for x in d:
                d2[eidx[abs(x)]][i] += 1 if x > 0 else -1
        s2 = snf_diag(d2)
        s1 = snf_diag(d1)
        return E - len(s1) - len(s2), sorted(x for x in s2 if x != 1), F - len(s2)

    def hdim(self, q):
        """(dim H1(P;F_q), dim H2(P;F_q)), q prime."""
        V, E, F = len(self.verts), len(self.edges), len(self.disks)
        eidx = {e: k for k, e in enumerate(self.edges)}
        d2 = [[0] * F for _ in range(E)]
        for i, d in enumerate(self.disks):
            for x in d:
                d2[eidx[abs(x)]][i] = (d2[eidx[abs(x)]][i] + (1 if x > 0 else -1)) % q
        d1 = [[0] * E for _ in range(V)]
        for e in self.edges:
            d1[self.vof[(e, 1)]][eidx[e]] = (d1[self.vof[(e, 1)]][eidx[e]] + 1) % q
            d1[self.vof[(e, 0)]][eidx[e]] = (d1[self.vof[(e, 0)]][eidx[e]] - 1) % q
        r2 = rank_mod(d2, q)
        r1 = rank_mod(d1, q)
        return (E - r1 - r2, F - r2)

    def presentation(self):
        """pi_1 presentation (generators = edges not in a spanning tree of the 1-skeleton,
        relators = disks), for GAP."""
        V = len(self.verts)
        adj = defaultdict(list)
        for e in self.edges:
            u, w = self.vof[(e, 0)], self.vof[(e, 1)]
            adj[u].append((e, w))
            adj[w].append((e, u))
        tree = set()
        seen = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for e, w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    tree.add(e)
                    stack.append(w)
        gens = [e for e in self.edges if e not in tree]
        gi = {e: k + 1 for k, e in enumerate(gens)}
        rels = []
        for d in self.disks:
            rels.append([(gi[abs(x)] if x > 0 else -gi[abs(x)]) for x in d if abs(x) in gi])
        return len(gens), rels


def snf_diag(M):
    A = [row[:] for row in M]
    rows = len(A)
    cols = len(A[0]) if rows else 0
    diag = []
    r = 0
    c = 0
    while r < rows and c < cols:
        piv = None
        for i in range(r, rows):
            for j in range(c, cols):
                if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        i, j = piv
        A[r], A[i] = A[i], A[r]
        for row in A:
            row[c], row[j] = row[j], row[c]
        while True:
            p = A[r][c]
            clean = True
            for i in range(r + 1, rows):
                qq = A[i][c] // p
                if qq:
                    A[i] = [x - qq * y for x, y in zip(A[i], A[r])]
                if A[i][c]:
                    clean = False
            for j in range(c + 1, cols):
                qq = A[r][j] // p
                if qq:
                    for row in A:
                        row[j] -= qq * row[c]
                if A[r][j]:
                    clean = False
            if clean:
                bad = None
                for i in range(r + 1, rows):
                    for j in range(c + 1, cols):
                        if A[i][j] % p:
                            bad = i
                            break
                    if bad is not None:
                        break
                if bad is None:
                    break
                A[r] = [x + y for x, y in zip(A[r], A[bad])]
                continue
            # move a smaller entry to the pivot
            piv = None
            for i in range(r, rows):
                if A[i][c] and (piv is None or abs(A[i][c]) < abs(A[piv][c])):
                    piv = i
            A[r], A[piv] = A[piv], A[r]
            piv2 = None
            for j in range(c, cols):
                if A[r][j] and (piv2 is None or abs(A[r][j]) < abs(A[r][piv2])):
                    piv2 = j
            for row in A:
                row[c], row[piv2] = row[piv2], row[c]
        diag.append(abs(A[r][c]))
        r += 1
        c += 1
    return sorted(diag)


def rank_mod(A, q):
    A = [row[:] for row in A]
    r = 0
    ncol = len(A[0]) if A else 0
    for c in range(ncol):
        pr = next((i for i in range(r, len(A)) if A[i][c] % q), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], q - 2, q)
        A[r] = [x * iv % q for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % q:
                fct = A[i][c]
                A[i] = [(x - fct * y) % q for x, y in zip(A[i], A[r])]
        r += 1
    return r


# ----------------------------------------------------------------------------------------------
# state sum by backtracking (second implementation)
def statesum(P: SP, pt: Point):
    F = pt.F
    m = pt.m
    nd = len(P.disks)
    # admissible triads (supported): prune at edges
    sup = set(pt.supported_triads())
    # order disks greedily: maximise completed constraints early
    edge_wings = {e: [o[0] for o in P.occ[e]] for e in P.edges}
    cons = [("e", e, set(w)) for e, w in edge_wings.items()] + \
           [("v", k, set(a)) for k, a in enumerate(P.arcs)]
    order = []
    left = set(range(nd))
    while left:
        best = None
        for dd in left:
            done = set(order) | {dd}
            score = sum(1 for c in cons if c[2] <= done and not c[2] <= set(order))
            score2 = sum(len(c[2] & done) for c in cons if not c[2] <= set(order))
            key = (score, score2, -dd)
            if best is None or key > best[0]:
                best = (key, dd)
        order.append(best[1])
        left.remove(best[1])
    pos = {dd: k for k, dd in enumerate(order)}
    at_step = [[] for _ in range(nd)]
    for c in cons:
        at_step[max(pos[dd] for dd in c[2])].append(c)
    col = [0] * nd
    wt = [F.mul(pt.w[a], pt.t[a]) for a in range(m)]
    total = [0]

    def rec(k, acc):
        if k == nd:
            total[0] = F.add(total[0], acc)
            return
        dd = order[k]
        for a in range(m):
            col[dd] = a
            x = F.mul(acc, wt[a] if P.tw[dd] else pt.w[a])
            if x == 0:
                continue
            ok = True
            for c in at_step[k]:
                if c[0] == "e":
                    tri = tuple(sorted(col[o] for o in edge_wings[c[1]]))
                    if tri not in sup:
                        ok = False
                        break
                else:
                    v = pt.V([col[o] for o in P.arcs[c[1]]])
                    if v == 0:
                        ok = False
                        break
                    x = F.mul(x, v)
            if ok:
                rec(k + 1, x)
    rec(0, 1)
    return total[0]


# ----------------------------------------------------------------------------------------------
# the null-sector points
def fib5_point(w1=1, sgn=1):
    """Round-26 nogo prime 30 over F_5 (two labels): t = (1,-1), w = (2w1, w1),
    V111111 = V000000 = -2/w1, V011111 = V011110 = 2 V111111, V000111 = s V111111 with
    s^2 = 2 (F_25), all other V = 0."""
    F = GF(5, 2)                       # non-residue 2: s^2 = 2
    assert F.nr == 2
    v = F.mul(F(-2), F.inv(F(w1)))
    s = F.s() if sgn > 0 else F.neg_t[F.s()]
    Vv = {(1, 1, 1, 1, 1, 1): v, (0, 0, 0, 0, 0, 0): v,
          (0, 1, 1, 1, 1, 1): F.mul(F(2), v), (0, 1, 1, 1, 1, 0): F.mul(F(2), v),
          (0, 0, 0, 1, 1, 1): F.mul(s, v)}
    _check_canon(Vv)
    return Point(F, 2, Vv, [F(2 * w1), F(w1)], [F(1), F(-1)], name="Fib5")


# Round-26 nogo, SO(3)_5 ansatz over F_7, type (ii) primes 29-32 (generators of <= 3 terms, which
# determine all 17 vertex variables of the ansatz):  t = (1,-1,1), w0 = 3 w2, w1 = 2 w2,
# V122221 = 2/w2, V111222^2 = 3 V122221^2 and the linear relations below (prime 29; primes 30-32
# differ by the signs e2 of V000222, e3 of V000111, and e2*e3 of V011221, V011222: the edge gauge
# sigma(022) = e2, sigma(011) = e3, so all four primes give the same state sums).
VER7_LIN = {  # name -> (coefficient, base) with base 'A' = V122221, 'S' = V111222
    "V000000": (-1, "A"), "V111111": (1, "A"), "V011110": (2, "A"), "V011111": (2, "A"),
    "V011112": (2, "A"), "V011221": (1, "A"), "V011222": (1, "A"), "V022220": (-3, "A"),
    "V022221": (-3, "A"), "V111112": (-1, "A"), "V112211": (3, "A"), "V112212": (2, "A"),
    "V122221": (1, "A"), "V111222": (1, "S"), "V000111": (2, "S"), "V000222": (1, "S"),
    "V111122": (3, "S"),
}


def ver7_point(w2=5, sgn=1, e2=1, e3=1):
    F = GF(7, 2)                       # non-residue 3: s^2 = 3
    assert F.nr == 3
    A = F.mul(F(2), F.inv(F(w2)))
    S = F.mul(F.s() if sgn > 0 else F.neg_t[F.s()], A)      # S^2 = 3 A^2
    Vv = {}
    for nm, (c, base) in VER7_LIN.items():
        cc = c
        if nm in ("V011221", "V011222"):
            cc *= e2 * e3
        if nm == "V000222":
            cc *= e2
        if nm == "V000111":
            cc *= e3
        Vv[tuple(int(ch) for ch in nm[1:])] = F.mul(F(cc), A if base == "A" else S)
    _check_canon(Vv)
    return Point(F, 3, Vv, [F(3 * w2), F(2 * w2), F(w2)], [F(1), F(-1), F(1)], name="Ver7+")


def _check_canon(Vv):
    for k in Vv:
        assert canon(k) == k, ("not canonical", k)


# ----------------------------------------------------------------------------------------------
# test set
def _enum_records():
    out = []
    for fn in ("round25_statesum_enum1.json", "round25_statesum_enum2.json"):
        for k, rec in enumerate(json.load(open(os.path.join(ROOT, "results", fn)))):
            out.append((f"enum{fn[-6]}_{k}", rec["disks"], rec))
    return out


def test_set(fqw_max=4, with_enum=True):
    """list of (name, disks, meta) ; meta may contain 'homs' (hom counts) and 'contractible'."""
    sys.path.insert(0, HERE)
    from round25_statesum_core import ABALONE, BING, Y7
    from round25_kingtv_data import KING_L72, KING_L83, KING_L83_L72, KING_L83_L83
    out = []
    if with_enum:
        for nm, d, rec in _enum_records():
            out.append((nm, d, {"homs": rec.get("homs"), "src": "enum"}))
    out.append(("abalone", ABALONE, {"contractible": True, "src": "named"}))
    out.append(("Bing", BING, {"contractible": True, "src": "named"}))
    out.append(("Y7_statesum", Y7(), {"contractible": True, "src": "named"}))
    ym = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_ym_surfaces.json")))
    for k in ("Y3", "Y5", "Y7", "Y9"):
        out.append((k + "_kingtv", ym[k]["matveev"], {"contractible": True, "src": "FM"}))
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    for i, d in enumerate(small):
        tag = "V%d_%d_%s" % (d["V"], i, "thick" if d["n_twisted"] == 0 else "tw%d" % d["n_twisted"])
        out.append((tag, d["matveev"], {"contractible": True, "src": "kingtv_small"}))
    tor = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_torsion_polyhedra.json")))
    for d in tor:
        tag = "C%d_H1_%s_tw%d" % (d["V"], "x".join(str(t) for t in d["H1_torsion"]), d["n_twisted"])
        out.append((tag, d["matveev"], {"src": "kingtv_torsion"}))
    out.append(("L72_King", KING_L72, {"src": "lens"}))
    out.append(("L83_King", KING_L83, {"src": "lens"}))
    out.append(("L83#L72_King", KING_L83_L72, {"src": "lens"}))
    out.append(("L83#L83_King", KING_L83_L83, {"src": "lens"}))
    try:
        from round25_statesum_fqwdata import rows, disks_of
        for n in range(1, fqw_max + 1):
            for r in rows(n):
                out.append(("FQW_" + r["surface"], disks_of(r),
                            {"contractible": r["contractible"] == "Y", "src": "FQW"}))
        want = {"5.28.136", "5.1.1"}
        for r in rows(5):
            if r["surface"] in want:
                out.append(("FQW_" + r["surface"], disks_of(r),
                            {"contractible": r["contractible"] == "Y", "src": "FQW"}))
    except FileNotFoundError as exc:
        print("FQW data not found, skipped:", exc, file=sys.stderr)
    return out
