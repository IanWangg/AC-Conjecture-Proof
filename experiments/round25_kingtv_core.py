#!/usr/bin/env python3
"""Round 25, track kingtv: special 2-polyhedra and King's ideal Turaev-Viro state sums.

First implementation ("slot encoding").

A special polyhedron with V true vertices is stored as:
  * half-edges h = 4*v + s  (vertex v, slot s in 0..3); every vertex is the cone over K4 on its
    four slots, its six wings (corners) are the 2-subsets {s, s'} of slots;
  * partner[h]   : the half-edge at the other end of the true edge through h;
  * perm[h]      : dict  (other slot at h's vertex) -> (other slot at partner's vertex) giving the
                   identification of the three sheets of the edge at its two ends
                   (perm[partner[h]] is the inverse).
2-strata are the cycles of directed corners (v, s_in, s_out): leaving v through slot s_out along
half-edge h = 4v+s_out the stratum arrives at h' = partner[h] = 4v'+s' and continues with the
directed corner (v', s', perm[h][s_in]).  This encoding determines the polyhedron up to
homeomorphism (vertex neighbourhoods, edge neighbourhoods Y x I glued by the sheet bijections,
discs capping the boundary circles).

Twistedness (King, Habilitation p.51): the stripe along the boundary of a 2-stratum c consists of
the two other sheets; at a directed corner (v, i, j) the two sides are labelled by the remaining two
slots {k, l} (wing {i,k} continues to wing {j,k} through the cone over the 4-cycle i-k-j-l), and
along an edge the side label k is carried to perm[h][k].  c is twisted iff after one turn the side
labels are exchanged.

King's 6j-symbol convention (Habilitation Fig. 2, verified by reading the arrows):
   | a b c | with slots A,B,C,D = 0,1,2,3 and "enter X -> leave Y" orientations
   | f e d |   a: B->A, b: A->C, c: C->B, f: D->C, e: B->D, d: D->A.
The symbol is invariant under all of S4 acting on slots (King's two identities are the 3-cycle
(A B C) and the transposition (C D)).
"""
import itertools
from collections import defaultdict
from fractions import Fraction

SLOTS = (0, 1, 2, 3)
PERMS4 = list(itertools.permutations(SLOTS))


class PolyError(Exception):
    pass


# --------------------------------------------------------------------------------------------
# construction from Matveev coding (cyclic sequences of signed edges)
# --------------------------------------------------------------------------------------------

