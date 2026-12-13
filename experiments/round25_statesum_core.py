#!/usr/bin/env python3
"""Round 25, track `statesum`: core library (implementation A).

Special polyhedra are stored in the Matveev / Fagan-Qiu-Wang encoding: a list
of disks, each a cyclic word of signed edge labels.  Every edge occurs three
times.  End (e,0) = tail, (e,1) = head; +e runs tail -> head.  A corner of a
disk (cyclically consecutive entries x, y) joins the arrival end of x to the
departure end of y at a vertex.  The polyhedron is special iff every vertex
has four ends whose six corners form K4.

State sums (trivial involution on the label set L = {0..m-1}):

  Z(P) = sum_{c: disks -> L} prod_disks w[c] * t[c]^{tw(disk)}
                           * prod_vertices V[orbit of the K4-colouring]
                           * prod_edges E[sorted colours of the 3 wings]

where the K4-colouring of a vertex assigns to each pair of its four ends the
colour of the disk whose corner joins them, and V is a function on S4-orbits
of colourings of the edges of K4 (tetrahedral symmetry, forced because a
vertex of a special polyhedron carries no further structure).

Everything here is written from scratch for this round; nothing is imported
from the Fake-Surfaces repository.
"""
from __future__ import annotations

import itertools
from collections import defaultdict

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
PAIR_INDEX = {p: i for i, p in enumerate(PAIRS)}
PAIR_INDEX.update({(b, a): i for (a, b), i in list(PAIR_INDEX.items())})
PERMS4 = list(itertools.permutations(range(4)))


def arrival(x):
    return (x, 1) if x > 0 else (-x, 0)


def departure(x):
    return (x, 0) if x > 0 else (-x, 1)


class InvalidPolyhedron(ValueError):
    pass


