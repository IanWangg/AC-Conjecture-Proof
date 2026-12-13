#!/usr/bin/env python3
"""Round 30 `nullsector`: library.

* Grading twists T_B (report §1): for a point (V, w, t) whose supported triads each contain an even
  number of labels from A (a Z/2-grading of the support) and B a subset of A,
      t'(x) = -t(x) for x in B,   V'(K) = (-1)^([S_A(K) is a 4-cycle] * n_B(K)) V(K),
  where S_A(K) is the set of A-coloured edges of the vertex colouring K (a cycle of K4: empty,
  triangle or 4-cycle) and n_B(K) the number of B-coloured edges.
* The twistedness lemma check: for every Z/2-cycle z of a special polyhedron, a 2-cell f in supp z is
  twisted iff it has an odd number of corners at vertices where the link of supp z is a 4-cycle.
* Special polyhedra from face pairings of tetrahedra (all six gluing maps allowed, so edges may be
  identified with themselves reversed: twisted 2-cells), given both as disk words (for the Round 27
  evaluator SP/statesum) and directly (an independent evaluator that reads vertex colourings and
  twistedness off the face pairing).
"""
import itertools
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import Point, canon, node_triads  # noqa: E402

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
OPP = {0: 5, 1: 4, 2: 3, 3: 2, 4: 1, 5: 0}     # opposite edge of K4 (complementary pair)


# ----------------------------------------------------------------------------------------------
# gradings and grading twists
def check_grading(pt, A):
    """every supported triad has an even number of labels in A."""
    for tri in pt.supported_triads():
        if sum(1 for x in tri if x in A) % 2:
            return False
    return True


def is_4cycle(col, A):
    E = [k for k in range(6) if col[k] in A]
    if len(E) != 4:
        return False
    a, b = [k for k in range(6) if col[k] not in A]
    return OPP[a] == b


def twist_sign(col, A, B):
    if not is_4cycle(col, A):
        return 1
    return -1 if sum(1 for k in range(6) if col[k] in B) % 2 else 1


def grading_twist(pt, A, B):
    assert set(B) <= set(A) and check_grading(pt, A)
    F = pt.F
    Vv = {}
    for col, v in pt.Vc.items():
        if v and canon(col) == col:
            Vv[col] = F.neg_t[v] if twist_sign(col, A, B) < 0 else v
    t = [F.neg_t[x] if i in B else x for i, x in enumerate(pt.t)]
    return Point(F, pt.m, Vv, list(pt.w), t, name=pt.name + "|T%s" % "".join(map(str, sorted(B))))


def relabel(pt, sig):
    """point with labels renamed: old label i -> new label sig[i]."""
    F = pt.F
    m = pt.m
    inv = [0] * m
    for i, s in enumerate(sig):
        inv[s] = i
    Vv = {}
    for col in itertools.product(range(m), repeat=6):
        if canon(col) != col:
            continue
        v = pt.V(tuple(inv[c] for c in col))
        if v:
            Vv[col] = v
    return Point(F, m, Vv, [pt.w[inv[j]] for j in range(m)], [pt.t[inv[j]] for j in range(m)],
                 name=pt.name + "|rl")


# ----------------------------------------------------------------------------------------------
# Z/2 cycles of a special polyhedron given as SP (round27_nullsector_core.SP)
def z2_cycle_basis(P):
    """basis of Z_2(P;F_2) = ker(d_2 : C_2 -> C_1) over F_2, as bit masks over the disks."""
    nd = len(P.disks)
    eidx = {e: k for k, e in enumerate(P.edges)}
    cols = []
    for i, d in enumerate(P.disks):
        v = 0
        for x in d:
            v ^= 1 << eidx[abs(x)]
        cols.append(v)
    # kernel of the map F_2^nd -> F_2^E, f -> cols[f]
    basis = []          # (pivot-reduced image, combination mask)
    kernel = []
    for i in range(nd):
        img, comb = cols[i], 1 << i
        for (b_img, b_comb, piv) in basis:
            if img >> piv & 1:
                img ^= b_img
                comb ^= b_comb
        if img == 0:
            kernel.append(comb)
        else:
            piv = img.bit_length() - 1
            basis.append((img, comb, piv))
    return kernel


