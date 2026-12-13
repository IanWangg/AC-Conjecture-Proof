#!/usr/bin/env python3
"""Round 33 (levels): the witnesses A, B of level 3 of L24_53 and their PSL(2) images.

Part 1 (isomorphism).  Verifies by free reduction in F(x, y) that
   W c = x^k * S * x^-k            (Reidemeister-Schreier, a_i = x^i y x^-i for A; a_i = y^i x y^-i for B)
and that S is a product of conjugates of a^{+-3} and of the short relator
   r = a2^-1 (a0^-1 a1)^3,   i.e.   M3(A) = <x,y | W c, y^3> = G := <t, a | a^3, t^2 a^-1 t^-2 (a^-1 t a t^-1)^3>,
and likewise M3(B) = G (via t -> y^-1, a -> x^-1).
Part 2 (Theorem P).  K3 = ker(G -> Z) = < a_i | a_i^3, a_{i+2} = (a_i^-1 a_{i+1})^3 > has no non-trivial
homomorphism to PSL(2, K) for any field K.  The script checks the trace identities with generic matrices,
computes the transition resultants and the finite transition graphs in the exceptional characteristics.

Usage: python3 -B round33_levels_tracemap.py
"""
import sympy as sp

# ---------------- free group helpers (letters x X y Y t T a A) ----------------
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y', 't': 'T', 'T': 't', 'a': 'A', 'A': 'a'}


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def pw(w, n):
    return w * n if n >= 0 else inv(w) * (-n)


def subst(w, img):
    return red(''.join(img[c] for c in w))


def cycred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def conjugate_in_free_group(u, v):
    """u, v conjugate in the free group iff their cyclic reductions are rotations of each other."""
    cu, cv = cycred(u), cycred(v)
    return len(cu) == len(cv) and (cu == cv == '' or cv in cu + cu)


def check_part1():
    ok = True
    # a_i in terms of t, a
    ai = lambda i: pw('t', i) + 'a' + pw('t', -i)
    r = red(inv(ai(2)) + pw(inv(ai(0)) + ai(1), 3))          # a2^-1 (a0^-1 a1)^3
    assert r == red('tt' + 'A' + 'TT' + pw('A' + 't' + 'a' + 'T', 3))
    # ---- witness A: W c with c = Y, t = x, a = y
    WA = 'XYYXyxyXYxyxYXXYxyXyxYxy' + 'Y'
    img = {'x': 't', 'X': 'T', 'y': 'a', 'Y': 'A'}
    wA = subst(WA, img)
    # raw RS syllables a1^-3 a0 a1 a0^-1 a1 a2^-1 a0^-1 a1 a0 (from round31_levels_rsrec.py), conjugated back by t^k
    syl = [(1, -3), (0, 1), (1, 1), (0, -1), (1, 1), (2, -1), (0, -1), (1, 1), (0, 1)]
    S = red(''.join(pw(ai(i), e) for i, e in syl))
    found = conjugate_in_free_group(wA, S)
    print('A: W c (x->t, y->a) is conjugate in F(t,a) to S =', S, ':', found)
    ok &= found
    # S = a1^-3 * (a0^2 P r P^-1 a0^-2) * a0^3 with P = (a0^-1 a1)^2
    P = pw(inv(ai(0)) + ai(1), 2)
    rhs = red(pw(ai(1), -3) + pw(ai(0), 2) + P + r + inv(P) + pw(ai(0), -2) + pw(ai(0), 3))
    print('A: S = a1^-3 (a0^2 P r P^-1 a0^-2) a0^3 :', rhs == S)
    ok &= rhs == S
    # ---- witness B: W c with c = X, t = y, a_i = y^i x y^-i ; map x -> a^-1, y -> t^-1
    WB = 'xyXyxYxyXYYXyxyXYxyxYXXY' + 'X'
    imgB = {'x': 'A', 'X': 'a', 'y': 'T', 'Y': 't'}
    wB = subst(WB, imgB)
    # under this map b_i := y^i x y^-i -> t^-i a^-1 t^i = a_{-i}^-1 ; raw relator of B (rsrec):
    sylB = [(1, -3), (2, 1), (1, 1), (2, -1), (0, -1), (1, 1), (2, -1), (1, 1), (2, 1)]
    SB = red(''.join(pw(inv(ai(-i)), e) for i, e in sylB))
    foundB = conjugate_in_free_group(wB, SB)
    print('B: W c (x->a^-1, y->t^-1) is conjugate in F(t,a) to S_B =', SB, ':', foundB)
    ok &= foundB
    # S_B, written in c_j := a_{j-2} (j = 2 - i), is c1^3 c0^-1 c1^-1 c0 c2 c1^-1 c0 c1^-1 c0^-1 ; its mod-3 reduction
    # c0 c2 c1^-1 c0 c1^-1 c0^-1 c1^-1 ... verify directly that S_B is in the normal closure of r and a^3 by an explicit identity:
    # S_B = t^-2 ( a1^3 * Q r^-1 Q^-1 ) t^2 * (correction) -- found by search below.
    c = lambda j: ai(j - 2)
    target = SB
    # brute-force a decomposition  S_B = g1 * a_?^{3e} * g2 r^{+-1} g2^-1 * ... using the structure of the mod-3 reduction
    rr = red(pw('t', -2) + r + pw('t', 2))                     # r shifted: c2^-1 (c0^-1 c1)^3 with c_j = a_{j-2}
    hits = []
    for e1 in (-1, 1):
        for P1 in [red(pw(inv(c(0)) + c(1), j)) for j in range(-3, 4)]:
            for pre in ['', c(1), inv(c(1)), red(c(1) + c(1)), red(inv(c(1)) + inv(c(1))), c(0), inv(c(0))]:
                core = red(P1 + (rr if e1 == 1 else inv(rr)) + inv(P1))
                for x3 in range(-1, 2):
                    for y3 in range(-1, 2):
                        cand = red(pw(c(1), 3 * x3) + pre + core + inv(pre) + pw(c(0), 3 * y3))
                        if cand == target:
                            hits.append((e1, P1, pre, x3, y3))
    print('B: explicit decompositions S_B = c1^{3x} pre (P r^{+-1} P^-1) pre^-1 c0^{3y} found:', len(hits))
    if hits:
        print('   first:', hits[0])
    ok &= len(hits) > 0
    return ok