def from_matveev(faces, check=True):
    """faces: list of cyclic lists of nonzero ints (signed edge labels).
    Returns a Poly.  Vertices are inferred from corners: the corner between consecutive signed
    edges x, y of a face identifies end(x) and start(y) as edge-ends at a common vertex."""
    # edge-ends: (e, 0) = tail, (e, 1) = head
    def end_of(x):
        return (abs(x), 1) if x > 0 else (abs(x), 0)

    def start_of(x):
        return (abs(x), 0) if x > 0 else (abs(x), 1)

    edges = sorted({abs(x) for f in faces for x in f})
    occ = defaultdict(int)
    for f in faces:
        for x in f:
            occ[abs(x)] += 1
    for e in edges:
        if occ[e] != 3:
            raise PolyError("edge %d occurs %d times (need 3)" % (e, occ[e]))
    parent = {}

    def find(a):
        while parent.setdefault(a, a) != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    corners = []  # (end(x), start(y), face index, position)
    for fi, f in enumerate(faces):
        n = len(f)
        for k in range(n):
            x, y = f[k], f[(k + 1) % n]
            a, b = end_of(x), start_of(y)
            union(a, b)
            corners.append((a, b, fi, k))
    for e in edges:
        find((e, 0)); find((e, 1))
    classes = defaultdict(list)
    for ee in [(e, s) for e in edges for s in (0, 1)]:
        classes[find(ee)].append(ee)
    vlist = sorted(classes.values())
    if any(len(c) != 4 for c in vlist):
        raise PolyError("vertex with %s edge-ends" % [len(c) for c in vlist])
    slot_of = {}
    for v, c in enumerate(vlist):
        for s, ee in enumerate(sorted(c)):
            slot_of[ee] = (v, s)
    V = len(vlist)
    # each vertex must see each pair of slots exactly once as a corner
    seen = defaultdict(int)
    for a, b, fi, k in corners:
        va, sa = slot_of[a]
        vb, sb = slot_of[b]
        if va != vb or sa == sb:
            raise PolyError("bad corner")
        seen[(va, frozenset((sa, sb)))] += 1
    for v in range(V):
        for p in itertools.combinations(SLOTS, 2):
            if seen[(v, frozenset(p))] != 1:
                raise PolyError("vertex %d corner %s seen %d times" % (v, p, seen[(v, frozenset(p))]))
    partner = [None] * (4 * V)
    perm = [None] * (4 * V)
    for e in edges:
        vt, st = slot_of[(e, 0)]
        vh, sh = slot_of[(e, 1)]
        ht, hh = 4 * vt + st, 4 * vh + sh
        partner[ht], partner[hh] = hh, ht
        perm[ht], perm[hh] = {}, {}
    # sheets: each occurrence of edge e in a face gives a sheet
    for fi, f in enumerate(faces):
        n = len(f)
        for k in range(n):
            prv, x, nxt = f[(k - 1) % n], f[k], f[(k + 1) % n]
            e = abs(x)
            vt, st = slot_of[(e, 0)]
            vh, sh = slot_of[(e, 1)]
            if x > 0:
                # tail-end wing {(e,tail), end(prv)}, head-end wing {(e,head), start(nxt)}
                ot = slot_of[end_of(prv)][1]
                oh = slot_of[start_of(nxt)][1]
            else:
                ot = slot_of[start_of(nxt)][1]
                oh = slot_of[end_of(prv)][1]
            ht, hh = 4 * vt + st, 4 * vh + sh
            if ot in perm[ht] or oh in perm[hh]:
                raise PolyError("sheet clash on edge %d" % e)
            perm[ht][ot] = oh
            perm[hh][oh] = ot
    P = Poly(V, partner, perm)
    if check:
        P.validate()
    P.matveev_input = [list(f) for f in faces]
    return P


