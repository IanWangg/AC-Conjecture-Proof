#!/usr/bin/env python3
"""Round 41 `stable` (research/round-41-stable.md, section 2): an invariant of Gamma(P) beyond finite-quotient counts,
the Alexander polynomial of the orientation double cover pi_1(P~) = ker(w: Gamma -> Z/2).

Gamma = < x_1..x_g | U_j (untwisted cell words), W_i^2 (twisted cell words) > (round-35-stable Lemma 1.1).
  1. Tietze eliminations of generators occurring once in an untwisted relator (as the E move of the Round 38 prover).
  2. w: the homomorphism Gamma -> Z/2 with w(U_j) = 0 and w(W_i) = 1 for every twisted cell (for contractible P the
     exponent matrix is unimodular, so w exists and is unique; it is the orientation character, ker w = pi_1(P~)).
  3. Reidemeister-Schreier for K = ker w with transversal {1, s}, s a generator with w(s) = 1.
  4. H_1(K): rank and torsion (Smith form); if the free rank is 1, phi: K -> Z = <t> is the primitive integer vector
     orthogonal to the relation matrix, and the Alexander matrix (Fox derivatives of the relators of K, mapped by phi)
     gives Delta_1 = gcd of its (n-1)x(n-1) minors (n = number of generators of K), normalised in Z[t] with positive
     leading coefficient and t-adic valuation 0.  Delta_1 is an invariant of the group K (first elementary ideal), so
     of Gamma with its orientation character; it is 1 for Gamma = Z/2 * Z/2 (K = Z).

  python3 -B round41_stable_alexander.py core      # the R107 and C4 cores of round-40-stable section 5, D_inf control
  python3 -B round41_stable_alexander.py lt FILE [--max N]   # classes "tw V code" with tw = 2 (presentation from
                                                             # round38_stable_freeproof.presentation)
  python3 -B round41_stable_alexander.py controls  # (knot group) x Z/2 with w on the Z/2 factor, so ker w = knot group:
                                                   # trefoil (t^2 - t + 1) and figure-eight (t^2 - 3t + 1), two
                                                   # generator orders each
"""
import itertools
import os
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
t = sp.symbols('t')


def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x:
            o.pop()
        else:
            o.append(x)
    return o


def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == -w[-1]:
        w = w[1:-1]
    return w


def tietze(g, U, W):
    """eliminate generators occurring exactly once in some untwisted relator; returns (alive, U, W)."""
    U = [cred(u) for u in U]
    W = [cred(w) for w in W]
    alive = set(range(1, g + 1))
    while True:
        U = [u for u in U if u]
        best = None
        for i, u in enumerate(U):
            cnt = {}
            for x in u:
                cnt[abs(x)] = cnt.get(abs(x), 0) + 1
            for x, c in cnt.items():
                if c == 1 and (best is None or len(u) < len(U[best[0]])):
                    best = (i, x)
        if best is None:
            return sorted(alive), U, W
        i, x = best
        u = U.pop(i)
        p = [j for j, y in enumerate(u) if abs(y) == x][0]
        rot = u[p:] + u[:p]
        e, rest = (1 if rot[0] > 0 else -1), rot[1:]
        val = [-y for y in reversed(rest)] if e == 1 else rest
        vinv = [-y for y in reversed(val)]

        def sub(s):
            o = []
            for y in s:
                o.extend(val if y == x else vinv if y == -x else [y])
            return cred(o)
        U = [sub(s) for s in U]
        W = [sub(s) for s in W]
        alive.discard(x)


def solve_w(gens, U, W):
    """w in (Z/2)^gens with w(U_j) = 0, w(W_i) = 1 (Gaussian elimination mod 2); unique for contractible P."""
    idx = {x: i for i, x in enumerate(gens)}
    rows = []
    for u, rhs in [(u, 0) for u in U] + [(w, 1) for w in W]:
        r = [0] * len(gens)
        for y in u:
            r[idx[abs(y)]] ^= 1
        rows.append(r + [rhs])
    n = len(gens)
    piv = []
    rk = 0
    for c in range(n):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    for r in rows[rk:]:
        if r[-1]:
            return None, rk
    sol = [0] * n
    for i, c in enumerate(piv):
        sol[c] = rows[i][-1]
    return {x: sol[idx[x]] for x in gens}, rk


def rs_kernel(gens, rels, w):
    """Reidemeister-Schreier for ker w, transversal {0: 1, 1: s}.  Generators (T, x) with (0, s) trivial."""
    s = next(x for x in gens if w[x])
    kg = [(T, x) for T in (0, 1) for x in gens if not (T == 0 and x == s)]
    kidx = {g_: i + 1 for i, g_ in enumerate(kg)}
    krels = []
    for r in rels:
        for T0 in (0, 1):
            T = T0
            out = []
            for y in r:
                x = abs(y)
                if y > 0:
                    if (T, x) in kidx:
                        out.append(kidx[(T, x)])
                    T ^= w[x]
                else:
                    T ^= w[x]
                    if (T, x) in kidx:
                        out.append(-kidx[(T, x)])
            assert T == T0
            krels.append(red(out))
    return len(kg), krels


def smith_diag(M):
    """invariant factors of an integer matrix (list of rows)."""
    from sympy.matrices.normalforms import smith_normal_form
    if not M or not M[0]:
        return []
    S = smith_normal_form(sp.Matrix(M), domain=sp.ZZ)
    return [abs(S[i, i]) for i in range(min(S.shape))]


