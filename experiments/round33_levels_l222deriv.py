#!/usr/bin/env python3
"""Round 33 (levels): derivation of c = 1 in M_4 = <x,y | W c, c^4> for the L22_2 side-B pairs
   (W, c) = (yXXXYYxxyyxYXYXXyyxxYx, X)   [W a rotation of R = L22_2 = XXXYYxxyyxYXYXXyyxxYxy]
   (W, c) = (yXXYYxxyxyXYYXXyyxxxYX, x)   [W a rotation of R^-1]
(research/round-33-levels.md, Theorem 5.1).

Hand proof (a_i = y^i x y^-i, u_i = a_i^2, v_i = a_{i+2}^-1 u_i a_{i+2}): the Reidemeister-Schreier relator of W c is
S_i = v_i a_{i+1}^-1 a_i^-2 for the first pair (resp. its image under x -> x^-1 for the second), so a_{i+1} = u_i v_i.
In P = <u, b | u^2, b^4, (u b^-1 u b)^4, ((u b^-1 u b)^2 b)^2> (order 16) one has b^2 = 1; under u -> u_0, b -> a_2
the four relators of P hold in M_4 (they are u_0^2 = a_0^4, a_2^4, a_1^4 and (u_1 a_2)^2 = v_1^2), so u_2 = 1,
hence (shift) u_0 = 1, a_1 = u_0 v_0 = 1 and x = 1, c = 1.

Mechanics: a hand derivation of b^2 over the relators of P (derive_b2_in_P; Round 30's proof-producing Todd-Coxeter
gives one too, with 3518 atoms), round30_levels_deriv.substitute maps it to M_4 using derivations of the four images;
a small equation calculus (every step checked by free reduction) does the rest.
Output: round30-derivation-v1 JSON (atoms [g, j, e] = g r_j^e g^-1 over r_0 = red(W c), r_1 = c^4).
Usage: python3 -B round33_levels_l222deriv.py W c OUT.json
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round30_levels_deriv import red, inv, substitute, verify, d_inv, d_conj, d_simplify


def cycred(w):
    w = red(w)
    k = 0
    while k < len(w) // 2 and w[k] == inv(w[len(w) - 1 - k]):
        k += 1
    return w[:k], w[k:len(w) - k]          # w = p core p^-1


def conj_witness(u, v):
    """h with red(h v h^-1) == red(u), or None"""
    pu, cu = cycred(u)
    pv, cv = cycred(v)
    if len(cu) != len(cv):
        return None
    for k in range(len(cv)):
        if cv[k:] + cv[:k] == cu:          # cu = s^-1 cv s with s = cv[:k]
            s = cv[:k]
            h = red(pu + inv(s) + inv(pv))
            if red(h + v + inv(h)) == red(u):
                return h
    return None


def dehn(word, rels, allowed):
    """greedy Dehn reduction of a trivial word: replace a piece of a cyclic rotation of rho_j^{+-1} (j in allowed)
    longer than half of it by the inverse of the rest; returns the derivation, or None if stuck"""
    cur, atoms, pieces = red(word), [], []
    for j in allowed:
        for e, rr in ((1, rels[j]), (-1, inv(rels[j]))):
            for k in range(len(rr)):
                pieces.append((j, e, rr[k:] + rr[:k], rr[:k]))     # rotation = beta^-1 rr beta, beta = rr[:k]
    while cur:
        hit = None
        for (j, e, rot, beta) in pieces:
            for m in range(len(rot), len(rot) // 2, -1):
                pos = cur.find(rot[:m])
                if pos >= 0:
                    hit = (j, e, rot, beta, m, pos)
                    break
            if hit:
                break
        if not hit:
            return None
        j, e, rot, beta, m, pos = hit
        p, q = cur[:pos], cur[pos + m:]
        atoms.append((red(p + inv(beta)), j, e))
        cur = red(p + inv(rot[m:]) + q)
    return atoms


def derive_b2_in_P(Prels):
    """b^2 = 1 in P = <u, b | u^2, b^4, w^4, (w^2 b)^2>, w = u b^-1 u b (letters x = u, y = b); s = w^2.
    (1) s y s = Y (relator 3) and S = s^-1 = s (relator 2), so s Y s = y;  (2) s x s = x modulo x^2 (x inverts w);
    (3) y x Y = (sYs)(sxs)(sys) = s Yxy s = Yxy  (so u commutes with b^2);
    (4) Y s y = YY S = YY s (relator 3, relator 2) and Y s y = (Y w y)^2 = (Yxy . Y(Yxy)y)^2 = (Yxy . x)^2 = W^2 = s;
    hence YY = 1.  Every step is an equation l = r carrying a derivation of l r^-1, checked by free reduction."""
    def E(l, r, d):
        l, r = red(l), red(r)
        assert verify(red(l + inv(r)), d, Prels), (l, r)
        return (l, r, d_simplify(d))
    def sym(e):
        return E(e[1], e[0], d_inv(e[2]))
    def trans(*es):
        cur = es[0]
        for e in es[1:]:
            assert cur[1] == e[0], (cur[1], e[0])
            cur = E(cur[0], e[1], cur[2] + e[2])
        return cur
    def ctx(p, e, q):
        return E(p + e[0] + q, p + e[1] + q, d_conj(p, e[2]))
    def mul(e1, e2):
        return E(e1[0] + e2[0], e1[1] + e2[1], e1[2] + d_conj(e1[1], e2[2]))
    def inv_eq(e):
        return E(inv(e[0]), inv(e[1]), d_conj(inv(e[0]), d_inv(e[2])))
    def refl(w):
        return E(w, w, [])
    def by_dehn(l, r, allowed):
        d = dehn(red(l + inv(r)), Prels, allowed)
        assert d is not None, (l, r, allowed)
        return E(l, r, d)
    w = 'xYxy'
    W = inv(w)
    s = w + w
    S = inv(s)
    E_Ss = E(S, s, [('', 2, -1)])                                  # S s^-1 = (s s)^-1
    E_sys = E(s + 'y' + s, 'Y', [('', 3, 1)])                       # (s y s) y = rho_3
    E1 = sym(E_sys)                                                # Y = s y s
    E2 = sym(trans(mul(mul(sym(E_Ss), refl('Y')), sym(E_Ss)), inv_eq(E_sys)))   # y = s Y s
    E3 = by_dehn('x', s + 'x' + s, [0])                            # x = s x s  (mod x^2)
    T = mul(mul(E2, E3), E1)                                       # yxY = sYs sxs sys
    T = trans(T, by_dehn(T[1], s + 'Yxy' + s, [2]))                #     = s Yxy s   (s s = 1 twice)
    T = trans(T, by_dehn(T[1], 'Yxy', [0]))                        #     = Yxy       (mod x^2)
    T1 = sym(T)                                                    # Yxy = yxY
    D1e = trans(E(red('Y' + s + 'y'), red('YY' + S), [('Y', 3, 1)]), ctx('YY', E_Ss, ''))   # Y s y = YY s
    Ywy = trans(ctx('YxyY', T1, 'y'), by_dehn('Yxyx', W, [0]))    # Y w y = Yxy x = W
    D2e = trans(mul(Ywy, Ywy), E_Ss)                               # Y s y = W W = S = s
    F = trans(sym(D1e), D2e)                                       # YY s = s, i.e. a derivation of YY
    assert F[0] == red('YY' + s) and F[1] == s
    return d_simplify(d_inv(F[2]))                                 # yy = (YY)^-1


def main():
    W, c, out = sys.argv[1], sys.argv[2], sys.argv[3]
    assert c in ('X', 'x')
    R0 = red(W + c)
    R1 = c * 4
    rels = [R0, R1]
    # letter map: the second pair is the image of the first under x -> x^-1 (a_i -> a_i^-1); work with g = x^(+-1)
    gx = 'x' if c == 'X' else 'X'           # a_i := y^i gx y^-i ; c = gx^-1 in both cases
    def A(i):
        return red(('y' * i if i >= 0 else 'Y' * (-i)) + gx + ('Y' * i if i >= 0 else 'y' * (-i)))
    def ypow(i):
        return 'y' * i if i >= 0 else 'Y' * (-i)
    def U(i):
        return red(A(i) * 2)
    def V(i):
        return red(inv(A(i + 2)) + U(i) + A(i + 2))
    def chk(w, d):
        assert verify(w, d, rels), w
        return d
    # Q(i): a_i^4 trivial.  a_i^4 = y^i gx^4 y^-i and gx^4 = (c^4)^-1
    def Q(i):
        return chk(red(A(i) * 4), d_conj(ypow(i), [('', 1, -1)]))
    # S_i = v_i a_{i+1}^-1 a_i^-2 trivial (a conjugate of W c)
    S0 = red(V(0) + inv(A(1)) + inv(U(0)))
    h = conj_witness(R0, S0)
    assert h is not None, 'S_0 is not a conjugate of W c'
    def S(i):
        return chk(red(V(i) + inv(A(i + 1)) + inv(U(i))), d_conj(red(ypow(i) + inv(h)), [('', 0, 1)]))
    # equation calculus: EQ(l, r) carries a derivation of l r^-1
    def eq(l, r, d):
        return (red(l), red(r), chk(red(l + inv(r)), d_simplify(d)))
    def trans(e1, e2):
        assert e1[1] == e2[0]
        return eq(e1[0], e2[1], e1[2] + e2[2])
    def mul(e1, e2):                         # (l1 l2)(r1 r2)^-1 = (l1 r1^-1) r1 (l2 r2^-1) r1^-1
        return eq(e1[0] + e2[0], e1[1] + e2[1], e1[2] + d_conj(e1[1], e2[2]))
    def power(e, n):
        r = e
        for _ in range(n - 1):
            r = mul(r, e)
        return r
    def triv(w, d):                          # w = 1
        return eq(w, '', d)
    # z = u_0 v_0 ; EQ(z, a_1):  z a_1^-1 = u_0 S_0 u_0^-1 * a_0^4
    z = red(U(0) + V(0))
    Ez = eq(z, A(1), d_conj(U(0), S(0)) + Q(0))
    # images of the relators of P under sigma: u -> u_0, b -> a_2
    D1 = Q(0)                                                    # u_0^2 = a_0^4
    D2 = Q(2)                                                    # a_2^4
    D3 = trans(power(Ez, 4), triv(red(A(1) * 4), Q(1)))[2]        # z^4 = a_1^4 = 1
    E1v = eq(V(1), red(U(1) + A(2)), S(1))                         # v_1 = u_1 a_2
    Ev2 = triv(red(V(1) * 2), d_conj(inv(A(3)), Q(1)))            # v_1^2 = a_3^-1 a_1^4 a_3
    Ea2 = eq(A(2), A(2), [])
    left = mul(power(Ez, 2), Ea2)                                 # z^2 a_2 = a_1^2 a_2
    def sym(e):                              # r l^-1 = (l r^-1)^-1
        return eq(e[1], e[0], d_inv(e[2]))
    E4 = trans(trans(power(left, 2), power(sym(E1v), 2)), Ev2)
    D4 = E4[2]
    sig = {'x': U(0), 'y': A(2)}
    Prels = ['xx', 'yyyy', 'xYxy' * 4, ('xYxy' * 2 + 'y') * 2]
    for j, (pr, dj) in enumerate(zip(Prels, [D1, D2, D3, D4])):
        img = red(''.join(sig[ch] if ch in 'xy' else inv(sig[ch.lower()]) for ch in pr))
        assert verify(img, dj, rels), ('image of P relator', j)
    DP = derive_b2_in_P(Prels)                                   # b^2 over the relators of P (hand proof)
    assert verify('yy', DP, Prels)
    print('atoms: images of the P relators', [len(D1), len(D2), len(D3), len(D4)], '; b^2 in P', len(DP))
    Du2 = substitute(DP, sig, [D1, D2, D3, D4])
    chk(red(A(2) * 2), Du2)
    Du0 = chk(U(0), d_conj('YY', Du2))                            # shift by -2
    # z = u_0 * (a_2^-1 u_0 a_2) = 1, and a_1 = z
    Dz = chk(z, Du0 + d_conj(inv(A(2)), Du0))
    Da1 = chk(A(1), d_inv(Ez[2]) + Dz)                           # a_1 = (a_1 z^-1) z and a_1 z^-1 = (z a_1^-1)^-1
    Dg = chk(gx, d_conj('Y', Da1))                               # a_0 = y^-1 a_1 y = gx
    Dc = chk(c, d_simplify(d_inv(Dg)))                           # c = gx^-1
    assert verify(c, Dc, rels)
    res = {'format': 'round30-derivation-v1', 'orbit': 'L22_2', 'W': W, 'c': c, 'm': 4, 'relators': rels,
           'claim': 'c = prod_i g_i * r_{j_i}^{e_i} * g_i^-1 in F2; hence c = 1 in M_4 = <x,y | W c, c^4> (M_4 cyclic)',
           'conventions': 'letters x,y; X = x^-1, Y = y^-1; atom [g, j, e] means g r_j^e g^-1',
           'method': 'hand proof of research/round-33-levels.md Thm 5.1: local group P = <u,b | u^2, b^4, (u b^-1 u b)^4, '
                     '((u b^-1 u b)^2 b)^2> (hand derivation of b^2), substituted u -> a_0^2, b -> a_2, then shift by y^-2',
           'atoms': [[g, j, e] for (g, j, e) in Dc]}
    json.dump(res, open(out, 'w'), indent=0)
    print('derivation of c =', c, 'over', rels, ':', len(Dc), 'atoms; verified by free reduction:', verify(c, Dc, rels))


if __name__ == '__main__':
    main()
