#!/usr/bin/env python3
"""Round 42 `stable` (research/round-42-stable.md, section 2): the rational Alexander module of ker w for contractible
special polyhedra with tw = 2, as a module, not only its order.

Theorem 2.2(5) of the report (proved): for contractible P with tw(P) = 2 and H_1(ker w; Z) = Z, the Alexander module
A = H_1(X~; Q) of the infinite cyclic cover of M~(P) carries a non-degenerate *alternating* Q[t^{+-1}]-bilinear form
<a, b> = Bl(a, iota~ b), hence A = N + N and Delta_1 = F^2.  Prediction checked here: the invariant factors of A over
the PID Q[t^{+-1}] come in equal pairs e_1 = e_2 | e_3 = e_4 | ... (so Delta_1 = (e_2 e_4 ...)^2 and
F = e_2 e_4 ...).

Pipeline (Round 41's round41_stable_alexander.py for steps 1-4): presentation of Gamma (round38_stable_freeproof),
Tietze, w, Reidemeister-Schreier for ker w, Fox matrix mapped to Z[t^{+-1}]; then (new) the Smith normal form of the
Fox matrix over Q[t] (Euclidean algorithm on polynomials with exact rational coefficients), whose non-unit diagonal
entries other than the single 0 column (the free summand of H_1(X~, x~_0) = A + Lambda) are the invariant factors of A.
Second, independent check: gcds of the (n-1)- and (n-2)-minors over Q[t] (sympy), Delta^(1) and Delta^(2); then
e_r = Delta^(1)/Delta^(2), and the pairing predicts Delta^(2) = Delta^(1)/e_r and e_r^2 | Delta^(1) when r >= 2.

  python3 -B round42_stable_alexmod.py types FILE.txt.gz [--per N]   # "count=C tw V code" lines (Round 41's
                                                                      # results/round41_stable_q2_b3tw2_counts.txt.gz)
  python3 -B round42_stable_alexmod.py lt FILE [--max N] [--nominors] # "tw V code" lines with tw = 2
                                                                      # (--nominors: SNF only, no minor gcds)
  python3 -B round42_stable_alexmod.py core                          # R107 and C4 cores, D_inf
  python3 -B round42_stable_alexmod.py controls                      # trefoil # trefoil and K x Z/2 controls
"""
import gzip
import itertools
import os
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round41_stable_alexander as AL  # noqa: E402

t = sp.symbols('t')


def fox_matrix(n, krels):
    """the Alexander (Fox) matrix of ker w -> Z = <t> (Round 41's construction), rows as lists of sympy Polys in t."""
    M = [[0] * n for _ in krels]
    for i, r in enumerate(krels):
        for y in r:
            M[i][abs(y) - 1] += 1 if y > 0 else -1
    d = AL.smith_diag(M)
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
        pref = 0
        for y in r:
            j = abs(y) - 1
            if y > 0:
                row[j] += t ** pref
                pref += phi[j]
            else:
                pref -= phi[j]
                row[j] -= t ** pref
        lo = 0
        for e in row:
            e = sp.expand(e)
            if e != 0:
                for term in sp.Add.make_args(e):
                    lo = min(lo, sp.degree(term * t ** 1000, t) - 1000)
        A.append([sp.Poly(sp.expand(e * t ** (-lo)), t, domain='QQ') for e in row])
    return free, tors, A


def strip_t(p):
    """remove the factor t^k (a unit of Q[t^{+-1}]) and make p monic."""
    if p.is_zero:
        return p
    while p.eval(0) == 0:
        p = sp.Poly(sp.quo(p.as_expr(), t), t, domain='QQ')
    return p.monic()


def snf_qt(A):
    """Smith normal form of a matrix over Q[t] (list of rows of Polys); returns the diagonal (monic, t stripped),
    zeros included as Poly(0).  Units of Q[t^{+-1}] (nonzero constants times t^k) are normalised to 1."""
    M = [row[:] for row in A]
    m, n = len(M), len(M[0])
    zero = sp.Poly(0, t, domain='QQ')
    diag = []
    r0 = 0
    for c0 in range(min(m, n)):
        # find the nonzero entry of least degree in the submatrix
        while True:
            best = None
            for i in range(r0, m):
                for j in range(c0, n):
                    if not M[i][j].is_zero and (best is None or M[i][j].degree() < M[best[0]][best[1]].degree()):
                        best = (i, j)
            if best is None:
                break
            i, j = best
            M[r0], M[i] = M[i], M[r0]
            for row in M:
                row[c0], row[j] = row[j], row[c0]
            p = M[r0][c0]
            done = True
            for i in range(r0 + 1, m):
                if not M[i][c0].is_zero:
                    q, rem = sp.div(M[i][c0], p)
                    M[i] = [a - q * b for a, b in zip(M[i], M[r0])]
                    if not M[i][c0].is_zero:
                        done = False
            for j in range(c0 + 1, n):
                if not M[r0][j].is_zero:
                    q, rem = sp.div(M[r0][j], p)
                    for i in range(m):
                        M[i][j] = M[i][j] - q * M[i][c0]
                    if not M[r0][j].is_zero:
                        done = False
            if not done:
                continue
            # divisibility condition: p must divide every entry of the remaining submatrix
            bad = None
            for i in range(r0 + 1, m):
                for j in range(c0 + 1, n):
                    if not M[i][j].is_zero and not sp.div(M[i][j], p)[1].is_zero:
                        bad = i
                        break
                if bad is not None:
                    break
            if bad is None:
                break
            M[r0] = [a + b for a, b in zip(M[r0], M[bad])]
        if best is None:
            break
        diag.append(M[r0][c0])
        r0 += 1
    diag = [strip_t(d) for d in diag]
    while len(diag) < n:
        diag.append(zero)
    return diag


