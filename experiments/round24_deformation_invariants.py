#!/usr/bin/env python3
"""Round 24, track `deformation`: candidate invariants of presentations under
Andrews-Curtis (AC), Q* and Q** moves, together with the free-product and
substitution constructions.

Words in the free group F(x_1..x_n) are tuples of nonzero ints: +i is x_i and
-i is x_i^{-1} (1-based).  A presentation is a pair (n, rels).

Invariants implemented (see research/round-24-deformation.md):
  H  hom_count(P, G)          number of homomorphisms pi_1(P) -> G
                              (the cocommutative Hopf contraction for k[G]).
  T  twisted_torsion_sum(P,G) sum over rho in Hom(pi_1(P), G) of
                              det(rho_V(Fox Jacobian)), for G a matrix group
                              given in its representation V (the cocommutative
                              super Hopf contraction for k[G] x| Lambda(V)).
  K  ordered_dual_count(P,G,orders)  the non-cocommutative k^G contraction
                              with a chosen order of the occurrences of each
                              generator (reading order by default), and
     averaged_dual_count(P,G) its average over all orders (exact Fraction).
  W  fox_matrix_Z2(P, images) Fox matrix over Z[Z^2] (Laurent polynomials),
                              used for Barmak's fixed-rank torsion check.

Everything is exact (Python integers, Fractions, or arithmetic mod p).
"""
from __future__ import annotations

import itertools
import json
import random
import sys
from fractions import Fraction
from math import factorial

# ---------------------------------------------------------------- words