def all_cycles(basis, limit=12):
    if len(basis) > limit:
        basis = basis[:limit]
    out = []
    for bits in range(1, 1 << len(basis)):
        z = 0
        for k in range(len(basis)):
            if bits >> k & 1:
                z ^= basis[k]
        out.append(z)
    return out


def twistedness_lemma_check(P, z):
    """returns number of cells f in supp z violating: tw(f) == parity of #corners of f at
    vertices whose S-link is a 4-cycle."""
    S = {f for f in range(len(P.disks)) if z >> f & 1}
    cnt = {f: 0 for f in S}
    for arcs in P.arcs:
        inS = [a in S for a in arcs]
        ns = sum(inS)
        assert ns in (0, 3, 4), ("S-link not a cycle", ns)
        if ns == 4:
            for a in arcs:
                if a in S:
                    cnt[a] += 1
    return sum(1 for f in S if (cnt[f] % 2 == 1) != bool(P.tw[f]))


# ----------------------------------------------------------------------------------------------
# face pairings of tetrahedra
def random_face_pairing(n, rng, orientable=False):
    """list of (faceA, faceB, perm) with face = (tet, k) (opposite vertex k) and perm a tuple
    p of length 4 with p[k_A] = k_B mapping the vertices of face A to those of face B."""
    faces = [(t, k) for t in range(n) for k in range(4)]
    rng.shuffle(faces)
    out = []
    for i in range(0, 4 * n, 2):
        A, B = faces[i], faces[i + 1]
        src = [v for v in range(4) if v != A[1]]
        dst = [v for v in range(4) if v != B[1]]
        perms = list(itertools.permutations(dst))
        if orientable:
            perms = [q for q in perms if _sign_ok(A[1], B[1], src, q)]
        q = rng.choice(perms)
        p = [None] * 4
        p[A[1]] = B[1]
        for s, d in zip(src, q):
            p[s] = d
        out.append((A, B, tuple(p)))
    return out


def _perm_parity(p):
    p = list(p)
    s = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                s ^= 1
    return s


def _sign_ok(ka, kb, src, q):
    p = [None] * 4
    p[ka] = kb
    for s, d in zip(src, q):
        p[s] = d
    return _perm_parity(p) == 1        # orientation-reversing as a map of R^4 coordinates


def connected(n, pairing):
    par = list(range(n))

    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for A, B, p in pairing:
        par[f(A[0])] = f(B[0])
    return len({f(i) for i in range(n)}) == 1