class Poly:
    def __init__(self, V, partner, perm):
        self.V = V
        self.partner = list(partner)
        self.perm = [dict(p) for p in perm]
        self._faces = None

    def copy(self):
        return Poly(self.V, self.partner, self.perm)

    # ---- basic structure ----
    def validate(self):
        V = self.V
        if len(self.partner) != 4 * V:
            raise PolyError("partner length")
        for h in range(4 * V):
            h2 = self.partner[h]
            if h2 is None or self.partner[h2] != h or h2 == h:
                raise PolyError("partner not an involution at %d" % h)
            p = self.perm[h]
            s, s2 = h % 4, h2 % 4
            if sorted(p.keys()) != [x for x in SLOTS if x != s]:
                raise PolyError("perm keys at %d: %s" % (h, p))
            if sorted(p.values()) != [x for x in SLOTS if x != s2]:
                raise PolyError("perm values at %d" % h)
            q = self.perm[h2]
            for a, b in p.items():
                if q[b] != a:
                    raise PolyError("perm not inverse at %d" % h)
        # singular graph connected
        seen = {0}
        stack = [0]
        while stack:
            v = stack.pop()
            for s in SLOTS:
                w = self.partner[4 * v + s] // 4
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        if len(seen) != V:
            raise PolyError("singular graph disconnected")
        return True

    def faces(self):
        """List of faces; each face is a list of directed corners (v, s_in, s_out) in cyclic order."""
        if self._faces is not None:
            return self._faces
        used = set()
        faces = []
        for v in range(self.V):
            for (a, b) in itertools.permutations(SLOTS, 2):
                if (v, a, b) in used or (v, b, a) in used:
                    continue
                cyc = []
                cur = (v, a, b)
                while True:
                    if cur in used:
                        raise PolyError("corner reused")
                    used.add(cur)
                    cyc.append(cur)
                    cv, si, so = cur
                    h = 4 * cv + so
                    h2 = self.partner[h]
                    nv, ns = h2 // 4, h2 % 4
                    nxt = (nv, ns, self.perm[h][si])
                    if nxt == (v, a, b):
                        break
                    cur = nxt
                faces.append(cyc)
        self._faces = faces
        return faces

    def edges(self):
        """list of (h, h') with h < h'."""
        return [(h, self.partner[h]) for h in range(4 * self.V) if h < self.partner[h]]

    def counts(self):
        return self.V, len(self.edges()), len(self.faces())

    def euler(self):
        V, E, F = self.counts()
        return V - E + F

    def twisted(self):
        """list of booleans, one per face."""
        res = []
        for cyc in self.faces():
            v, si, so = cyc[0]
            others = [x for x in SLOTS if x not in (si, so)]
            lab = others[0]
            for (cv, ci, co) in cyc:
                h = 4 * cv + co
                lab = self.perm[h][lab]
            # back at the start corner (after the last edge) -- the label is a slot at v
            res.append(lab != others[0])
        return res

    # ---- homology ----
    def chain_complex(self):
        """boundary matrices d2 (E x F) and d1 (V x E) over Z with edges oriented h -> h' (h<h')."""
        E = self.edges()
        eidx = {}
        for i, (h, h2) in enumerate(E):
            eidx[h] = (i, +1)    # traversed from h (start) to h2 (end): leaving through h
            eidx[h2] = (i, -1)
        F = self.faces()
        d2 = [[0] * len(F) for _ in E]
        for j, cyc in enumerate(F):
            for (v, si, so) in cyc:
                i, sg = eidx[4 * v + so]   # leave v through slot so: edge traversed starting at h=4v+so
                d2[i][j] += sg
        d1 = [[0] * len(E) for _ in range(self.V)]
        for i, (h, h2) in enumerate(E):
            d1[h // 4][i] -= 1
            d1[h2 // 4][i] += 1
        return d1, d2

    def homology(self):
        d1, d2 = self.chain_complex()
        V, E, F = self.counts()
        # check d1 d2 = 0
        for a in range(V):
            for j in range(F):
                if sum(d1[a][i] * d2[i][j] for i in range(E)) != 0:
                    raise PolyError("d1 d2 != 0")
        s1 = smith_diagonal(d1)
        s2 = smith_diagonal(d2)
        r1 = len([x for x in s1 if x != 0])
        r2 = len([x for x in s2 if x != 0])
        H0 = V - r1
        b1 = E - r1 - r2
        tors1 = [abs(x) for x in s2 if abs(x) > 1]
        b2 = F - r2
        return {"H0_rank": H0, "H1_rank": b1, "H1_torsion": tors1, "H2_rank": b2}

    def presentation(self):
        """Group presentation of pi_1 from a spanning tree of the singular graph:
        generators = edges not in the tree, relators = face boundary words (as lists of signed ints,
        generator numbering 1..g)."""
        E = self.edges()
        eid = {}
        for i, (h, h2) in enumerate(E):
            eid[h] = (i, +1)
            eid[h2] = (i, -1)
        # BFS tree
        tree = set()
        seen = {0}
        queue = [0]
        while queue:
            v = queue.pop(0)
            for s in SLOTS:
                h = 4 * v + s
                w = self.partner[h] // 4
                if w not in seen:
                    seen.add(w)
                    tree.add(eid[h][0])
                    queue.append(w)
        gens = [i for i in range(len(E)) if i not in tree]
        gnum = {i: k + 1 for k, i in enumerate(gens)}
        rels = []
        for cyc in self.faces():
            word = []
            for (v, si, so) in cyc:
                i, sg = eid[4 * v + so]
                if i in gnum:
                    word.append(sg * gnum[i])
            rels.append(free_reduce_cyclic(word))
        return len(gens), rels

    def matveev_code(self):
        """faces as cyclic lists of signed edges (edges numbered 1.., oriented h -> h', h<h')."""
        E = self.edges()
        eid = {}
        for i, (h, h2) in enumerate(E):
            eid[h] = i + 1
            eid[h2] = -(i + 1)
        return [[eid[4 * v + so] for (v, si, so) in cyc] for cyc in self.faces()]


def free_reduce_cyclic(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    while len(out) >= 2 and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def smith_diagonal(M):
    """Diagonal of the Smith normal form of an integer matrix (list of lists); returns list of
    nonzero diagonal entries (absolute values)."""
    A = [row[:] for row in M]
    m = len(A)
    n = len(A[0]) if m else 0
    diag = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        # find pivot with minimal abs in submatrix
        while True:
            piv = None
            for i in range(r, m):
                for j in range(c, n):
                    if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                        piv = (i, j)
            if piv is None:
                return diag
            i, j = piv
            A[r], A[i] = A[i], A[r]
            for row in A:
                row[c], row[j] = row[j], row[c]
            p = A[r][c]
            done = True
            for i in range(r + 1, m):
                q = A[i][c] // p
                if q:
                    A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                if A[i][c] != 0:
                    done = False
            for j in range(c + 1, n):
                q = A[r][j] // p
                if q:
                    for row in A:
                        row[j] -= q * row[c]
                if A[r][j] != 0:
                    done = False
            if done:
                # ensure divisibility condition (not needed for ranks/torsion of cokernel up to iso,
                # but we keep it simple: check remaining entries divisible by p)
                bad = None
                for i in range(r + 1, m):
                    for j in range(c + 1, n):
                        if A[i][j] % p != 0:
                            bad = (i, j)
                            break
                    if bad:
                        break
                if bad:
                    i, j = bad
                    A[r] = [a + b for a, b in zip(A[r], A[i])]
                    continue
                diag.append(abs(p))
                r += 1
                break
    return diag


# --------------------------------------------------------------------------------------------
# local moves: generic replacement of a set of vertices by a configuration
# --------------------------------------------------------------------------------------------
LET = {'A': 0, 'B': 1, 'C': 2, 'D': 3}
PAIRPOS = {  # King's symbol positions -> pair of slots
    'a': (1, 0), 'b': (0, 2), 'c': (2, 1), 'f': (3, 2), 'e': (1, 3), 'd': (3, 0)}
ORDER6 = ['a', 'b', 'c', 'f', 'e', 'd']


def sym_corners(entries):
    """entries: list of 6 sheet names in King's positions [a,b,c,f,e,d] (signs dropped).
    Returns dict frozenset{slot,slot} -> sheet name."""
    out = {}
    for pos, name in zip(ORDER6, entries):
        x, y = PAIRPOS[pos]
        out[frozenset((x, y))] = name.lstrip('-')
    return out


# configurations, read off King's relations (see report section 2)
T_OLD = {'u': ['j1', 'j2', 'j3', 'j9', 'j8', 'j7'], 'w': ['j4', 'j5', 'j6', 'j9', 'j8', 'j7']}
T_NEW = {'x1': ['j', 'j1', 'j2', 'j7', 'j5', 'j4'],
         'x2': ['j', 'j2', 'j3', 'j9', 'j6', 'j5'],
         'x3': ['j', 'j3', 'j1', 'j8', 'j4', 'j6']}
T_INT_NEW = [(('x1', 'A'), ('x3', 'B')), (('x1', 'B'), ('x2', 'A')), (('x2', 'B'), ('x3', 'A'))]
T_EXT = {('u', 'A'): ('x1', 'C'), ('u', 'B'): ('x3', 'C'), ('u', 'C'): ('x2', 'C'),
         ('w', 'A'): ('x1', 'D'), ('w', 'B'): ('x3', 'D'), ('w', 'C'): ('x2', 'D')}

N_OLD = {'v': ['a', 'b', 'c', 'f', 'e', 'd']}
N_NEW = {'v1': ['f', 'c', 'x', 'd', 'a', 'b'], 'v2': ['f', 'a', 'e', 'c', 'd', 'x']}
N_INT_NEW = [(('v1', 'C'), ('v2', 'D')), (('v2', 'A'), ('v1', 'B'))]
N_EXT = {('v', 'C'): ('v1', 'A'), ('v', 'A'): ('v1', 'D'), ('v', 'D'): ('v2', 'B'), ('v', 'B'): ('v2', 'C')}

L_OLD = {'v': ['a', 'b', 'c', 'f', 'e', 'd']}
L_NEW = {'v1': ['a', 'b', 'g', 'f', 'e', 'd'], 'v2': ['b', 'e', 'g', 'a', 'f', 'h'],
         'v3': ['b', 'c', 'e', 'a', 'h', 'f']}
L_INT_NEW = [(('v1', 'B'), ('v2', 'C')), (('v2', 'B'), ('v1', 'C')), (('v2', 'A'), ('v3', 'B')),
             (('v2', 'D'), ('v3', 'D'))]
L_EXT = {('v', 'A'): ('v1', 'A'), ('v', 'D'): ('v1', 'D'), ('v', 'C'): ('v3', 'A'), ('v', 'B'): ('v3', 'C')}


def replace(P, oldmap, old_sheets, new_sheets, int_new, ext, int_old=()):
    """Generic local replacement.
    oldmap: dict old-vertex-name -> (vertex index, slot labelling) where slot labelling is a dict
            letter -> slot index in P.
    old_sheets/new_sheets: dict name -> 6 sheet names in King's positions.
    int_new: internal edges of the new configuration (pairs of (name, letter)).
    ext: dict (old name, letter) -> (new name, letter) for external slots.
    int_old: internal edges of the old configuration (pairs of (name, letter)); they are deleted.
    Returns a new Poly."""
    old_c = {nm: sym_corners(old_sheets[nm]) for nm in old_sheets}
    new_c = {nm: sym_corners(new_sheets[nm]) for nm in new_sheets}
    old_vs = {nm: oldmap[nm][0] for nm in oldmap}
    removed = set(old_vs.values())
    if len(removed) != len(old_vs):
        raise PolyError("old vertices not distinct")
    keep = [v for v in range(P.V) if v not in removed]
    newnames = sorted(new_sheets)
    vid = {}
    for i, v in enumerate(keep):
        vid[('old', v)] = i
    for k, nm in enumerate(newnames):
        vid[('new', nm)] = len(keep) + k
    V2 = len(keep) + len(newnames)
    partner = [None] * (4 * V2)
    perm = [None] * (4 * V2)

    # sheet name maps
    def sheet_old(nm, X, Y):
        return old_c[nm][frozenset((LET[X], LET[Y]))]

    def sheet_new(nm, P_, R):
        return new_c[nm][frozenset((LET[P_], LET[R]))]

    # map of P half-edges at old vertices: P slot -> (name, letter)
    inv_label = {}
    for nm, (v, lab) in oldmap.items():
        for X, s in lab.items():
            inv_label[4 * v + s] = (nm, X)
    # translation of a P half-edge to the new complex: returns (new half-edge index, slotmap)
    # where slotmap maps "other slots at the P half-edge's vertex" to "other slots at the new one"
    def translate(h):
        v, s = h // 4, h % 4
        if v not in removed:
            return 4 * vid[('old', v)] + s, {x: x for x in SLOTS if x != s}
        nm, X = inv_label[h]
        if (nm, X) not in ext:
            return None, None
        nn, Pl = ext[(nm, X)]
        lab = oldmap[nm][1]
        inv = {s2: Y for Y, s2 in lab.items()}
        mp = {}
        for s2 in SLOTS:
            if s2 == s:
                continue
            Y = inv[s2]
            name = sheet_old(nm, X, Y)
            # find R at new vertex with sheet_new(nn, Pl, R) == name
            cands = [R for R in 'ABCD' if R != Pl and sheet_new(nn, Pl, R) == name]
            if len(cands) != 1:
                raise PolyError("sheet correspondence failed for %s" % name)
            mp[s2] = LET[cands[0]]
        return 4 * vid[('new', nn)] + LET[Pl], mp

    # old internal edges must be exactly the edges between old-labelled slots not in ext
    done = set()
    for h in range(4 * P.V):
        if h in done:
            continue
        h2 = P.partner[h]
        done.add(h); done.add(h2)
        t1, m1 = translate(h)
        t2, m2 = translate(h2)
        if t1 is None or t2 is None:
            if not (t1 is None and t2 is None):
                raise PolyError("half-internal edge")
            continue
        # new perm: other slot at t1 -> other slot at t2
        p = {}
        for x, y in P.perm[h].items():
            p[m1[x]] = m2[y]
        partner[t1], partner[t2] = t2, t1
        perm[t1] = p
        perm[t2] = {b: a for a, b in p.items()}
    for (n1, X1), (n2, X2) in int_new:
        t1 = 4 * vid[('new', n1)] + LET[X1]
        t2 = 4 * vid[('new', n2)] + LET[X2]
        p = {}
        for R in 'ABCD':
            if R == X1:
                continue
            name = sheet_new(n1, X1, R)
            cands = [S for S in 'ABCD' if S != X2 and sheet_new(n2, X2, S) == name]
            if len(cands) != 1:
                raise PolyError("internal sheet correspondence failed")
            p[LET[R]] = LET[cands[0]]
        partner[t1], partner[t2] = t2, t1
        perm[t1] = p
        perm[t2] = {b: a for a, b in p.items()}
    Q = Poly(V2, partner, perm)
    Q.validate()
    return Q


def label_vertex(P, v, order):
    """slot labelling of vertex v: order = tuple of 4 slots assigned to letters A,B,C,D."""
    return {L: s for L, s in zip('ABCD', order)}


def move_T(P, h, order_u):
    """T move on the edge through half-edge h (between distinct vertices).
    order_u: permutation of the 3 slots of u other than h%4, assigned to A,B,C (D = h%4)."""
    u, su = h // 4, h % 4
    h2 = P.partner[h]
    w, sw = h2 // 4, h2 % 4
    if u == w:
        raise PolyError("T move needs distinct vertices")
    lab_u = {'A': order_u[0], 'B': order_u[1], 'C': order_u[2], 'D': su}
    pm = P.perm[h]
    lab_w = {'A': pm[order_u[0]], 'B': pm[order_u[1]], 'C': pm[order_u[2]], 'D': sw}
    return replace(P, {'u': (u, lab_u), 'w': (w, lab_w)}, T_OLD, T_NEW, T_INT_NEW, T_EXT)


def move_N(P, v, order):
    lab = {L: s for L, s in zip('ABCD', order)}
    return replace(P, {'v': (v, lab)}, N_OLD, N_NEW, N_INT_NEW, N_EXT)


def move_L(P, v, order):
    lab = {L: s for L, s in zip('ABCD', order)}
    return replace(P, {'v': (v, lab)}, L_OLD, L_NEW, L_INT_NEW, L_EXT)


# --------------------------------------------------------------------------------------------
# colour sets, 6j-symbol classes, state sums
# --------------------------------------------------------------------------------------------
class ColourSet:
    """labels: list of hashable colour labels; inv: dict label -> label (involution)."""

    def __init__(self, labels, inv=None, name=None):
        self.labels = list(labels)
        self.inv = dict(inv) if inv else {c: c for c in labels}
        for c in self.labels:
            assert self.inv[self.inv[c]] == c
        self.name = name or "F%d" % len(labels)
        self.idx = {c: i for i, c in enumerate(self.labels)}
        self._canon = {}

    def worbit(self, c):
        """representative of {c, -c} (for weights and t)."""
        return min(self.idx[c], self.idx[self.inv[c]])

    def canon(self, col):
        """col: dict (x,y) -> colour for all 12 ordered pairs.  Canonical key under S4."""
        key0 = tuple(self.idx[col[(x, y)]] for (x, y) in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)))
        r = self._canon.get(key0)
        if r is not None:
            return r
        best = None
        for s in PERMS4:
            k = tuple(self.idx[col[(s[x], s[y])]] for (x, y) in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)))
            if best is None or k < best:
                best = k
        self._canon[key0] = best
        return best

    def king_key(self, a, b, c, f, e, d):
        """canonical key of King's symbol |a b c; f e d|."""
        iv = self.inv
        col = {}

        def put(x, y, val):
            col[(x, y)] = val
            col[(y, x)] = iv[val]
        put(1, 0, a); put(0, 2, b); put(2, 1, c); put(3, 2, f); put(1, 3, e); put(3, 0, d)
        return self.canon(col)

    def all_classes(self):
        out = set()
        for vals in itertools.product(self.labels, repeat=6):
            out.add(self.king_key(*vals))
        return sorted(out)

    def class_name(self, key):
        """King-style display name of a canonical key: |a b c; f e d| for slots 0..3."""
        lab = self.labels
        iv = self.inv
        # key gives colours of (0,1),(0,2),(0,3),(1,2),(1,3),(2,3)
        c01, c02, c03, c12, c13, c23 = [lab[i] for i in key]
        a = iv[c01]; b = c02; c = iv[c12]; f = iv[c23]; e = c13; d = iv[c03]
        return "|%s %s %s; %s %s %s|" % (a, b, c, f, e, d)