def reduce_word(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def inv(w):
    return tuple(-a for a in reversed(w))


def mul(*ws):
    out = []
    for w in ws:
        out.extend(w)
    return reduce_word(out)


def parse(s, letters="xyzuvw"):
    """'xxxYYYY' -> (1,1,1,-2,-2,-2,-2); capitals are inverses."""
    out = []
    for ch in s:
        lo = ch.lower()
        i = letters.index(lo) + 1
        out.append(i if ch == lo else -i)
    return reduce_word(out)


def show(w, letters="xyzuvwabcdefgh"):
    return "".join(letters[abs(a) - 1] if a > 0 else letters[abs(a) - 1].upper() for a in w) or "1"


def substitute(w, images):
    """Apply the homomorphism x_i -> images[i-1] to the word w."""
    out = []
    for a in w:
        img = images[abs(a) - 1]
        out.extend(img if a > 0 else inv(img))
    return reduce_word(out)


# ---------------------------------------------------------------- presentations

def pres(n, rels):
    return (n, tuple(reduce_word(r) for r in rels))


AK2 = pres(2, [parse("xxYYY"), parse("xyxYXY")])
AK3 = pres(2, [parse("xxxYYYY"), parse("xyxYXY")])
TRIV2 = pres(2, [parse("x"), parse("y")])
# Barmak's pair (arXiv:1806.11493): presentations of Z^2.
BARMAK_P = pres(2, [parse("xyXY"), ()])


def _comm(u, v):
    return mul(u, v, inv(u), inv(v))


_x, _y = (1,), (2,)
_d = _comm(_x, inv(_y))                       # [x, y^-1]
_r1 = mul(_comm(_x, _d), _comm(_x, _d), _y, _comm(inv(_y), _x), inv(_y))
_r2 = _comm(_x, _comm(_comm(inv(_y), _x), _x))
BARMAK_Q = pres(2, [_r1, _r2])

# Balanced presentations of nontrivial groups used as the fixed factor Q.
Q_CYC3 = pres(1, [parse("xxx")])                      # Z/3
Q_CYC5 = pres(1, [parse("xxxxx")])                    # Z/5
Q_Q8 = pres(2, [parse("xyxY"), parse("yxyX")])        # quaternion group Q8
Q_2T = pres(2, [parse("xyxyXXX"), parse("xxxYYY")])   # binary tetrahedral <x,y | (xy)^2=x^3=y^3> = SL(2,3)
Q_2I = pres(2, [parse("xyxyXXX"), parse("xxxYYYYY")])  # binary icosahedral <x,y | (xy)^2=x^3=y^5> = SL(2,5)
Q_B3X3 = pres(2, [parse("xyxYXY"), parse("xxxYYY")])   # <x,y | xyx=yxy, x^3=y^3>, infinite, H_1 = Z
Q_TORUS = pres(2, [parse("xyXY"), ()])                # Z^2 with a trivial relator (Barmak's P)


def free_product(P, Q):
    """P * Q: generators of P first, then those of Q (shifted)."""
    n, rp = P
    m, rq = Q
    shifted = tuple(tuple(a + n if a > 0 else a - n for a in r) for r in rq)
    return (n + m, rp + shifted)


def substitution(Q, Pk, psi):
    """<x | s, psi(r_1), ..., psi(r_k)> for Q = <x | s>, Pk = <y | r>, psi: y_i -> word in x."""
    n, s = Q
    k, r = Pk
    assert len(psi) == k
    return (n, s + tuple(substitute(rr, psi) for rr in r))


# ---------------------------------------------------------------- moves

def mv_invert(P, j):
    n, R = P
    R = list(R)
    R[j] = inv(R[j])
    return (n, tuple(R))


def mv_multiply(P, j, l, w=(), eps=1):
    """r_j -> r_j * w * r_l^eps * w^-1  (j != l)."""
    n, R = P
    assert j != l
    R = list(R)
    rl = R[l] if eps == 1 else inv(R[l])
    R[j] = mul(R[j], w, rl, inv(w))
    return (n, tuple(R))


def mv_conjugate(P, j, g):
    n, R = P
    R = list(R)
    R[j] = mul(g, R[j], inv(g))
    return (n, tuple(R))


def mv_nielsen(P, i, k, kind):
    """Automorphism of F applied to all relators.
    kind 'r': x_i -> x_i x_k ; 'l': x_i -> x_k x_i ; 'i': x_i -> x_i^-1 ; 's': swap x_i, x_k."""
    n, R = P
    images = [(t,) for t in range(1, n + 1)]
    if kind == "r":
        images[i - 1] = (i, k)
    elif kind == "l":
        images[i - 1] = (k, i)
    elif kind == "i":
        images[i - 1] = (-i,)
    elif kind == "s":
        images[i - 1], images[k - 1] = (k,), (i,)
    return (n, tuple(substitute(r, images) for r in R))


def mv_perm_rels(P, perm):
    n, R = P
    return (n, tuple(R[p] for p in perm))


def mv_stabilize(P):
    n, R = P
    return (n + 1, R + ((n + 1,),))


def random_word(n, length, rng):
    w = []
    while len(w) < length:
        a = rng.choice([t for t in range(1, n + 1)] + [-t for t in range(1, n + 1)])
        if w and w[-1] == -a:
            continue
        w.append(a)
    return tuple(w)


def random_move(P, rng, kinds=("inv", "mul", "conj", "niel", "perm", "stab"), wlen=2):
    """Return (kind, description, new presentation)."""
    n, R = P
    m = len(R)
    kind = rng.choice([k for k in kinds if not (k == "mul" and m < 2)])
    if kind == "inv":
        j = rng.randrange(m)
        return kind, f"invert r{j}", mv_invert(P, j)
    if kind == "mul":
        j, l = rng.sample(range(m), 2)
        w = random_word(n, rng.randint(0, wlen), rng)
        eps = rng.choice([1, -1])
        return kind, f"r{j} *= {show(w)} r{l}^{eps} {show(inv(w))}", mv_multiply(P, j, l, w, eps)
    if kind == "conj":
        j = rng.randrange(m)
        g = random_word(n, rng.randint(1, wlen), rng)
        return kind, f"conj r{j} by {show(g)}", mv_conjugate(P, j, g)
    if kind == "niel":
        if n == 1:
            return kind, "x1 -> x1^-1", mv_nielsen(P, 1, 1, "i")
        i, k = rng.sample(range(1, n + 1), 2)
        t = rng.choice("rlis")
        return kind, f"nielsen {t} x{i},x{k}", mv_nielsen(P, i, k, t)
    if kind == "perm":
        perm = list(range(m))
        rng.shuffle(perm)
        return kind, f"perm rels {perm}", mv_perm_rels(P, perm)
    if kind == "stab":
        return kind, "stabilize", mv_stabilize(P)
    raise ValueError(kind)


# ---------------------------------------------------------------- matrix groups

class MatGroup:
    """Finite group of d x d matrices over Z (mod=None) or Z/p (mod=p)."""

    def __init__(self, name, gens, mod=None):
        self.name = name
        self.mod = mod
        self.d = len(gens[0])
        self.gens = [self._norm(g) for g in gens]
        self.identity = self._norm([[1 if i == j else 0 for j in range(self.d)] for i in range(self.d)])
        self.elements = self._closure()
        self.index = {g: i for i, g in enumerate(self.elements)}
        self.inverse = {}
        for g in self.elements:
            for h in self.elements:
                if self.mul(g, h) == self.identity:
                    self.inverse[g] = h
                    break

    def _norm(self, M):
        if self.mod is None:
            return tuple(tuple(int(v) for v in row) for row in M)
        return tuple(tuple(int(v) % self.mod for v in row) for row in M)

    def mul(self, A, B):
        d = self.d
        C = [[sum(A[i][k] * B[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
        return self._norm(C)

    def _closure(self):
        elems = [self.identity]
        seen = {self.identity}
        frontier = [self.identity]
        while frontier:
            nxt = []
            for g in frontier:
                for s in self.gens:
                    h = self.mul(g, s)
                    if h not in seen:
                        seen.add(h)
                        elems.append(h)
                        nxt.append(h)
            frontier = nxt
            if len(elems) > 100000:
                raise RuntimeError("group too large")
        return elems

    def eval_word(self, w, images):
        g = self.identity
        for a in w:
            h = images[abs(a) - 1]
            g = self.mul(g, h if a > 0 else self.inverse[h])
        return g


def _block_diag(A, B):
    d1, d2 = len(A), len(B)
    M = [[0] * (d1 + d2) for _ in range(d1 + d2)]
    for i in range(d1):
        for j in range(d1):
            M[i][j] = A[i][j]
    for i in range(d2):
        for j in range(d2):
            M[d1 + i][d1 + j] = B[i][j]
    return M


def group_S3_std2():
    """S3 in V = std (+) std over Z: dim 4, det 1."""
    a = [[0, -1], [1, -1]]
    b = [[0, 1], [1, 0]]
    return MatGroup("S3 on std+std (Z)", [_block_diag(a, a), _block_diag(b, b)])


def group_SL2(p):
    """SL(2,p) in its natural 2-dim representation over F_p (det 1, dim 2)."""
    return MatGroup(f"SL(2,{p}) natural (F_{p})", [[[1, 1], [0, 1]], [[0, -1], [1, 0]]], mod=p)


def group_A5_perm():
    """A5 as 5x5 permutation matrices over Z (used for Hom counts only)."""
    def pm(perm):
        M = [[0] * 5 for _ in range(5)]
        for i, j in enumerate(perm):
            M[j][i] = 1
        return M
    return MatGroup("A5 (perm matrices)", [pm([1, 2, 0, 3, 4]), pm([0, 1, 3, 4, 2]), pm([1, 2, 3, 4, 0])])


# ---------------------------------------------------------------- invariant H: Hom counts

def homs(P, G):
    """Enumerate homomorphisms F(x_1..x_n) -> G killing all relators, by backtracking:
    a relator is checked as soon as all generators occurring in it are assigned."""
    n, R = P
    need = []
    for r in R:
        need.append(max((abs(a) for a in r), default=0))
    by_level = {}
    for r, lv in zip(R, need):
        by_level.setdefault(lv, []).append(r)
    trivial_fail = any(lv == 0 and len(r) > 0 for r, lv in zip(R, need))
    if trivial_fail:
        return
    images = [None] * n

    def rec(i):
        if i == n:
            yield tuple(images)
            return
        for g in G.elements:
            images[i] = g
            ok = True
            for r in by_level.get(i + 1, []):
                if G.eval_word(r, images) != G.identity:
                    ok = False
                    break
            if ok:
                yield from rec(i + 1)
        images[i] = None

    yield from rec(0)


def hom_count(P, G):
    return sum(1 for _ in homs(P, G))


# ---------------------------------------------------------------- invariant T: twisted torsion sums

def fox_rho(w, i, images, G):
    """rho_V(d w / d x_i) as a d x d matrix (list of lists of ints, reduced mod p if needed)."""
    d = G.d
    acc = [[0] * d for _ in range(d)]
    prefix = G.identity
    for a in w:
        h = images[abs(a) - 1]
        if a == i:
            for r in range(d):
                for c in range(d):
                    acc[r][c] += prefix[r][c]
            prefix = G.mul(prefix, h)
        elif a == -i:
            prefix = G.mul(prefix, G.inverse[h])
            for r in range(d):
                for c in range(d):
                    acc[r][c] -= prefix[r][c]
        else:
            prefix = G.mul(prefix, h if a > 0 else G.inverse[h])
    if G.mod is not None:
        acc = [[v % G.mod for v in row] for row in acc]
    return acc


def det_int(M):
    """Exact determinant of an integer matrix (Bareiss)."""
    M = [row[:] for row in M]
    n = len(M)
    if n == 0:
        return 1
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if M[r][k] != 0), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def det_mod(M, p):
    M = [[v % p for v in row] for row in M]
    n = len(M)
    det = 1
    for k in range(n):
        piv = next((r for r in range(k, n) if M[r][k] % p), None)
        if piv is None:
            return 0
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
            det = -det
        det = det * M[k][k] % p
        invp = pow(M[k][k], p - 2, p)
        for r in range(k + 1, n):
            f = M[r][k] * invp % p
            if f:
                for c in range(k, n):
                    M[r][c] = (M[r][c] - f * M[k][c]) % p
    return det % p


def twisted_matrix(P, images, G):
    n, R = P
    d = G.d
    m = len(R)
    big = [[0] * (n * d) for _ in range(m * d)]
    for j, r in enumerate(R):
        for i in range(1, n + 1):
            blk = fox_rho(r, i, images, G)
            for a in range(d):
                for b in range(d):
                    big[j * d + a][(i - 1) * d + b] = blk[a][b]
    return big


def twisted_torsion_sum(P, G):
    """Sum over rho in Hom(pi_1 P, G) of det(rho_V(J)); requires a balanced presentation."""
    n, R = P
    assert len(R) == n, "balanced presentations only"
    total = 0
    for images in homs(P, G):
        M = twisted_matrix(P, images, G)
        if G.mod is None:
            total += det_int(M)
        else:
            total = (total + det_mod(M, G.mod)) % G.mod
    return total


# ---------------------------------------------------------------- invariant K: ordered k^G contraction

def occurrences(P):
    """For each generator i: list of (relator index, sign) in reading order."""
    n, R = P
    occ = {i: [] for i in range(1, n + 1)}
    for j, r in enumerate(R):
        for a in r:
            occ[abs(a)].append((j, 1 if a > 0 else -1))
    return occ


def ordered_dual_count(P, G, orders=None):
    """#{h in G^m : for every generator i, the ordered product over its occurrences o
    (in the given order) of h_{rel(o)}^{sign(o)} is the identity}.  orders[i] is a
    permutation of range(len(occ[i])); None means reading order."""
    n, R = P
    m = len(R)
    occ = occurrences(P)
    seqs = {}
    for i in range(1, n + 1):
        lst = occ[i]
        if orders is not None and i in orders:
            lst = [lst[t] for t in orders[i]]
        seqs[i] = lst
    count = 0
    for hs in itertools.product(G.elements, repeat=m):
        ok = True
        for i in range(1, n + 1):
            g = G.identity
            for (j, s) in seqs[i]:
                h = hs[j]
                g = G.mul(g, h if s > 0 else G.inverse[h])
            if g != G.identity:
                ok = False
                break
        if ok:
            count += 1
    return count


def _orderings_with_product_identity(multiset, G):
    """Number of distinct orderings (as sequences of the labelled multiset elements,
    i.e. all k! permutations of the k occurrences) whose product is the identity."""
    # DP over sub-multisets: state = tuple of remaining counts, value = dict product -> count
    keys = list(multiset.keys())
    counts = tuple(multiset[k] for k in keys)
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def ways(rem):
        # returns dict: product of a sequence using exactly the elements 'used' = counts - rem
        if all(c == 0 for c in rem):
            return {G.identity: 1}
        res = {}
        for t, c in enumerate(rem):
            if c == 0:
                continue
            nrem = rem[:t] + (c - 1,) + rem[t + 1:]
            for prod, num in ways(nrem).items():
                # prod is the product of the first (len - remaining) elements ... we build right to left
                newp = G.mul(keys[t], prod)
                res[newp] = res.get(newp, 0) + num * c
        return res

    return ways(counts).get(G.identity, 0)


def averaged_dual_count(P, G):
    """Average of ordered_dual_count over all orders of the occurrences of every generator
    (exact Fraction).  Feasible for small occurrence numbers."""
    n, R = P
    m = len(R)
    occ = occurrences(P)
    total = Fraction(0)
    for hs in itertools.product(G.elements, repeat=m):
        weight = Fraction(1)
        for i in range(1, n + 1):
            ms = {}
            for (j, s) in occ[i]:
                e = hs[j] if s > 0 else G.inverse[hs[j]]
                ms[e] = ms.get(e, 0) + 1
            k = len(occ[i])
            good = _orderings_with_product_identity(ms, G)
            weight *= Fraction(good, factorial(k))
            if weight == 0:
                break
        total += weight
    return total


# ---------------------------------------------------------------- W: Fox matrices over Z[Z^2]

def lp_add(a, b, s=1):
    c = dict(a)
    for k, v in b.items():
        c[k] = c.get(k, 0) + s * v
        if c[k] == 0:
            del c[k]
    return c


def lp_mono(e):
    return {e: 1}


def fox_Z2(w, i, images):
    """d w / d x_i mapped to Z[X^+-1, Y^+-1]; images[i] = exponent vector of x_i in Z^2."""
    acc = {}
    pos = (0, 0)
    for a in w:
        e = images[abs(a) - 1]
        if a == i:
            acc = lp_add(acc, lp_mono(pos))
            pos = (pos[0] + e[0], pos[1] + e[1])
        elif a == -i:
            pos = (pos[0] - e[0], pos[1] - e[1])
            acc = lp_add(acc, lp_mono(pos), -1)
        else:
            s = 1 if a > 0 else -1
            pos = (pos[0] + s * e[0], pos[1] + s * e[1])
    return acc


def fox_matrix_Z2(P, images):
    n, R = P
    return [[fox_Z2(r, i, images) for i in range(1, n + 1)] for r in R]


def winding_invariant(w):
    """Barmak's winding invariant of w in [F2,F2]: the Laurent polynomial
    sum a_ij X^i Y^j of winding numbers around (i+1/2, j+1/2).  Computed as
    P_w = (d w/d y)|_{rho} * ... via the identity d w/dx = P_w (1 - Y) (Fox)."""
    # For w in [F2,F2] mapped to Z^2: dw/dx = (1 - Y) P_w and dw/dy = (X - 1) P_w.
    dx = fox_Z2(w, 1, [(1, 0), (0, 1)])
    # divide dx by (1 - Y): solve P with P - Y P = dx, P has finite support
    P = {}
    rem = dict(dx)
    # process monomials in order of increasing Y exponent for fixed X exponent
    while rem:
        k = min(rem, key=lambda t: (t[1], t[0]))
        c = rem[k]
        P[k] = P.get(k, 0) + c
        rem = lp_add(rem, {k: c, (k[0], k[1] + 1): -c}, -1)
        if len(P) > 10000:
            raise RuntimeError("division did not terminate")
    return {k: v for k, v in P.items() if v != 0}


def lp_show(a):
    if not a:
        return "0"
    terms = []
    for (i, j), c in sorted(a.items()):
        mon = ""
        if i:
            mon += f"X^{i}" if i != 1 else "X"
        if j:
            mon += f"Y^{j}" if j != 1 else "Y"
        terms.append(f"{c}{'*' + mon if mon else ''}")
    return " + ".join(terms)


# ---------------------------------------------------------------- experiments

def invariance_test(name, P0, invariants, rng, steps=12, trials=10, kinds=None, maxlen=40):
    """Apply random move sequences and compare invariant values with the start."""
    kinds = kinds or ("inv", "mul", "conj", "niel", "perm", "stab")
    base = {k: f(P0) for k, f in invariants.items()}
    per_kind = {k: {"applied": 0, "violations": {inv_name: 0 for inv_name in invariants},
                    "not_evaluated": {inv_name: 0 for inv_name in invariants}} for k in kinds}
    examples = []
    for t in range(trials):
        P = P0
        for s in range(steps):
            for _attempt in range(20):
                kind, desc, Q = random_move(P, rng, kinds=kinds)
                if sum(len(r) for r in Q[1]) <= maxlen and Q[0] <= P0[0] + 1:
                    break
            prev_vals = cur_vals if s > 0 else {k: f(P) for k, f in invariants.items()}
            P = Q
            vals = {k: f(P) for k, f in invariants.items()}
            cur_vals = vals
            per_kind[kind]["applied"] += 1
            for k in invariants:
                if vals[k] is None or prev_vals[k] is None:
                    # value not computed (e.g. K_avg skipped when a generator occurs > 9 times)
                    per_kind[kind]["not_evaluated"][k] += 1
                    continue
                if vals[k] != prev_vals[k]:
                    per_kind[kind]["violations"][k] += 1
                    if len(examples) < 6:
                        examples.append({"invariant": k, "move": desc, "before": prev_vals[k], "after": vals[k],
                                         "presentation_after": [P[0], [show(r) for r in P[1]]]})
    return {"start": name, "base_values": {k: str(v) for k, v in base.items()}, "per_move_kind": per_kind,
            "violation_examples": [{kk: (str(vv) if kk in ("before", "after") else vv) for kk, vv in e.items()} for e in examples]}


def main(argv):
    out_path = argv[1] if len(argv) > 1 else None
    rng = random.Random(20261212)
    results = {"description": "Round 24 deformation track: candidate invariants and move tests",
               "seed": 20261212}

    S3 = group_S3_std2()
    SL23 = group_SL2(3)
    SL25 = group_SL2(5)
    A5 = group_A5_perm()
    results["groups"] = {G.name: len(G.elements) for G in (S3, SL23, SL25, A5)}
    assert len(S3.elements) == 6 and len(SL23.elements) == 24 and len(SL25.elements) == 120 and len(A5.elements) == 60

    # ---- 1. values on the frontier and controls
    named = {"trivial <x,y|x,y>": TRIV2, "AK(2)": AK2, "AK(3)": AK3,
             "Q8 <x,y|xyxY,yxyX>": Q_Q8, "2T=SL(2,3) <x,y|(xy)^2=x^3=y^3>": Q_2T,
             "2I=SL(2,5) <x,y|(xy)^2=x^3=y^5>": Q_2I, "B3/<x^3=y^3> (H_1=Z)": Q_B3X3,
             "Z/3 <x|x^3>": Q_CYC3, "Z/5 <x|x^5>": Q_CYC5}
    vals = {}
    for nm, P in named.items():
        row = {}
        for G in (S3, SL23, SL25, A5):
            row[f"H[{G.name}]"] = hom_count(P, G)
        for G in (S3, SL23, SL25):
            row[f"T[{G.name}]"] = twisted_torsion_sum(P, G)
        vals[nm] = row
    results["values"] = vals

    # ---- 2. free products Q*P versus Q*std
    fp = {}
    for qn, Q in {"Z/3": Q_CYC3, "Z/5": Q_CYC5, "Q8": Q_Q8, "2T": Q_2T}.items():
        for pn, P in {"AK(3)": AK3, "AK(2)": AK2, "std": TRIV2}.items():
            X = free_product(Q, P)
            row = {}
            for G in (S3, SL23):
                row[f"H[{G.name}]"] = hom_count(X, G)
                row[f"T[{G.name}]"] = twisted_torsion_sum(X, G)
            fp[f"{qn} * {pn}"] = row
    results["free_products"] = fp

    # ---- 3. substitution pairs K_psi(P) = <a,b | psi(r_1), psi(r_2)> versus K_psi(std) = <a,b | w_1, w_2>,
    # psi(y_i) = w_i, where <a,b | w_1, w_2> is a balanced presentation of a nontrivial group.
    # If AK(3) is (stably) AC-trivial these pairs are (stably) AC-equivalent; they are always simple
    # homotopy equivalent (research/round-24-deformation.md, Proposition 3).
    sub = {}
    psis = {"Q8: w=(abaB, babA)": (parse("abaB", "ab"), parse("babA", "ab")),
            "2T: w=(ababAAA, aaaBBB)": (parse("ababAAA", "ab"), parse("aaaBBB", "ab")),
            "2I: w=(ababAAA, aaaBBBBB)": (parse("ababAAA", "ab"), parse("aaaBBBBB", "ab")),
            "Z/3: w=(aab, bab)": (parse("aab", "ab"), parse("bab", "ab")),
            "1: w=(abABa, b)": (parse("abABa", "ab"), parse("b", "ab"))}
    for psn, psi in psis.items():
        for pn, P in {"AK(3)": AK3, "AK(2)": AK2, "std": TRIV2}.items():
            X = substitution((2, ()), P, psi)
            row = {"relator_lengths": [len(r) for r in X[1]]}
            for G in (S3, SL23, SL25, A5):
                row[f"H[{G.name}]"] = hom_count(X, G)
            for G in (S3, SL23, SL25):
                row[f"T[{G.name}]"] = twisted_torsion_sum(X, G)
            sub[f"{psn} | P={pn}"] = row
    results["substitutions"] = sub

    # ---- 4. move-by-move invariance tests
    tests = []
    inv_HT = {"H_S3": lambda P: hom_count(P, S3), "T_S3": lambda P: twisted_torsion_sum(P, S3) if len(P[1]) == P[0] else None,
              "H_SL23": lambda P: hom_count(P, SL23), "T_SL23": lambda P: twisted_torsion_sum(P, SL23) if len(P[1]) == P[0] else None}
    for nm, P in {"Q8": Q_Q8, "2T": Q_2T, "AK(2)": AK2, "Z/5": Q_CYC5, "B3/<x^3=y^3>": Q_B3X3}.items():
        tests.append(invariance_test(nm, P, inv_HT, rng, steps=10, trials=6, maxlen=30))
    # random balanced presentations of rank 2 (any group)
    for t in range(4):
        P = pres(2, [random_word(2, rng.randint(3, 6), rng), random_word(2, rng.randint(3, 6), rng)])
        tests.append(invariance_test("random " + ",".join(show(r) for r in P[1]), P, inv_HT, rng, steps=8, trials=4, maxlen=26))
    results["invariance_tests_H_T"] = tests

    # ordered dual count: reading order is a function of the exponent-sum matrix only; random orders are not invariant
    S3p = MatGroup("S3 (2x2 integer)", [[[0, -1], [1, -1]], [[0, 1], [1, 0]]])

    def K_read(P):
        return ordered_dual_count(P, S3p)

    def K_avg(P):
        occ = occurrences(P)
        if max((len(v) for v in occ.values()), default=0) > 9:
            return None
        return averaged_dual_count(P, S3p)

    ktests = []
    for nm, P in {"Q8": Q_Q8, "AK(2)": AK2, "Z/3": Q_CYC3}.items():
        ktests.append(invariance_test(nm, P, {"K_read_S3": K_read, "K_avg_S3": K_avg}, rng, steps=6, trials=6,
                                      kinds=("inv", "mul", "conj", "niel", "perm"), maxlen=16))
    results["invariance_tests_K"] = ktests
    # explicit order dependence on AK(3)
    occ3 = occurrences(AK3)
    order_vals = {}
    rng2 = random.Random(7)
    for t in range(8):
        orders = {}
        for i, lst in occ3.items():
            perm = list(range(len(lst)))
            rng2.shuffle(perm)
            orders[i] = perm
        order_vals[f"random order {t}"] = ordered_dual_count(AK3, S3p, orders)
    order_vals["reading order"] = ordered_dual_count(AK3, S3p)
    results["K_on_AK3_by_order"] = order_vals
    results["K_avg_on"] = {nm: str(averaged_dual_count(P, S3p)) for nm, P in {"trivial": TRIV2, "AK(2)": AK2, "AK(3)": AK3, "Q8": Q_Q8}.items()}

    # ---- 5. Barmak calibration and the fixed-rank torsion of free products
    bq = {}
    bq["winding r1"] = lp_show(winding_invariant(BARMAK_Q[1][0]))
    bq["winding r2"] = lp_show(winding_invariant(BARMAK_Q[1][1]))
    bq["expected (Barmak)"] = "Pr1 = 1 - 2(X-1)Y^-1 = 1 + 2Y^-1 - 2XY^-1 ; Pr2 = -(X-1)^2 Y^-1 = -Y^-1 + 2XY^-1 - X^2Y^-1"
    imgs = [(1, 0), (0, 1)]
    bq["Fox(Barmak Q)"] = [[lp_show(e) for e in row] for row in fox_matrix_Z2(BARMAK_Q, imgs)]
    # torus * AK(3) and torus * std, with y-generators mapped to 0 in Z^2
    for pn, P in {"AK(3)": AK3, "std": TRIV2}.items():
        X = free_product(Q_TORUS, P)
        bq[f"Fox(torus * {pn})"] = [[lp_show(e) for e in row] for row in fox_matrix_Z2(X, [(1, 0), (0, 1), (0, 0), (0, 0)])]
    results["barmak_and_fixed_rank"] = bq

    js = json.dumps(results, indent=1, default=str)
    if out_path:
        with open(out_path, "w") as fh:
            fh.write(js + "\n")
    print(js)


if __name__ == "__main__":
    main(sys.argv)