class FacePairing:
    """dual special polyhedron of a face pairing; independent of round27_nullsector_core.SP."""

    def __init__(self, n, pairing):
        self.n = n
        self.pairing = pairing
        self.glue = {}
        for idx, (A, B, p) in enumerate(pairing):
            pinv = [None] * 4
            for a, b in enumerate(p):
                pinv[b] = a
            self.glue[A] = (B, tuple(p), idx, +1)
            self.glue[B] = (A, tuple(pinv), idx, -1)
        # edge classes
        self.cell_of = {}       # (tet, frozenset{i,j}) -> cell index
        self.disks = []         # disk words (signed face-pair numbers, 1-based)
        self.tw = []
        for t in range(n):
            for (i, j) in PAIRS:
                key = (t, frozenset((i, j)))
                if key in self.cell_of:
                    continue
                cid = len(self.disks)
                k, l = [v for v in range(4) if v not in (i, j)]
                start = (t, i, j, l)
                state = start
                word = []
                while True:
                    T, a, b, ex = state
                    self.cell_of[(T, frozenset((a, b)))] = cid
                    other = [v for v in range(4) if v not in (a, b, ex)][0]
                    (T2, k2), p, idx, sgn = self.glue[(T, ex)]
                    word.append(sgn * (idx + 1))
                    a2, b2, o2 = p[a], p[b], p[other]
                    state = (T2, a2, b2, o2)       # next exit face: opposite the image of 'other'
                    if state[0] == t and {state[1], state[2]} == {i, j} and state[3] == l:
                        break
                self.disks.append(word)
                self.tw.append(state[1] != i)
        self.nc = len(self.disks)
        # vertex colourings: nodes = faces F0..F3, link edge (Fa,Fb) <-> tet edge complement{a,b}
        self.vcells = []
        for t in range(n):
            arcs = []
            for (a, b) in PAIRS:
                c, d = [v for v in range(4) if v not in (a, b)]
                arcs.append(self.cell_of[(t, frozenset((c, d)))])
            self.vcells.append(arcs)

    @property
    def chi(self):
        return self.n - 2 * self.n + self.nc

    def statesum(self, pt, want_terms=False):
        """Z = sum_c prod_f w(c_f) t(c_f)^tw(f) prod_T V(c|T), backtracking over cells."""
        F = pt.F
        m = pt.m
        order = []
        seen = set()
        for arcs in self.vcells:
            for c in arcs:
                if c not in seen:
                    seen.add(c)
                    order.append(c)
        pos = {c: k for k, c in enumerate(order)}
        done_at = [[] for _ in order]
        for vt, arcs in enumerate(self.vcells):
            done_at[max(pos[c] for c in arcs)].append(vt)
        col = [0] * self.nc
        fw = [[F.mul(pt.w[a], pt.t[a]) if self.tw[c] else pt.w[a] for a in range(m)] for c in range(self.nc)]
        tot = [0]
        terms = []

        def rec(k, acc):
            if k == len(order):
                tot[0] = F.add(tot[0], acc)
                if want_terms:
                    terms.append((tuple(col), acc))
                return
            c = order[k]
            for a in range(m):
                col[c] = a
                x = F.mul(acc, fw[c][a])
                if x == 0:
                    continue
                for vt in done_at[k]:
                    v = pt.V(tuple(col[q] for q in self.vcells[vt]))
                    x = F.mul(x, v)
                    if x == 0:
                        break
                if x:
                    rec(k + 1, x)
        rec(0, 1)
        return (tot[0], terms) if want_terms else tot[0]

    def z2_dim(self):
        """dim H_2(P;F_2) = dim ker(d_2) (2-complex)."""
        E = 2 * self.n
        rows = []
        for d in self.disks:
            v = 0
            for x in d:
                v ^= 1 << (abs(x) - 1)
            rows.append(v)
        r = 0
        piv = []
        for v in rows:
            for b in piv:
                if v ^ b < v:
                    v ^= b
            if v:
                piv.append(v)
                piv.sort(reverse=True)
                r += 1
        return self.nc - r


def h1_order(P):
    """|H_1(P;Z)| (0 if infinite) for an SP."""
    b1, tors, b2 = P.homology()
    if b1:
        return 0
    o = 1
    for t in tors:
        o *= t
    return o


# ----------------------------------------------------------------------------------------------
# disk words -> face pairing (independent of round27_nullsector_core.SP): the second evaluator
def facepairing_from_disks(disks):
    """vertices = classes of triple-line ends joined by corners; nodes = the 4 ends at a vertex
    (sorted); the triple line e becomes the gluing of face (tail vertex, tail node) to face
    (head vertex, head node), with vertex b of the tail face (= the corner from the tail node to
    node b) sent to the head-side node of the same sheet."""
    disks = [list(d) for d in disks]
    arr = lambda x: (abs(x), 1) if x > 0 else (abs(x), 0)   # noqa: E731
    dep = lambda x: (abs(x), 0) if x > 0 else (abs(x), 1)   # noqa: E731
    par = {}

    def f(a):
        par.setdefault(a, a)
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    corner = {}          # (disk, p) -> (end at arrival of letter p, end at departure of letter p+1)
    for i, d in enumerate(disks):
        for p in range(len(d)):
            a, b = arr(d[p]), dep(d[(p + 1) % len(d)])
            corner[(i, p)] = (a, b)
            ra, rb = f(a), f(b)
            if ra != rb:
                par[ra] = rb
    edges = sorted({abs(x) for d in disks for x in d})
    cls = {}
    for e in edges:
        for s in (0, 1):
            cls.setdefault(f((e, s)), []).append((e, s))
    verts = sorted(sorted(v) for v in cls.values())
    vof = {}
    node = {}
    for k, v in enumerate(verts):
        if len(v) != 4:
            raise ValueError("vertex with %d ends" % len(v))
        for j, en in enumerate(v):
            vof[en] = k
            node[en] = j
    occ = {e: [] for e in edges}
    for i, d in enumerate(disks):
        for p, x in enumerate(d):
            occ[abs(x)].append((i, p, x > 0))
    pairing = []
    for idx, e in enumerate(edges):
        assert len(occ[e]) == 3
        tail, head = (e, 0), (e, 1)
        at, ah = node[tail], node[head]
        perm = [None] * 4
        perm[at] = ah
        for (i, p, pos) in occ[e]:
            L = len(disks[i])
            c_after = corner[(i, p)]               # at the arrival end of letter p
            c_before = corner[(i, (p - 1) % L)]    # at the departure end of letter p
            # the corner at the tail end and at the head end, as the far end of the corner
            if pos:     # traversal tail -> head: arrival end = head
                far_h = c_after[1]
                far_t = c_before[0]
            else:       # traversal head -> tail: arrival end = tail
                far_t = c_after[1]
                far_h = c_before[0]
            bt, bh = node[far_t], node[far_h]
            assert vof[far_t] == vof[tail] and vof[far_h] == vof[head]
            if perm[bt] is not None:
                raise ValueError("corner structure not K4 at edge %d" % e)
            perm[bt] = bh
        assert sorted(perm) == [0, 1, 2, 3], perm
        pairing.append(((vof[tail], at), (vof[head], ah), tuple(perm)))
    return FacePairing(len(verts), pairing)