class VarTable:
    """Assigns polynomial-ring variable indices to W classes, weights and t's."""

    def __init__(self, F, Wclasses=None):
        self.F = F
        self.Wclasses = Wclasses if Wclasses is not None else F.all_classes()
        self.Widx = {k: i for i, k in enumerate(self.Wclasses)}
        self.worbs = sorted({F.worbit(c) for c in F.labels})
        nW = len(self.Wclasses)
        self.widx = {o: nW + i for i, o in enumerate(self.worbs)}
        self.tidx = {o: nW + len(self.worbs) + i for i, o in enumerate(self.worbs)}
        self.nvars = nW + 2 * len(self.worbs)

    def names(self, style='singular'):
        out = []
        for i, k in enumerate(self.Wclasses):
            out.append("W%d" % i)
        for o in self.worbs:
            out.append("w%d" % o)
        for o in self.worbs:
            out.append("t%d" % o)
        return out


def poly_add(P, Q, sc=1):
    for m, c in Q.items():
        v = P.get(m, 0) + sc * c
        if v:
            P[m] = v
        else:
            P.pop(m, None)
    return P


def poly_mul(P, Q):
    R = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            m = mono_mul(m1, m2)
            v = R.get(m, 0) + c1 * c2
            if v:
                R[m] = v
            else:
                R.pop(m, None)
    return R