def alexander(n, krels):
    M = [[0] * n for _ in krels]
    for i, r in enumerate(krels):
        for y in r:
            M[i][abs(y) - 1] += 1 if y > 0 else -1
    d = smith_diag(M)
    rank = sum(1 for x in d if x != 0)
    tors = [int(x) for x in d if x not in (0, 1)]
    free = n - rank
    if free != 1:
        return free, tors, None
    phi = sp.Matrix(M).nullspace()[0]
    den = sp.ilcm(*[sp.fraction(x)[1] for x in phi])
    phi = [int(x * den) for x in phi]
    gg = 0
    for x in phi:
        gg = sp.igcd(gg, x)
    phi = [x // gg for x in phi]
    A = []
    for r in krels:
        row = [sp.Integer(0)] * n
        pref = 0  # exponent of t of the prefix
        for y in r:
            j = abs(y) - 1
            if y > 0:
                row[j] += t ** pref
                pref += phi[j]
            else:
                pref -= phi[j]
                row[j] -= t ** pref
        # multiply the row by a power of t (a unit) so that every entry is a polynomial
        lo = 0
        for e in row:
            e = sp.expand(e)
            if e != 0:
                for term in sp.Add.make_args(e):
                    lo = min(lo, sp.degree(term * t ** 1000, t) - 1000)
        A.append([sp.expand(e * t ** (-lo)) for e in row])
    A = sp.Matrix(A)
    g = None
    for rows in itertools.combinations(range(A.rows), n - 1):
        for cols in itertools.combinations(range(n), n - 1):
            m = sp.Poly(sp.expand(A.extract(list(rows), list(cols)).det(method='berkowitz')), t)
            if m.is_zero:
                continue
            g = m if g is None else sp.gcd(g, m)
            if g.degree() == 0 and abs(g.LC()) == 1:
                return free, tors, sp.Integer(1)
    if g is None:
        return free, tors, sp.Integer(0)
    p = g
    # normalise: remove t-powers, positive leading coefficient
    coeffs = p.all_coeffs()
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    if coeffs and coeffs[0] < 0:
        coeffs = [-c for c in coeffs]
    return free, tors, sp.Poly(coeffs, t).as_expr()


def analyse(name, g, U, W):
    gens, U2, W2 = tietze(g, U, W)
    w, rk = solve_w(gens, U2, W2)
    if w is None:
        print("%s: no orientation character (w inconsistent)" % name)
        return None
    rels = U2 + [red(x + x) for x in W2]
    n, krels = rs_kernel(gens, rels, w)
    free, tors, D = alexander(n, krels)
    fac = sp.factor_list(D) if D is not None else None
    sq = None
    if D is not None:
        sq = all(e % 2 == 0 for _, e in fac[1]) and fac[0] in (1, -1)
    print("%s: Gamma gens %d -> %d after Tietze, relators %d; ker w: %d gens, %d rels; H_1(ker w) = Z^%d + %s; "
          "Delta_1 = %s%s" % (name, g, len(gens), len(rels), n, len(krels), free, tors or "0",
                              sp.factor(D) if D is not None else "-", (" (a square)" if sq else "") if D is not None else ""))
    sys.stdout.flush()
    return D


def word(s, names):
    out = []
    i = 0
    while i < len(s):
        ch = s[i]
        e = 1
        if i + 1 < len(s) and s[i + 1] == "'":
            e = -1
            i += 1
        out.append(e * (names.index(ch) + 1))
        i += 1
    return out


def main():
    if sys.argv[1] == "core":
        nm = "abc"
        # R107 core (round-40-stable section 5): <a,b,c | b a b^-1 c^-1 a c a^-1 c^-1 a^-1 c a, (c^-2 a c b^-1)^2, (c^-1 b c a)^2>
        analyse("R107 core", 3, [word("bab'c'aca'c'a'ca", nm)], [word("c'c'acb'", nm), word("c'bca", nm)])
        # C4 core: <a,b,c | b a^-1 c b^-1 c^-1 a^-1 b a, (b c b^-2 a)^2, (b a^-1 b^-1 c)^2>
        analyse("C4 core", 3, [word("ba'cb'c'a'ba", nm)], [word("bcb'b'a", nm), word("ba'b'c", nm)])
        analyse("D_inf control", 2, [], [word("a", "ab"), word("b", "ab")])
        return
    if sys.argv[1] == "controls":
        knots = [("trefoil", "xyxy'x'y'", "t^2 - t + 1"), ("figure-eight", "yxy'xyx'y'xy'x'", "t^2 - 3t + 1")]
        for kname, rel, expect in knots:
            for nm in ("xys", "sxy"):
                U = [word(rel, nm), word("sxs'x'", nm), word("sys'y'", nm)]
                print("expected %s:" % expect, end=" ")
                analyse("%s x Z/2 (generator order %s)" % (kname, nm), 3, U, [word("s", nm)])
        return
    from round38_stable_freeproof import presentation
    fn = sys.argv[2]
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 10 ** 9
    for i, ln in enumerate(open(fn)):
        if i >= mx:
            break
        p = ln.split()
        if len(p) < 4:
            continue
        code = " ".join(p[2:])
        g, unt, tw, tree = presentation(code)
        analyse("line %d (tw %s, V %s)" % (i + 1, p[0], p[1]), g, [list(u) for u in unt], [list(x) for x in tw])


if __name__ == "__main__":
    main()