class Poly:
    """A special polyhedron given by disk words."""

    def __init__(self, disks):
        self.disks = [tuple(int(x) for x in d) for d in disks]
        if any(len(d) == 0 for d in self.disks):
            raise InvalidPolyhedron("empty disk")
        self._build()

    # ------------------------------------------------------------------
    def _build(self):
        occ = defaultdict(list)
        for i, d in enumerate(self.disks):
            for p, x in enumerate(d):
                if x == 0:
                    raise InvalidPolyhedron("edge label 0")
                occ[abs(x)].append((i, p))
        self.occ = dict(occ)
        for e, lst in self.occ.items():
            if len(lst) != 3:
                raise InvalidPolyhedron(f"edge {e} occurs {len(lst)} times")
        self.edges = sorted(self.occ)
        # corners: (disk, p) is the corner after entry p
        parent = {}

        def find(a):
            while parent.setdefault(a, a) != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        self.corners = []  # (arr_end, occ_in, dep_end, occ_out, disk)
        for i, d in enumerate(self.disks):
            L = len(d)
            for p in range(L):
                x, y = d[p], d[(p + 1) % L]
                a, b = arrival(x), departure(y)
                self.corners.append((a, (i, p), b, (i, (p + 1) % L), i))
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
        ends = [(e, s) for e in self.edges for s in (0, 1)]
        classes = defaultdict(list)
        for en in ends:
            classes[find(en)].append(en)
        self.vertices = [sorted(v) for v in classes.values()]
        self.vertices.sort()
        self.vertex_of_end = {}
        for vi, v in enumerate(self.vertices):
            for en in v:
                self.vertex_of_end[en] = vi
        # per end: occurrence -> (corner index, far end, far occurrence)
        self.at_end = defaultdict(dict)
        for ci, (a, oi, b, oo, disk) in enumerate(self.corners):
            if oi in self.at_end[a]:
                raise InvalidPolyhedron("occurrence with two corners at an end")
            self.at_end[a][oi] = (ci, b, oo)
            if oo in self.at_end[b]:
                raise InvalidPolyhedron("occurrence with two corners at an end")
            self.at_end[b][oo] = (ci, a, oi)
        self._check_special()

    def _check_special(self):
        self.vertex_arcs = []  # per vertex: list of 6 disk indices in PAIRS order
        for vi, v in enumerate(self.vertices):
            if len(v) != 4:
                raise InvalidPolyhedron(f"vertex {vi} has {len(v)} ends")
            idx = {en: k for k, en in enumerate(v)}
            arcs = [None] * 6
            for (a, oi, b, oo, disk) in self.corners:
                if self.vertex_of_end[a] != vi:
                    continue
                if a == b:
                    raise InvalidPolyhedron("corner joining an end to itself")
                k = PAIR_INDEX[(idx[a], idx[b])]
                if arcs[k] is not None:
                    raise InvalidPolyhedron(f"vertex {vi}: link is not K4")
                arcs[k] = disk
            if any(a is None for a in arcs):
                raise InvalidPolyhedron(f"vertex {vi}: link is not K4")
            self.vertex_arcs.append(arcs)
        # connectivity of the singular graph
        adj = defaultdict(set)
        for e in self.edges:
            u, w = self.vertex_of_end[(e, 0)], self.vertex_of_end[(e, 1)]
            adj[u].add(w)
            adj[w].add(u)
        seen = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        self.connected = len(seen) == len(self.vertices)

    # ------------------------------------------------------------------
    @property
    def nv(self):
        return len(self.vertices)

    @property
    def euler(self):
        return len(self.vertices) - len(self.edges) + len(self.disks)

    def twisted(self):
        """Per disk: True iff the stripe bundle along its boundary is a
        Moebius band (King's 'twisted 2-stratum', FQW's nontrivial T-bundle)."""
        out = []
        for i, d in enumerate(self.disks):
            L = len(d)

            def others(p):
                o = (i, p)
                return [q for q in self.occ[abs(d[p])] if q != o]

            q1, q2 = others(0)
            start = (q1, q2)
            cur = (q1, q2)
            for p in range(L):
                pn = (p + 1) % L
                a = arrival(d[p])
                b = departure(d[pn])
                g1 = self.at_end[a][cur[0]][1]
                g2 = self.at_end[a][cur[1]][1]
                r, s = others(pn)
                fr = self.at_end[b][r][1]
                fs = self.at_end[b][s][1]
                if fr == g1 and fs == g2:
                    cur = (r, s)
                elif fr == g2 and fs == g1:
                    cur = (s, r)
                else:
                    raise RuntimeError("stripe transport failed")
            if cur == start:
                out.append(False)
            elif cur == (start[1], start[0]):
                out.append(True)
            else:
                raise RuntimeError("stripe holonomy is not a permutation of the start")
        return out

    def edge_wings(self):
        """edge -> list of the three disks of its occurrences."""
        return {e: [o[0] for o in self.occ[e]] for e in self.edges}

    def homology_Z(self):
        """Integral homology of the cellular chain complex: b1, torsion of
        H1, b2 (computed with an exact Smith normal form)."""
        V = self.nv
        E = len(self.edges)
        F = len(self.disks)
        eidx = {e: k for k, e in enumerate(self.edges)}
        d1 = [[0] * E for _ in range(V)]
        for e in self.edges:
            u = self.vertex_of_end[(e, 0)]
            w = self.vertex_of_end[(e, 1)]
            d1[w][eidx[e]] += 1
            d1[u][eidx[e]] -= 1
        d2 = [[0] * F for _ in range(E)]
        for i, d in enumerate(self.disks):
            for x in d:
                d2[eidx[abs(x)]][i] += 1 if x > 0 else -1
        s2 = smith_diagonal(d2)
        s1 = smith_diagonal(d1)
        r2 = len(s2)
        r1 = len(s1)
        tors = [x for x in s2 if x != 1]
        return {"b1": E - r1 - r2, "torsion_H1": tors, "b2": F - r2}

    def word_str(self):
        return "; ".join(" ".join(str(x) for x in d) for d in self.disks)