def canon_cyclic(word):
    n = len(word)
    cands = []
    for w in (list(word), [-x for x in reversed(word)]):
        for r in range(n):
            cands.append(tuple(w[r:] + w[:r]))
    return min(cands)


def same_disks(A, B):
    return sorted(canon_cyclic(d) for d in A) == sorted(canon_cyclic(d) for d in B)


# ----------------------------------------------------------------------------------------------
# "trefoil spine + one disc" polyhedra: the Fagan-McCammond construction of round25_kingtv_ym with
# an arbitrary strip sequence (FM's Y_{2n+1} is the palindromic sequence of AK(n)).  The loop gamma
# runs through the strips sig[0..m-1] (labels 0,1,2) of the Moebius band M whose boundary wraps
# three times around the circle S; the disc is attached along gamma.  Same formulas as
# round25_kingtv_ym.build_Y; the asserts reject sequences whose arcs cross or do not close up.
def build_trefoil_disc(sig):
    from fractions import Fraction as Fr
    m = len(sig)
    arcs = []
    for i in range(m):
        j = sig[i]
        x0 = (i + j) % 2
        for k in range(-3, 4):
            xs = x0 if k % 2 == 0 else 1 - x0
            ys = Fr(i, m) - j + 3 * k
            ye = Fr(i + 1, m) - j + 3 * k
            arcs.append((i + 1, (xs, ys), (1 - xs, ye), k))
    c = {i: (Fr(i, m) + (i % 2)) % 2 for i in range(m)}

    def svertex(x, y):
        pos = (y + x) % 2
        for i in range(m):
            if c[i] == pos:
                return i
        raise ValueError("not a vertex")
    for (num, (xs, ys), (xe, ye), k) in arcs:
        if svertex(xs, ys) != num - 1 or svertex(xe, ye) != num % m:
            raise ValueError("arc endpoints")
    arcs.sort(key=lambda a: (a[1][1] + a[2][1]) / 2)
    for side in (0, 1):
        hs = [a[1][1] if a[1][0] == side else a[2][1] for a in arcs]
        if not all(hs[q] < hs[q + 1] for q in range(len(hs) - 1)):
            raise ValueError("arcs cross")

    def side_path(side, y1, y2):
        out = []
        y = y1
        while y < y2:
            v = svertex(side, y)
            out.append(m + v + 1)
            y += Fr(2, m)
        if y != y2:
            raise ValueError("side path")
        return out
    faces = []
    for q in range(len(arcs) - 1):
        lo, hi = arcs[q], arcs[q + 1]
        if lo[3] != 0:
            continue

        def ends(a):
            p = {a[1][0]: a[1][1], a[2][0]: a[2][1]}
            return p[0], p[1]
        lo0, lo1 = ends(lo)
        hi0, hi1 = ends(hi)
        word = [lo[0] if lo[1][0] == 0 else -lo[0]]
        word += side_path(1, lo1, hi1)
        word.append(hi[0] if hi[1][0] == 1 else -hi[0])
        word += [-e for e in reversed(side_path(0, lo0, hi0))]
        faces.append(word)
    if len(faces) != m:
        raise ValueError("faces")
    faces.append(list(range(1, m + 1)))
    return faces