def check_part2():
    ok = True
    # generic SL2 matrices with tr = -1
    p, q, r_, u, v, w_ = sp.symbols('p q r u v w')
    A = sp.Matrix([[p, q], [r_, -1 - p]])
    B = sp.Matrix([[u, v], [w_, -1 - u]])
    dA = sp.expand(A.det() - 1)
    dB = sp.expand(B.det() - 1)
    U = A.inv() * B
    W = sp.symbols('W')
    Wexpr = sp.simplify((A.adjugate() * B).trace())           # A^-1 = adj(A) when det = 1
    Ud = A.adjugate() * B
    # identities modulo det A = det B = 1 :  tr(U^3) = W^3 - 3W ; tr(B^-1 U^3) = 1 + W - W^2 ; tr[A,B] - 2 = (W+1)(W-2)
    G = sp.groebner([dA, dB], p, q, r_, u, v, w_, order='grevlex')
    def zero_mod(e):
        return G.reduce(sp.expand(e))[1] == 0
    t1 = zero_mod((Ud ** 3).trace() - (Wexpr ** 3 - 3 * Wexpr))
    t2 = zero_mod((B.adjugate() * Ud ** 3).trace() - (1 + Wexpr - Wexpr ** 2))
    comm = A * B * A.adjugate() * B.adjugate()
    t3 = zero_mod(comm.trace() - 2 - (Wexpr + 1) * (Wexpr - 2))
    t4 = zero_mod((A ** 3 - sp.eye(2)).applyfunc(lambda e: e)[0, 0]) and zero_mod((A ** 3 - sp.eye(2))[0, 1])
    print('trace identities (generic SL2, tr A = tr B = -1): tr U^3 = W^3-3W:', t1, '; tr(B^-1 U^3) = 1+W-W^2:', t2,
          '; tr[A,B]-2 = (W+1)(W-2):', t3, '; A^3 = I:', t4)
    ok &= t1 and t2 and t3 and t4
    s = W ** 3 - 3 * W
    Phi = sp.expand(-s * (1 + W - W ** 2))
    fm, fp = W ** 3 - 3 * W - 1, W ** 3 - 3 * W + 1           # s = 1 resp. s = -1
    res = {}
    for na, fa in (('s=+1', fm), ('s=-1', fp)):
        for nb, fb in (('s=+1', fm), ('s=-1', fp)):
            R = sp.resultant(fa, sp.expand(fb.subs(W, Phi)), W)
            res[(na, nb)] = R
            print('Res(f_%s, f_%s o Phi) = %s = %s' % (na, nb, R, sp.factorint(R)))
    primes = set()
    for R in res.values():
        primes |= set(sp.factorint(abs(R)).keys())
    print('characteristics with at least one transition:', sorted(primes), '(none in characteristic 0: all resultants non-zero)')
    # finite graphs in the exceptional characteristics (all roots lie in F_p there; checked)
    for pr in sorted(primes | {2}):
        fpoly = sp.Poly(sp.expand(fm * fp), W, modulus=pr)
        dom = [x for x in range(pr) if fpoly.eval(x) % pr == 0]
        fac = fpoly.factor_list()[1]
        split = all(f.degree() == 1 for f, _ in fac)
        redset = {(-1) % pr, 2 % pr}
        D = [x for x in dom if x not in redset]
        Phi_p = lambda x: int(sp.Poly(Phi, W).eval(x)) % pr
        edges = {x: Phi_p(x) for x in D}
        # cycles
        cyc = []
        for x0 in D:
            x, seen = x0, []
            while x in D and x not in seen:
                seen.append(x)
                x = edges[x]
            if x in seen:
                cyc.append(seen[seen.index(x):])
        print('char %d: domain roots in F_p %s (all roots in F_p: %s), irreducible domain D = %s, Phi on D = %s, cycles in D: %s'
              % (pr, dom, split, D, edges, cyc))
        ok &= (not cyc)
        ok &= split or pr == 2
    # char 2: domain = roots of W^3 + W + 1 (in F_8); no transition because every resultant is odd
    print('char 2: all resultants odd ->', all(R % 2 != 0 for R in res.values()))
    ok &= all(R % 2 != 0 for R in res.values())
    return ok


if __name__ == '__main__':
    a = check_part1()
    b = check_part2()
    print('PART1 (M3(A) = G = M3(B)) ok:', a)
    print('PART2 (Theorem P computations) ok:', b)