def smith_diagonal(M):
    """Nonzero invariant factors of an integer matrix (list of lists)."""
    A = [row[:] for row in M]
    rows = len(A)
    cols = len(A[0]) if rows else 0
    diag = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        # bring a nonzero pivot to (r, c) in the remaining submatrix
        while True:
            piv = None
            for i in range(r, rows):
                for j in range(c, cols):
                    if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                        piv = (i, j)
            if piv is None:
                return sorted(diag)
            i, j = piv
            A[r], A[i] = A[i], A[r]
            for row in A:
                row[c], row[j] = row[j], row[c]
            p = A[r][c]
            done = True
            for i in range(r + 1, rows):
                q = A[i][c] // p
                if q:
                    A[i] = [x - q * y for x, y in zip(A[i], A[r])]
                if A[i][c] != 0:
                    done = False
            for j in range(c + 1, cols):
                q = A[r][j] // p
                if q:
                    for row in A:
                        row[j] -= q * row[c]
                if A[r][j] != 0:
                    done = False
            if done:
                # divisibility fix: ensure p divides the rest
                bad = None
                for i in range(r + 1, rows):
                    for j in range(c + 1, cols):
                        if A[i][j] % p != 0:
                            bad = (i, j)
                            break
                    if bad:
                        break
                if bad:
                    i, j = bad
                    A[r] = [x + y for x, y in zip(A[r], A[i])]
                    continue
                diag.append(abs(p))
                r += 1
                break
    return sorted(diag)

# ----------------------------------------------------------------------
# orbit tables for S4 acting on colourings of the six edges of K4
def perm_on_pairs(pi):
    return [PAIR_INDEX[(pi[a], pi[b])] for (a, b) in PAIRS]


PERM_PAIR_ACTIONS = [perm_on_pairs(pi) for pi in PERMS4]


def canon6(col):
    """Canonical representative of a K4 edge colouring (tuple of 6) under S4.
    The colouring maps pair k -> col[k]; relabelling vertices by pi sends the
    colour of pair k to pair pi(k)."""
    best = None
    for act in PERM_PAIR_ACTIONS:
        new = [None] * 6
        for k in range(6):
            new[act[k]] = col[k]
        t = tuple(new)
        if best is None or t < best:
            best = t
    return best


class Labels:
    """Variable bookkeeping for a label set of size m (trivial involution)."""

    def __init__(self, m, with_E=False, with_t=True):
        self.m = m
        self.with_E = with_E
        self.with_t = with_t
        orbits = {}
        self.orbit_of = {}
        for col in itertools.product(range(m), repeat=6):
            c = canon6(col)
            if c not in orbits:
                orbits[c] = len(orbits)
            self.orbit_of[col] = orbits[c]
        self.orbits = sorted(orbits, key=lambda c: orbits[c])
        self.nV = len(self.orbits)
        self.triples = sorted({tuple(sorted(t)) for t in itertools.product(range(m), repeat=3)})
        self.triple_index = {t: k for k, t in enumerate(self.triples)}
        names = [f"V{''.join(map(str, c))}" for c in self.orbits]
        names += [f"w{i}" for i in range(m)]
        if with_t:
            names += [f"t{i}" for i in range(m)]
        if with_E:
            names += [f"E{''.join(map(str, t))}" for t in self.triples]
        self.names = names
        self.offW = self.nV
        self.offT = self.nV + m
        self.offE = self.nV + m + (m if with_t else 0)
        self.nvars = len(names)

    def V(self, col):
        return self.orbit_of[tuple(col)]

    def W(self, i):
        return self.offW + i

    def T(self, i):
        return self.offT + i

    def E(self, a, b, c):
        return self.offE + self.triple_index[tuple(sorted((a, b, c)))]


