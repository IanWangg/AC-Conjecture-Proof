#!/usr/bin/env python3
"""Round 40, track kfree: shape 7 (relator W = zTTXttZxTTXtt) on the S1 sub-family, exact computer algebra.

Why shape 7 resists the arc method: with C = diag(nu, 1/nu) and A = -C^2 (the sub-family of Theorem S1), put
P = B^-2 A^-1 B^2. Then C^-1 A = -C and W(A, C, B) = C P C^-1 A P = -(C P)^2, so (Cayley-Hamilton: M^2 = tr(M) M - I)
    W = I  <=>  tr(C P) = 0  <=>  E(nu, b1, b4) := tr(C B^-2 C^-2 B^2) = 0,
ONE equation in (b1, b4).  On the real torus locus this is a 2-dimensional component (phi = th/2 + pi/2), so the
Jacobian of the 3 real equations is singular there and the Krawczyk arc test fails.

Separation (proved by this exact computation): for K >= 2 let nu be any root of m_K = nu^(2K-1) - (-1)^K; then
A^K = (-1)^K C^(2K) = C, so x -> A, y -> B (B = (b1 1; b1 b4 - 1 b4), det 1) is a representation of G_K whenever
E = 0.  Let D = tr u - tr v and R(nu, b4) = Res_b1(E, D), L(nu, b4) = leading coefficient of E in b1.
If R(nu, .) and L(nu, .) are not identically 0, pick b4 with R(nu, b4) L(nu, b4) != 0 and a root b1 of E(nu, ., b4):
then D != 0 there, so u is not conjugate to v^{+-1} in G_K.  The bad nu are roots of g = content_b4(R) * content_b4(L).
For K > (deg g + 1)/2 some root of m_K (squarefree, degree 2K - 1) is not a root of g; for smaller K we check
that m_K does not divide g.  So: g != 0 and m_K does not divide g for 2 <= K <= (deg g + 1)/2  ==>  all K >= 2.
Usage: python3 experiments/round40_kfree_s7.py QUESTIONS.json [i,j,...]   (default: all shape-7 questions)
"""
import sys, json, time
import sympy as sp

n, b1, b4 = sp.symbols('n b1 b4')


def mats():
    C = sp.Matrix([[n, 0], [0, 1 / n]]); Ci = sp.Matrix([[1 / n, 0], [0, n]])
    A = -C * C; Ai = -Ci * Ci
    B = sp.Matrix([[b1, 1], [b1 * b4 - 1, b4]]); Bi = sp.Matrix([[b4, -1], [1 - b1 * b4, b1]])
    return dict(x=A, X=Ai, z=C, Z=Ci, t=B, T=Bi)


def word(w, M):
    R = sp.eye(2)
    for ch in w:
        R = (R * M[ch]).applyfunc(sp.expand)
    return R


def lpoly(expr):
    """Laurent polynomial in n -> (polynomial in n, b1, b4) after multiplying by a power of n"""
    e = sp.expand(expr)
    P = sp.Poly(sp.expand(e * n ** 200), n, b1, b4)
    k = min(m[0] for m in P.monoms())
    return sp.Poly(sp.expand(e * n ** (200 - k)), n, b1, b4)


def main():
    qs = json.load(open(sys.argv[1]))
    sel = [int(t) for t in sys.argv[2].split(',')] if len(sys.argv) > 2 else [i for i in range(len(qs)) if qs[i]['shape'] == 7]
    M = mats()
    W0 = qs[sel[0]]['W']
    assert W0 == 'zTTXttZxTTXtt', W0
    # check W = -(C P)^2 identically on the family, and E
    P = word('TTXtt', M)
    CP = (M['z'] * P).applyfunc(sp.expand)
    Wm = word(W0, M)
    assert all(sp.simplify(e) == 0 for e in (Wm + CP * CP).applyfunc(sp.expand)), 'W != -(CP)^2'
    E = lpoly(CP.trace())
    print('E =', E.as_expr(), ' deg_b1', sp.degree(E, b1))
    L = sp.Poly(E.as_expr(), b1).LC()
    Lc = sp.Poly(sp.Poly(L, b4).content() if sp.Poly(L, b4).degree() > 0 else L, n)
    print('content_b4(L) =', sp.factor(Lc.as_expr()))
    out = []
    for qi in sel:
        q = qs[qi]; t0 = time.time()
        assert q['W'] == W0
        D = lpoly(word(q['u'], M).trace() - word(q['v'], M).trace())
        if D.is_zero:
            print(f'Q{qi} {q["a"]}/{q["b"]}: D == 0 identically'); out.append((qi, 'D0')); continue
        R = sp.Poly(sp.resultant(E.as_expr(), D.as_expr(), b1), n, b4)
        if R.is_zero:
            print(f'Q{qi} {q["a"]}/{q["b"]}: resultant == 0 (tr u = tr v on E = 0)'); out.append((qi, 'R0')); continue
        Rb = sp.Poly(R.as_expr(), b4)
        cont = sp.gcd_list([sp.Poly(c, n).as_expr() for c in Rb.all_coeffs()]) if Rb.degree() > 0 else R.as_expr()
        g = sp.Poly(sp.expand(cont * Lc.as_expr()), n)
        dg = g.degree()
        bad = []
        for K in range(2, (dg + 1) // 2 + 2):
            mK = sp.Poly(n ** (2 * K - 1) - (-1) ** K, n)
            if g.rem(mK).is_zero:
                bad.append(K)
        st = 'ALLK' if not bad else f'BAD K {bad}'
        print(f'Q{qi} shape 7 {q["kind"]} {q["a"]}/{q["b"]} cases {q["cases"]} K {q["Ks"]}: deg_b1 D {sp.degree(D, b1)}, '
              f'R deg (n {R.degree(n)}, b4 {R.degree(b4)}), deg g {dg}, factors of g {sp.factor_list(g.as_expr())[1][:6] if dg < 40 else "..."}: {st} ({time.time() - t0:.1f}s)')
        sys.stdout.flush()
        out.append((qi, st))
    print('SUMMARY', out)


if __name__ == '__main__':
    main()