def minors_gcd(A, k, stop_at_one=True):
    m, n = len(A), len(A[0])
    S = sp.Matrix([[e.as_expr() for e in row] for row in A])
    g = None
    for rows in itertools.combinations(range(m), k):
        for cols in itertools.combinations(range(n), k):
            d = sp.Poly(sp.expand(S.extract(list(rows), list(cols)).det(method='berkowitz')), t, domain='QQ')
            if d.is_zero:
                continue
            g = d if g is None else sp.gcd(g, d)
            if stop_at_one and g.degree() == 0:
                return sp.Poly(1, t, domain='QQ')
    return strip_t(g) if g is not None else sp.Poly(0, t, domain='QQ')


def fmt(p):
    return str(sp.factor(p.as_expr()))


def analyse(name, g, U, W, minors=True):
    gens, U2, W2 = AL.tietze(g, U, W)
    w, rk = AL.solve_w(gens, U2, W2)
    if w is None:
        print("%s: no orientation character" % name)
        return None
    rels = U2 + [AL.red(x + x) for x in W2]
    n, krels = AL.rs_kernel(gens, rels, w)
    free, tors, A = fox_matrix(n, krels)
    if A is None:
        print("%s: H_1(ker w) = Z^%d + %s (not rank 1)" % (name, free, tors))
        return None
    diag = snf_qt(A)
    zeros = sum(1 for d in diag if d.is_zero)
    inv = [d for d in diag if not d.is_zero and d.degree() > 0]
    delta1 = sp.Poly(1, t, domain='QQ')
    for d in inv:
        delta1 = delta1 * d
    paired = len(inv) % 2 == 0 and all(inv[2 * i] == inv[2 * i + 1] for i in range(len(inv) // 2))
    F = sp.Poly(1, t, domain='QQ')
    for i in range(1, len(inv), 2):
        F = F * inv[i]
    line = ("%s: ker w %d gens %d rels; H_1(ker w) = Z + %s; SNF over Q[t]: %d zero column(s), invariant factors "
            "of A: [%s]; paired: %s; Delta_1 = %s; F = %s" % (
                name, n, len(krels), tors or "0", zeros, ", ".join(fmt(d) for d in inv) if inv else "none (A = 0)",
                "YES" if paired else "NO", fmt(delta1), fmt(F)))
    if minors:
        d1 = minors_gcd(A, n - 1)
        d2 = minors_gcd(A, n - 2) if n >= 3 else sp.Poly(1, t, domain='QQ')
        ok1 = (d1 == delta1)
        expect2 = sp.Poly(1, t, domain='QQ')
        for d in inv[:-1]:
            expect2 = expect2 * d
        ok2 = (d2 == expect2)
        line += "; minors: Delta^(1) = %s [%s], Delta^(2) = %s [%s]" % (fmt(d1), "agrees" if ok1 else "DISAGREES",
                                                                       fmt(d2), "agrees" if ok2 else "DISAGREES")
    print(line)
    sys.stdout.flush()
    return inv, paired


def main():
    from round38_stable_freeproof import presentation
    mode = sys.argv[1]
    if mode == "core":
        nm = "abc"
        analyse("R107 core", 3, [AL.word("bab'c'aca'c'a'ca", nm)], [AL.word("c'c'acb'", nm), AL.word("c'bca", nm)])
        analyse("C4 core", 3, [AL.word("ba'cb'c'a'ba", nm)], [AL.word("bcb'b'a", nm), AL.word("ba'b'c", nm)])
        analyse("D_inf control", 2, [], [AL.word("a", "ab"), AL.word("b", "ab")])
        return
    if mode == "controls":
        # (knot group) x Z/2 with w on the Z/2 factor: ker w = knot group, A = cyclic (not paired) for 3_1, 4_1;
        # 3_1 # 3_1 (granny): A = Lambda/(f) + Lambda/(f) with f = t^2 - t + 1 (paired, as for K # K*).
        knots = [("trefoil", 2, ["xyxy'x'y'"]),
                 ("figure-eight", 2, ["yxy'xyx'y'xy'x'"]),
                 ("granny 3_1 # 3_1", 3, ["xyxy'x'y'", "xzxz'x'z'"])]
        for kname, ng, rels in knots:
            nm = "xyz"[:ng] + "s"
            U = [AL.word(r, nm) for r in rels] + [AL.word("s%s's'%s'" % (c, c), nm) for c in "xyz"[:ng]]
            analyse("%s x Z/2" % kname, ng + 1, U, [AL.word("s", nm)])
        return
    from round38_stable_freeproof import presentation as pres
    fn = sys.argv[2]
    op = gzip.open if fn.endswith(".gz") else open
    if mode == "types":
        per = int(sys.argv[sys.argv.index("--per") + 1]) if "--per" in sys.argv else 1
        seen = {}
        for ln in op(fn, "rt"):
            p = ln.split()
            c = p[0]
            seen.setdefault(c, 0)
            if seen[c] >= per:
                continue
            seen[c] += 1
            code = " ".join(p[3:])
            g, unt, tw, tree = pres(code)
            analyse("%s (tw %s, V %s) #%d" % (c, p[1], p[2], seen[c]), g, [list(u) for u in unt], [list(x) for x in tw])
        return
    if mode == "lt":
        mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 10 ** 9
        for i, ln in enumerate(op(fn, "rt")):
            if i >= mx:
                break
            p = ln.split()
            if len(p) < 4:
                continue
            code = " ".join(p[2:])
            g, unt, tw, tree = pres(code)
            analyse("line %d (tw %s, V %s)" % (i + 1, p[0], p[1]), g, [list(u) for u in unt], [list(x) for x in tw],
                    minors="--nominors" not in sys.argv)


if __name__ == "__main__":
    main()