def statesum_poly(P: Poly, lab: Labels):
    """The state sum of P as a polynomial: dict exponent-tuple -> integer
    coefficient, in the variables lab.names.  With t present we keep t
    exponents mod 2 (t^2 = 1 is imposed in every ring we use)."""
    tw = P.twisted()
    m = lab.m
    nd = len(P.disks)
    wings = P.edge_wings()
    poly = defaultdict(int)
    for col in itertools.product(range(m), repeat=nd):
        ex = [0] * lab.nvars
        for i in range(nd):
            ex[lab.W(col[i])] += 1
            if tw[i]:
                if not lab.with_t:
                    raise ValueError("twisted disk but no t variables")
                ex[lab.T(col[i])] ^= 1
        for arcs in P.vertex_arcs:
            ex[lab.V([col[a] for a in arcs])] += 1
        if lab.with_E:
            for e in P.edges:
                a, b, c = wings[e]
                ex[lab.E(col[a], col[b], col[c])] += 1
        poly[tuple(ex)] += 1
    return dict(poly)


# ----------------------------------------------------------------------
# generic evaluation of a polynomial in a commutative ring
class ZMod:
    def __init__(self, n):
        self.n = n

    def one(self):
        return 1 % self.n

    def zero(self):
        return 0

    def mul(self, a, b):
        return (a * b) % self.n

    def add(self, a, b):
        return (a + b) % self.n

    def from_int(self, k):
        return k % self.n

    def pow(self, a, k):
        return pow(a, k, self.n)

    def eq(self, a, b):
        return (a - b) % self.n == 0


class Trunc:
    """(Z/n)[eps]/(eps^k): elements are tuples of length k."""

    def __init__(self, n, k):
        self.n, self.k = n, k

    def one(self):
        return tuple([1 % self.n] + [0] * (self.k - 1))

    def zero(self):
        return tuple([0] * self.k)

    def from_int(self, c):
        return tuple([c % self.n] + [0] * (self.k - 1))

    def add(self, a, b):
        return tuple((x + y) % self.n for x, y in zip(a, b))

    def mul(self, a, b):
        out = [0] * self.k
        for i, x in enumerate(a):
            if x == 0:
                continue
            for j in range(self.k - i):
                out[i + j] += x * b[j]
        return tuple(v % self.n for v in out)

    def pow(self, a, e):
        r = self.one()
        for _ in range(e):
            r = self.mul(r, a)
        return r

    def eq(self, a, b):
        return all((x - y) % self.n == 0 for x, y in zip(a, b))


def evaluate(poly, values, R):
    tot = R.zero()
    for ex, c in poly.items():
        term = R.from_int(c)
        for k, e in enumerate(ex):
            if e:
                term = R.mul(term, R.pow(values[k], e))
        tot = R.add(tot, term)
    return tot


# ----------------------------------------------------------------------
# moves, implemented on disk words
def _fresh(P, n):
    m = max(P.edges)
    return list(range(m + 1, m + 1 + n))


def _rewrite(P, inserts, new_disks, delete_occ=()):
    """inserts: dict corner (disk, p) -> list of signed symbols inserted after
    entry p.  delete_occ: occurrences removed."""
    out = []
    dele = set(delete_occ)
    for i, d in enumerate(P.disks):
        w = []
        for p, x in enumerate(d):
            if (i, p) not in dele:
                w.append(x)
            w.extend(inserts.get((i, p), []))
        out.append(tuple(w))
    out.extend(tuple(d) for d in new_disks)
    return Poly(out)


def corner_between(P, x, y):
    """index of the corner joining ends x, y; returns (corner, orientation)
    with orientation +1 if the corner runs x -> y (arrival end x)."""
    for ci, (a, oi, b, oo, disk) in enumerate(P.corners):
        if (a, b) == (x, y):
            return ci, +1
        if (a, b) == (y, x):
            return ci, -1
    raise ValueError("no corner between the given ends")