def mono_mul(m1, m2):
    d = dict(m1)
    for i, e in m2:
        d[i] = d.get(i, 0) + e
    return tuple(sorted(d.items()))


def mono_from_list(idxs):
    d = defaultdict(int)
    for i in idxs:
        d[i] += 1
    return tuple(sorted(d.items()))


def state_sum(P, VT, zero_classes=frozenset(), one_classes=frozenset(), fixed=None):
    """King's modified Turaev-Viro state sum TV_F(P) as a dict monomial -> integer coefficient.
    Monomials are sorted tuples (var index, exponent).
    zero_classes: W classes set to 0 (simplifying assumptions), one_classes: W classes set to 1.
    fixed: dict var index -> value (int) to substitute (e.g. w(trivial colour) = 1)."""
    F = VT.F
    faces = P.faces()
    tw = P.twisted()
    labels = F.labels
    nF = len(faces)
    corners_by_vertex = defaultdict(list)  # v -> list of (face index, s_in, s_out)
    for fi, cyc in enumerate(faces):
        for (v, si, so) in cyc:
            corners_by_vertex[v].append((fi, si, so))
    res = defaultdict(int)
    inv = F.inv
    fixed = fixed or {}
    for phi in itertools.product(labels, repeat=nF):
        mono = []
        zero = False
        for v in range(P.V):
            col = {}
            for (fi, si, so) in corners_by_vertex[v]:
                col[(si, so)] = phi[fi]
                col[(so, si)] = inv[phi[fi]]
            k = F.canon(col)
            if k in zero_classes:
                zero = True
                break
            if k in one_classes:
                continue
            mono.append(VT.Widx[k])
        if zero:
            continue
        coeff = 1
        for fi in range(nF):
            o = F.worbit(phi[fi])
            iw = VT.widx[o]
            if iw in fixed:
                coeff *= fixed[iw]
            else:
                mono.append(iw)
            if tw[fi]:
                it = VT.tidx[o]
                if it in fixed:
                    coeff *= fixed[it]
                else:
                    mono.append(it)
        if coeff:
            res[mono_from_list(mono)] += coeff
    return {m: c for m, c in res.items() if c}


