#!/usr/bin/env python3
"""Round 28 `charp`: exact 6j data of Rep(G) for the symmetric groups G = S3, S4 over Q, in the
"epsilon-symmetric" gauge, as state-sum data (V, w, t, E) for special polyhedra.

Construction (all exact, Fractions):
  * rational irreducible representations rho_a (S3: 1, sgn, 2;  S4: 1, sgn, 2, 3, 3' = 3 (x) sgn),
    invariant Gram forms B_a = sum_g rho(g)^T rho(g);
  * for every admissible triad {a,b,c} a primitive integral invariant tensor T_abc in V_a (x) V_b (x) V_c
    (the invariant space is 0- or 1-dimensional: these groups are multiplicity free);
  * the twist sign t(c) := the sign by which the transposition of the two a-legs acts on T_aac (the
    c-channel lies in Sym^2 a or in Lambda^2 a); the script asserts that this does not depend on a
    and that the S3-action on T_aaa is the character sgn^{(1-t(a))/2};
  * epsilon-symmetric tensors: T_{sigma(abc)} = eps^{sgn sigma} sigma(T_abc), eps(abc) = t(a)t(b)t(c);
  * V(K) := the tetrahedral network evaluation of the K4 colouring K, each node using the tensor with
    legs in the cyclic order of a fixed planar rotation system, edges contracted with B;
    asserted to be S4-invariant (orientation-reversing automorphisms change every node by eps, and
    prod_nodes eps = prod_arcs t^2 = 1);
  * w(a) = dim V_a, E(abc) = 1 / <T_abc, T_abc>_B (theta network), or its signed variant.

Then: all Round-25 template equations U, T1, L~ (m^6 each, exact) and T (m^9, exact by integer
arithmetic after clearing denominators), bubble weights, and the self-odd test (vertex classes with
a node triad (a,a,a), t(a) = -1, that are non-zero).

  python3 -B experiments/round28_charp_repg.py S4 [--noT] [--out results/round28_charp_repg_S4.txt]
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
PIDX = {}
for _k, (_a, _b) in enumerate(PAIRS):
    PIDX[(_a, _b)] = _k
    PIDX[(_b, _a)] = _k
# planar rotation system of K4 (node 0 in the centre, 1, 2, 3 counter-clockwise around it)
ROT = {0: (1, 2, 3), 1: (0, 3, 2), 2: (0, 1, 3), 3: (0, 2, 1)}


# ------------------------------------------------------------------ exact linear algebra
def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def kron(A, B):
    return [[A[i][j] * B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))]
            for i in range(len(A)) for k in range(len(B))]


def nullspace(M, n):
    """basis of {x in Q^n : M x = 0} (M a list of rows)."""
    rows = [[Fraction(x) for x in r] for r in M]
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 / rows[r][c]
        rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
        if r == len(rows):
            break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -rows[i][fc]
        basis.append(v)
    return basis


def primitive(v):
    from math import gcd
    den = 1
    for x in v:
        den = den * x.denominator // gcd(den, x.denominator)
    w = [int(x * den) for x in v]
    g = 0
    for x in w:
        g = gcd(g, abs(x))
    w = [x // g for x in w]
    first = next(x for x in w if x != 0)
    if first < 0:
        w = [-x for x in w]
    return w


def solve_coords(basis, vec):
    """coordinates of vec in the span of basis (list of vectors), exact."""
    n = len(basis)
    M = [[basis[j][i] for j in range(n)] + [vec[i]] for i in range(len(vec))]
    # least-squares-free: solve via nullspace of [basis | -vec]
    ns = nullspace([[Fraction(basis[j][i]) for j in range(n)] + [-Fraction(vec[i])] for i in range(len(vec))], n + 1)
    for v in ns:
        if v[n] != 0:
            return [x / v[n] for x in v[:n]]
    raise ValueError("vector not in span")


# ------------------------------------------------------------------ groups and irreps
def perm_mul(p, q):          # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(q)))


def closure(gens):
    n = len(gens[0])
    e = tuple(range(n))
    elems = [e]
    words = {e: []}
    frontier = [e]
    while frontier:
        new = []
        for x in frontier:
            for gi, g in enumerate(gens):
                y = perm_mul(g, x)
                if y not in words:
                    words[y] = [gi] + words[x]
                    elems.append(y)
                    new.append(y)
        frontier = new
    return elems, words


def sign(p):
    s = 1
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        j, L = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            L += 1
        if L % 2 == 0:
            s = -s
    return s


def perm_matrix(p):
    n = len(p)
    return [[1 if p[j] == i else 0 for j in range(n)] for i in range(n)]


def sub_rep(Pmat, basis):
    """matrix of the permutation matrix Pmat on the invariant subspace spanned by basis (columns)."""
    cols = []
    for b in basis:
        img = [sum(Pmat[i][j] * b[j] for j in range(len(b))) for i in range(len(b))]
        cols.append(solve_coords(basis, img))
    return transpose(cols)


def group_data(name):
    if name == "S3":
        gens = [(1, 0, 2), (1, 2, 0)]
    elif name == "S4":
        gens = [(1, 0, 2, 3), (1, 2, 3, 0)]
    else:
        raise ValueError(name)
    elems, words = closure(gens)
    n = len(gens[0])
    reps = {}
    reps["1"] = {g: [[Fraction(1)]] for g in elems}
    reps["sgn"] = {g: [[Fraction(sign(g))]] for g in elems}
    std = [[1 if i == k else (-1 if i == k + 1 else 0) for i in range(n)] for k in range(n - 1)]
    reps["std"] = {g: [[Fraction(x) for x in r] for r in sub_rep(perm_matrix(g), std)] for g in elems}
    if name == "S3":
        labels = ["1", "sgn", "std"]
    else:
        # 2-dim irrep through S4 -> S3 (action on the three pairings), and 3' = std (x) sgn
        pairings = [frozenset([frozenset([0, 1]), frozenset([2, 3])]), frozenset([frozenset([0, 2]), frozenset([1, 3])]),
                    frozenset([frozenset([0, 3]), frozenset([1, 2])])]

        def act(g):
            out = []
            for P in pairings:
                img = frozenset(frozenset(g[i] for i in pr) for pr in P)
                out.append(pairings.index(img))
            return tuple(out)
        std3 = [[1, -1, 0], [0, 1, -1]]
        reps["two"] = {g: [[Fraction(x) for x in r] for r in sub_rep(perm_matrix(act(g)), std3)] for g in elems}
        reps["stdp"] = {g: [[x * sign(g) for x in r] for r in reps["std"][g]] for g in elems}
        labels = ["1", "sgn", "two", "std", "stdp"]
    return elems, gens, labels, reps


def build(name):
    elems, gens, labels, reps = group_data(name)
    m = len(labels)
    dims = [len(reps[l][elems[0]]) for l in labels]
    # check homomorphism property on a few products and character orthogonality (irreducibility)
    for l in labels:
        R = reps[l]
        for g in elems[:6]:
            for h in elems[:6]:
                assert matmul(R[g], R[h]) == R[perm_mul(g, h)], "not a homomorphism: %s" % l
        chi = [sum(R[g][i][i] for i in range(len(R[g]))) for g in elems]
        assert sum(c * c for c in chi) == len(elems), "not irreducible: %s" % l
    B = []
    for l in labels:
        R = reps[l]
        d = len(R[elems[0]])
        S = [[Fraction(0)] * d for _ in range(d)]
        for g in elems:
            S = [[S[i][j] + x for j, x in enumerate(row)] for i, row in enumerate(matmul(transpose(R[g]), R[g]))]
        B.append(S)
    # invariant tensors
    T = {}
    for a, b, c in itertools.combinations_with_replacement(range(m), 3):
        n = dims[a] * dims[b] * dims[c]
        M = []
        for g in gens:
            K = kron(kron(reps[labels[a]][g], reps[labels[b]][g]), reps[labels[c]][g])
            for i in range(n):
                M.append([K[i][j] - (1 if i == j else 0) for j in range(n)])
        ns = nullspace(M, n)
        assert len(ns) <= 1, "multiplicity > 1 for %s" % ((a, b, c),)
        if ns:
            T[(a, b, c)] = primitive(ns[0])
    return labels, dims, B, T, reps, elems


def tens_get(Tv, dims3, idx):
    i, j, k = idx
    return Tv[(i * dims3[1] + j) * dims3[2] + k]


def symmetry_signs(labels, dims, T):
    """t(c) from T_aac, consistency, and the S3 character on T_aaa."""
    m = len(labels)
    tsgn = {}
    for (a, b, c), Tv in T.items():
        d3 = (dims[a], dims[b], dims[c])
        idxs = list(itertools.product(range(d3[0]), range(d3[1]), range(d3[2])))
        if a == b:
            sw = [tens_get(Tv, d3, (j, i, k)) for (i, j, k) in idxs]
            s = 1 if sw == Tv else (-1 if sw == [-x for x in Tv] else None)
            assert s is not None
            assert tsgn.setdefault(c, s) == s, "inconsistent t(%d)" % c
        if b == c:
            sw = [tens_get(Tv, d3, (i, k, j)) for (i, j, k) in idxs]
            s = 1 if sw == Tv else (-1 if sw == [-x for x in Tv] else None)
            assert s is not None
            assert tsgn.setdefault(a, s) == s, "inconsistent t(%d)" % a
    for a in range(m):
        tsgn.setdefault(a, 1)
    return [tsgn[a] for a in range(m)]


class RepGData:
    def __init__(self, name):
        self.name = name
        self.labels, self.dims, self.B, self.T, self.reps, self.elems = build(name)
        self.m = len(self.labels)
        self.t = symmetry_signs(self.labels, self.dims, self.T)
        self.eps = lambda a, b, c: self.t[a] * self.t[b] * self.t[c]

    def nparr(self, srt):
        import numpy as np
        Tv = self.T[srt]
        d3 = tuple(self.dims[x] for x in srt)
        return np.array([int(x) for x in Tv], dtype=object).reshape(d3)

    def tensor(self, legs):
        """epsilon-symmetric tensor (numpy object array) for an ordered triple of labels, or None."""
        import numpy as np
        srt = tuple(sorted(legs))
        if srt not in self.T:
            return None
        # permutation pi with legs[pi[k]] = srt[k]; tensor axis q of the result = leg q
        for pi in itertools.permutations(range(3)):
            if tuple(legs[pi[k]] for k in range(3)) == srt:
                break
        e = self.eps(*legs) if sign(pi) == -1 else 1
        A = self.nparr(srt)                     # axes in sorted order: axis k <-> leg pi[k]
        inv = [0, 0, 0]
        for k in range(3):
            inv[pi[k]] = k
        return e * np.transpose(A, inv)

    def Bnp(self, a):
        import numpy as np
        return np.array([[int(x) for x in r] for r in self.B[a]], dtype=object)

    def theta(self, a, b, c):
        import numpy as np
        srt = tuple(sorted((a, b, c)))
        if srt not in self.T:
            return None
        A = self.nparr(srt)
        B0, B1, B2 = (self.Bnp(x) for x in srt)
        return Fraction(int(np.einsum("ijk,il,jm,kn,lmn->", A, B0, B1, B2, A)))

    def tet(self, col):
        """tetrahedral network evaluation of the K4 colouring col (PAIRS order): node v uses the
        epsilon-symmetric tensor with legs in the cyclic order ROT[v]; every arc is contracted with B
        (applied at its lower end)."""
        import numpy as np
        L = "abcdef"
        ops, subs = [], []
        for v in range(4):
            legs = tuple(col[PIDX[(v, u)]] for u in ROT[v])
            A = self.tensor(legs)
            if A is None:
                return Fraction(0)
            for q, u in enumerate(ROT[v]):
                if v < u:
                    A = np.moveaxis(np.tensordot(self.Bnp(legs[q]), A, axes=([1], [q])), 0, q)
            ops.append(A)
            subs.append("".join(L[PIDX[(v, u)]] for u in ROT[v]))
        return Fraction(int(np.einsum(",".join(subs) + "->", *ops)))


def perm_on_pairs(pi):
    return [PIDX[(pi[a], pi[b])] for (a, b) in PAIRS]


def canon(col):
    best = None
    for pi in itertools.permutations(range(4)):
        act = perm_on_pairs(pi)
        new = [0] * 6
        for k in range(6):
            new[act[k]] = col[k]
        t = tuple(new)
        if best is None or t < best:
            best = t
    return best


def node_triads(col):
    return [tuple(sorted(col[PIDX[(x, y)]] for y in range(4) if y != x)) for x in range(4)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("group")
    ap.add_argument("--noT", action="store_true")
    ap.add_argument("--signedE", action="store_true", help="use E = eps/<T,T> instead of 1/<T,T>")
    ap.add_argument("--flipt", default=None, help="comma list of labels whose t is negated (negative control)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    t0 = time.time()
    D = RepGData(a.group)
    m = D.m
    lines = []

    def say(s):
        print(s, flush=True)
        lines.append(s)
    say("Rep(%s): labels %s, dims %s, t = %s, |G| = %d" % (a.group, D.labels, D.dims, D.t, len(D.elems)))
    say("admissible triads: %s" % sorted(D.T))
    t = list(D.t)
    if a.flipt:
        for x in a.flipt.split(","):
            t[int(x)] = -t[int(x)]
        say("NEGATIVE CONTROL: t replaced by %s" % t)
    # vertex weights on canonical colourings, with an S4-invariance check on every colouring
    Vc = {}
    for col in itertools.product(range(m), repeat=6):
        c = canon(col)
        if c == col:
            Vc[c] = D.tet(col)
    nonzero = {c: v for c, v in Vc.items() if v}
    say("vertex classes: %d, non-zero: %d" % (len(Vc), len(nonzero)))
    bad = 0
    for col in itertools.product(range(m), repeat=6):
        if any(x not in range(m) for x in col):
            continue
        c = canon(col)
        if Vc[c] and col != c:
            # S4-invariance: evaluate directly
            if D.tet(col) != Vc[c]:
                bad += 1
    say("S4-invariance of the tetrahedral evaluation: %d violations" % bad)
    assert bad == 0
    theta = {}
    for tr in D.T:
        th = D.theta(*tr)
        theta[tr] = th
    E = {}
    for tr in itertools.combinations_with_replacement(range(m), 3):
        if tr in theta:
            E[tr] = (Fraction(D.eps(*tr)) if a.signedE else Fraction(1)) / theta[tr]
        else:
            E[tr] = Fraction(0)
    w = [Fraction(d) for d in D.dims]

    Vall = {col: Vc[canon(col)] for col in itertools.product(range(m), repeat=6)}

    def V(col):
        return Vall[tuple(col)]
    from round25_statesum_core import Labels
    from round25_statesum_equations import lhs_vertex, rhs_U, rhs_T1, rhs_Lt
    lab = Labels(m, with_E=True)
    vals = {}
    for k, orb in enumerate(lab.orbits):
        vals[k] = V(orb)
    for i in range(m):
        vals[lab.W(i)] = w[i]
        vals[lab.T(i)] = Fraction(t[i])
    for tr in lab.triples:
        vals[lab.E(*tr)] = E[tr]

    def ev(terms):
        tot = Fraction(0)
        for c, vs in terms:
            x = Fraction(c)
            for v in vs:
                x *= vals[v]
                if not x:
                    break
            tot += x
        return tot
    res = {}
    for kind, fn in (("U", rhs_U), ("T1", rhs_T1), ("Lt", rhs_Lt)):
        n = nbad = 0
        for six in itertools.product(range(m), repeat=6):
            n += 1
            if ev(lhs_vertex(lab, *six)) != ev(fn(lab, *six)):
                nbad += 1
        res[kind] = (n, nbad)
        say("template %s: %d equations, %d violated" % (kind, n, nbad))
    if not a.noT:
        # T template written out (cf. round27_nullsector_verp.check_T_fast), exact rationals
        n = nbad = 0
        rng = range(m)

        def Vt(*c):
            return V(c)
        for j0, j1, j2 in itertools.product(rng, repeat=3):
            Ej = E[tuple(sorted((j0, j1, j2)))]
            for u01, u02, u12 in itertools.product(rng, repeat=3):
                Vu = Vt(j0, j1, j2, u01, u02, u12)
                for w01, w02, w12 in itertools.product(rng, repeat=3):
                    n += 1
                    lhs = Vu * Vt(j0, j1, j2, w01, w02, w12) * Ej if Vu else Fraction(0)
                    rhs = Fraction(0)
                    for J in rng:
                        x = Vt(j0, u01, u02, w01, w02, J)
                        if not x:
                            continue
                        y = Vt(j1, u12, u01, w12, w01, J)
                        if not y:
                            continue
                        z = Vt(j2, u02, u12, w02, w12, J)
                        if not z:
                            continue
                        rhs += w[J] * x * y * z * E[tuple(sorted((J, u12, w12)))] * E[tuple(sorted((J, u02, w02)))] * \
                            E[tuple(sorted((J, u01, w01)))]
                    if lhs != rhs:
                        nbad += 1
        res["T"] = (n, nbad)
        say("template T (written out; spot-checked against round25 lhs_T/rhs_T): %d equations, %d violated" % (n, nbad))
    # bubble weights B(tau) = sum w w w V^2 E-factors (round-26 nogo Lemma 1.2 with edge weights)
    bub = {}
    for tr in D.T:
        aa, bb, cc = tr
        tot = Fraction(0)
        for x, y, z in itertools.product(range(m), repeat=3):
            v = V((aa, bb, cc, x, y, z))
            if v:
                tot += w[x] * w[y] * w[z] * v * v * E[tr] * E[tuple(sorted((aa, x, y)))] * \
                    E[tuple(sorted((bb, x, z)))] * E[tuple(sorted((cc, y, z)))]
        bub[tr] = tot
    say("bubble weights B(tau) on admissible triads: %s" % sorted(set(str(v) for v in bub.values())))
    selfodd = [c for c, v in nonzero.items() if any(x == y == z and t[x] == -1 for (x, y, z) in node_triads(c))]
    say("non-zero vertex classes with a self-odd node triad (a,a,a), t(a) = -1: %d  e.g. %s" % (
        len(selfodd), [(c, str(nonzero[c])) for c in selfodd[:6]]))
    say("theta: %s" % {str(k): str(v) for k, v in theta.items()})
    say("seconds: %.1f" % (time.time() - t0))
    if a.out:
        with open(a.out, "w") as fh:
            fh.write("\n".join(lines) + "\n")
            fh.write("V (canonical colourings, PAIRS order 01,02,03,12,13,23; labels %s):\n" % D.labels)
            for c, v in sorted(nonzero.items()):
                fh.write("  %s %s\n" % ("".join(map(str, c)), v))


if __name__ == "__main__":
    main()