def move_U(P, a, b):
    """Matveev U (= King N = Matveev T3): split the vertex holding ends a, b
    into v' (ends a, b) and v'' (other two ends c, d), joined by new edges
    h1, h2 (both v' -> v''); new bigon (h1, -h2).  Crossing corners
    (a,c),(b,d) run along h1, (a,d),(b,c) along h2."""
    v = P.vertex_of_end[a]
    assert P.vertex_of_end[b] == v and a != b
    c, d = [x for x in P.vertices[v] if x not in (a, b)]
    h1, h2 = _fresh(P, 2)
    inserts = defaultdict(list)
    for (x, y), h in (((a, c), h1), ((b, d), h1), ((a, d), h2), ((b, c), h2)):
        ci, ori = corner_between(P, x, y)
        corner = P.corners[ci][1]  # occurrence (disk,p) of incoming entry
        inserts[corner].append(h if ori == +1 else -h)
    return _rewrite(P, inserts, [(h1, -h2)])


def move_T(P, e):
    """Matveev T (2-3) on the non-loop edge e.  The three wings of e become
    the three new vertices; new triangle (g1, g2, g3)."""
    u, w = P.vertex_of_end[(e, 0)], P.vertex_of_end[(e, 1)]
    if u == w:
        raise ValueError("loop edge")
    occs = P.occ[e]
    tail = [P.at_end[(e, 0)][o][1] for o in occs]   # far end of each wing at the tail vertex
    head = [P.at_end[(e, 1)][o][1] for o in occs]
    g = _fresh(P, 3)
    inserts = defaultdict(list)
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        for slots in (tail, head):
            ci, ori = corner_between(P, slots[j], slots[k])
            inserts[P.corners[ci][1]].append(g[i] if ori == +1 else -g[i])
    return _rewrite(P, inserts, [tuple(g)], delete_occ=occs)


def _template_move(P, v_ends, paths, new_disks_fn, n_new):
    """Generic vertex replacement.  v_ends: the 4 ends of the vertex, named
    A,B,C,D (dict name->end).  paths: dict frozenset({X,Y}) -> list of
    (edge-index, sign) to insert when travelling from X to Y (X<Y in the
    name order 'ABCD'); reversed when travelling Y -> X."""
    names = "ABCD"
    end_name = {v_ends[n]: n for n in names}
    newe = _fresh(P, n_new)
    inserts = defaultdict(list)
    for X, Y in itertools.combinations(names, 2):
        path = paths[X + Y]
        ci, ori = corner_between(P, v_ends[X], v_ends[Y])
        seq = [s * newe[k] for (k, s) in path]
        if ori == -1:
            seq = [-x for x in reversed(seq)]
        inserts[P.corners[ci][1]].extend(seq)
    nd = [tuple(s * newe[k] for (k, s) in d) for d in new_disks_fn]
    return _rewrite(P, inserts, nd)


def move_T1(P, v, labels):
    """Matveev T1 (V-move): extraction at a vertex along the opposite pair
    (B,D) [wing d] and (A,C) [wing c].  labels: tuple of the 4 ends in the
    order A,B,C,D.  New edges: 0=pA, 1=pC (p1->p2), 2=qB, 3=qD (p2->p3).
    p1 keeps B, D; p3 keeps A, C."""
    A, B, C, D = labels
    ends = {"A": A, "B": B, "C": C, "D": D}
    pA, pC, qB, qD = 0, 1, 2, 3
    # paths written from the first-named end to the second
    paths = {
        "BD": [],                                  # d at p1
        "AC": [],                                  # c at p3
        "AB": [(qB, -1), (pA, -1)],                # A -p3- qB -p2- pA -p1- B
        "BC": [(pC, +1), (qB, +1)],                # B -p1- pC -p2- qB -p3- C
        "AD": [(qD, -1), (pA, -1)],                # A - qD - pA - D
        "CD": [(qD, -1), (pC, -1)],                # C - qD - pC - D
    }
    newd = [((pA, +1), (pC, -1)), ((qB, +1), (qD, -1))]
    return _template_move(P, ends, paths, newd, 4)