def poly_to_singular(Pl, names):
    if not Pl:
        return "0"
    terms = []
    for m, c in sorted(Pl.items()):
        fac = []
        for i, e in m:
            fac.append(names[i] if e == 1 else "%s^%d" % (names[i], e))
        mon = "*".join(fac)
        if mon:
            if c == 1:
                terms.append(mon)
            elif c == -1:
                terms.append("-" + mon)
            else:
                terms.append("%d*%s" % (c, mon))
        else:
            terms.append(str(c))
    s = "+".join(terms)
    return s.replace("+-", "-")


# --------------------------------------------------------------------------------------------
# King's ideal I_F^AC (relations (1)-(4) of the Habilitation, G = {*})
# --------------------------------------------------------------------------------------------
def king_ideal(VT, zero_classes=frozenset(), one_classes=frozenset(), fixed=None, which=('BE', 'N', 'L', 'T2')):
    """Generators of I_F^AC as polynomials (dicts).  Simplifying assumptions are applied by
    substitution (classes set to 0/1, variables fixed)."""
    F = VT.F
    L = F.labels
    iv = F.inv
    fixed = fixed or {}

    def W(a, b, c, f, e, d):
        k = F.king_key(a, b, c, f, e, d)
        if k in zero_classes:
            return None
        if k in one_classes:
            return ()
        return (VT.Widx[k],)

    def wv(x):
        i = VT.widx[F.worbit(x)]
        return (i,)

    def tv(x):
        i = VT.tidx[F.worbit(x)]
        return (i,)

    def term(parts, coeff=1):
        idxs = []
        for p in parts:
            if p is None:
                return None
            idxs.extend(p)
        c = coeff
        keep = []
        for i in idxs:
            if i in fixed:
                c *= fixed[i]
            else:
                keep.append(i)
        if c == 0:
            return None
        return (mono_from_list(keep), c)

    def add(Pl, t, sgn=1):
        if t is None:
            return
        m, c = t
        v = Pl.get(m, 0) + sgn * c
        if v:
            Pl[m] = v
        else:
            Pl.pop(m, None)

    gens = []
    neg = iv
    if 'BE' in which:
        for j in itertools.product(L, repeat=9):
            j1, j2, j3, j4, j5, j6, j7, j8, j9 = j
            Pl = {}
            add(Pl, term([W(j1, j2, j3, j9, j8, j7), W(j4, j5, j6, neg[j9], neg[j8], neg[j7])]))
            for x in L:
                add(Pl, term([wv(x), W(x, j1, j2, j7, neg[j5], neg[j4]), W(x, j2, j3, j9, neg[j6], neg[j5]),
                              W(x, j3, j1, neg[j8], neg[j4], neg[j6])]), -1)
            if Pl:
                gens.append(('BE', j, Pl))
    if 'N' in which:
        for (a, b, c, f, e, d) in itertools.product(L, repeat=6):
            Pl = {}
            add(Pl, term([W(a, b, c, f, e, d)]))
            for x in L:
                add(Pl, term([wv(x), tv(a), tv(b), tv(c), tv(d), tv(e), tv(f), tv(x),
                              W(f, c, neg[x], neg[d], a, b), W(f, neg[a], e, c, d, x)]), -1)
            if Pl:
                gens.append(('N', (a, b, c, f, e, d), Pl))
    if 'L' in which:
        for (a, b, c, f, e, d) in itertools.product(L, repeat=6):
            Pl = {}
            add(Pl, term([W(a, b, c, f, e, d)]))
            for g in L:
                for h in L:
                    add(Pl, term([wv(g), wv(h), tv(g), tv(c), W(a, b, g, f, e, d), W(b, e, g, a, f, h),
                                  W(b, c, e, neg[a], h, f)]), -1)
            if Pl:
                gens.append(('L', (a, b, c, f, e, d), Pl))
    if 'T2' in which:
        for o in VT.worbs:
            Pl = {}
            add(Pl, term([(VT.tidx[o],), (VT.tidx[o],)]))
            add(Pl, term([]), -1)
            if Pl:
                gens.append(('T2', o, Pl))
    return gens


def dedupe(gens):
    seen = set()
    out = []
    for kind, lab, Pl in gens:
        key = tuple(sorted(Pl.items()))
        nkey = tuple(sorted((m, -c) for m, c in Pl.items()))
        if key in seen or nkey in seen:
            continue
        seen.add(key)
        out.append((kind, lab, Pl))
    return out