def move_Lt(P, v, labels):
    """King's L-tilde: same vertex/edge pattern at p1 as T1 but the second
    stage regrouped: a: e1,e4; b: e2,e3; e: e1,e3; f: e2,e4.
    New edges 0=e1, 1=e2 (v1->v2), 2=e3, 3=e4 (v2->v3)."""
    A, B, C, D = labels
    ends = {"A": A, "B": B, "C": C, "D": D}
    e1, e2, e3, e4 = 0, 1, 2, 3
    paths = {
        "BD": [],
        "AC": [],
        "AB": [(e4, -1), (e1, -1)],   # A -v3- e4 -v2- e1 -v1- B
        "BC": [(e2, +1), (e3, +1)],   # B -v1- e2 -v2- e3 -v3- C
        "AD": [(e3, -1), (e1, -1)],   # A - e3 - e1 - D
        "CD": [(e4, -1), (e2, -1)],   # C - e4 - e2 - D
    }
    newd = [((e1, +1), (e2, -1)), ((e3, +1), (e4, -1))]
    return _template_move(P, ends, paths, newd, 4)


def all_moves(P, kinds=("T", "U", "T1", "Lt")):
    """Enumerate (name, result) for all applicable forward moves."""
    out = []
    if "T" in kinds:
        for e in P.edges:
            if P.vertex_of_end[(e, 0)] != P.vertex_of_end[(e, 1)]:
                out.append((("T", e), lambda e=e: move_T(P, e)))
    for vi, v in enumerate(P.vertices):
        if "U" in kinds:
            for k in (1, 2, 3):
                a, b = v[0], v[k]
                out.append((("U", a, b), lambda a=a, b=b: move_U(P, a, b)))
        for kind, fn in (("T1", move_T1), ("Lt", move_Lt)):
            if kind in kinds:
                for perm in itertools.permutations(v):
                    out.append(((kind, vi, perm), lambda perm=perm, fn=fn, vi=vi: fn(P, vi, perm)))
    return out


# ----------------------------------------------------------------------
# standard examples
ABALONE = [[1, 1, 2, -1, 2], [2]]          # FQW 1.1.1 (special spine of B^3)
BING = [[1, 2, -3, 1, 3, 4, -3, 2, 4, -2], [1], [4]]   # FQW 2.1.9


def Y7():
    """Fagan-McCammond 7-vertex fake surface for AK(3) (arXiv 2611.31420,
    Table 1).  1-skeleton: Cayley graph of Z/7 with generators 1, 2;
    e_i: v_i -> v_{i+1} (labels 1..7 for i=0..6), s_i: v_i -> v_{i+2}
    (labels 8..14)."""
    def e(i):
        return (i % 7) + 1

    def s(i):
        return (i % 7) + 8

    def path_edges(seq):
        out = []
        for a, b in zip(seq, seq[1:]):
            diff = (b - a) % 7
            if diff == 1:
                out.append(e(a))
            elif diff == 2:
                out.append(s(a))
            else:
                raise ValueError
        return out

    faces = [([4, 5, 0, 1], [4, 6, 1]), ([2, 3, 5], [2, 4, 5]), ([5, 6, 1, 3], [5, 0, 2, 3]),
             ([1, 2, 4, 6], [1, 3, 5, 6]), ([6, 0, 2], [6, 1, 2]), ([3, 4, 6, 0], [3, 5, 0]),
             ([0, 1, 3, 4], [0, 2, 4])]
    disks = []
    for up, down in faces:
        w = path_edges(up) + [-x for x in reversed(path_edges(down))]
        disks.append(w)
    disks.append([e(i) for i in range(7)])
    return disks


if __name__ == "__main__":
    for name, d in (("abalone", ABALONE), ("bing", BING), ("Y7", Y7())):
        P = Poly(d)
        print(name, "V", P.nv, "E", len(P.edges), "F", len(P.disks), "chi", P.euler,
              "twisted", P.twisted(), "connected", P.connected, P.homology_Z())
