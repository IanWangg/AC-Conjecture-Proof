#!/usr/bin/env python3
"""Round 30 (levels): explicit derivations of c = 1 in M3 = <x,y | Wc, c^3> for the Theorem L3
witnesses (W = R in both cases):
   L22_3: R = XXXYYxyXyxxxYXXYXyxxxy, c = X   (R is trivial modulo x^3: one-line derivation)
   L20_5: R = XXYYxyyxYXXyxYYXyxxy,   c = Y   (Reidemeister-Schreier: y_{i+2} = [y_i, y_{i+1}],
          y_i = x^i y x^-i; (y_1, y_2) generate a quotient of Gamma = <B,C | B^3,C^3,(CB)^3,[B,C]^3>,
          |Gamma| = 81, in which y_5 = [y_3, y_4] = 1; so y = x^-5 y_5 x^5 = 1.)
Output: certificates/round30_levels_<orbit>_m3deriv.json with atoms (g, j, e) such that
   c = prod g r_j^e g^-1 in F2,  r_0 = red(W c), r_1 = c^3.
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round30_levels_deriv import *


def syllable_mod(word, letter, m, relidx):
    """Elt v*n with v = word with all exponents of `letter` reduced to the balanced range mod m
    (one pass), n a derivation over relator relidx = letter^m (or its inverse letter)."""
    L, Li = letter, INV[letter]
    acc = Elt('')
    i = 0
    while i < len(word):
        ch = word[i]
        if ch in (L, Li):
            j, e = i, 0
            while j < len(word) and word[j] in (L, Li):
                e += 1 if word[j] == L else -1
                j += 1
            e2 = e % m
            if e2 > m // 2:
                e2 -= m
            k = (e - e2) // m           # letter^e = letter^e2 * (letter^m)^k
            # relator r1 is c^3 where c is L or Li: letter^m = r1^(+1) if c == L else r1^(-1)
            n = []
            for _ in range(abs(k)):
                n.append(('', relidx[0], (1 if k > 0 else -1) * relidx[1]))
            acc = acc * Elt(L * e2 if e2 > 0 else Li * (-e2), n)
            i = j
        else:
            acc = acc * Elt(ch)
            i += 1
    return acc


def deriv_L22_3():
    R = 'XXXYYxyXyxxxYXXYXyxxxy'; c = 'X'
    rels = [red(R + c), c * 3]
    # R = v * n with v = R mod x^3 ; letter x, x^3 = (XXX)^-1 = r1^-1
    e = syllable_mod(R, 'x', 3, (1, -1))
    assert e.value(rels) == red(R)
    assert e.v == '', e.v
    nR = e.n                               # R = expand(nR)
    # c = R^-1 (R c)
    d = d_simplify(d_inv(nR) + [('', 0, 1)])
    return R, c, rels, d


def deriv_L20_5():
    R = 'XXYYxyyxYXXyxYYXyxxy'; c = 'Y'
    rels = [red(R + c), c * 3]
    # y^3 = (YYY)^-1 = r1^-1
    RY = red(R + c)
    e = syllable_mod(RY, 'y', 3, (1, -1))
    assert e.value(rels) == RY
    U = e.v
    assert U == 'XXyxYxYXXyxyXyxx', U
    # U = RY * n^-1  (RY = U n)  -> derivation of U: [r0] + n^-1
    dU = d_simplify([('', 0, 1)] + d_inv(e.n))
    assert verify(U, dU, rels)
    yw = lambda i: red(('x' * i if i >= 0 else 'X' * (-i)) + 'y' + ('X' * i if i >= 0 else 'x' * (-i)))
    # Reidemeister-Schreier identity (exact in F2)
    assert red(yw(-2) + inv(yw(-1)) + inv(yw(0)) + yw(-2) + yw(-1) + yw(-2)) == U
    # U' = x^2 U x^-2 = y0 y1^-1 y2^-1 y0 y1 y0
    dUp = d_conj('xx', dU)
    # T0 = [y0,y1] y2^-1 = g (y0^-3 U') g^-1 with g = y0 y1 y0 ; y0^-3 = YYY = r1
    g = red(yw(0) + yw(1) + yw(0))
    T0w = red(yw(0) + yw(1) + inv(yw(0)) + inv(yw(1)) + inv(yw(2)))
    dT0 = d_conj(g, [('', 1, 1)] + dUp)
    assert verify(T0w, dT0, rels), 'T0'
    dT = lambda i: d_conj('x' * i, dT0)      # T_i = [y_i, y_{i+1}] y_{i+2}^-1
    Y = lambda i: Elt(yw(i))
    # y3 = T1^-1 [y1, y2], y4 = T2^-1 [y2, y3], y5 = T3^-1 [y3, y4]
    y3 = comm(Y(1), Y(2)).lmul_N(d_inv(dT(1)))
    assert y3.value(rels) == yw(3)
    y4 = comm(Y(2), y3).lmul_N(d_inv(dT(2)))
    assert y4.value(rels) == yw(4)
    y5 = comm(y3, y4).lmul_N(d_inv(dT(3)))
    assert y5.value(rels) == yw(5)
    # Gamma derivation of y5(B,C) = [[B,C],[C,[B,C]]], B = x, C = y
    cw = lambda a, b: red(a + b + inv(a) + inv(b))
    B, C = 'x', 'y'
    g3 = cw(B, C); g4 = cw(C, g3); g5 = cw(g3, g4)
    grels = [B * 3, C * 3, (C + B) * 3, g3 * 3]
    tc = ProofTC(grels, maxcos=10000)
    order = tc.run()
    assert order == 81
    dG = tc.derive(g5)
    assert verify(g5, dG, tc.rels)
    sigma = {'x': yw(1), 'y': yw(2)}
    assert sub_word(g5, sigma) == y5.v, (sub_word(g5, sigma), y5.v)
    # derivations of sigma(rho_j) over rels
    s0 = [('x', 1, -1)]                                      # y1^3 = x y^3 X
    s1 = [('xx', 1, -1)]                                     # y2^3
    h = Elt(red(yw(0) + yw(1) + inv(yw(0)))).lmul_N(d_inv(dT0))  # = y2 y1
    assert h.value(rels) == red(yw(2) + yw(1))
    h3 = h * h * h                                            # v = y0 y1^3 y0^-1
    assert h3.v == red(yw(0) + yw(1) * 3 + inv(yw(0)))
    s2 = d_simplify([(red(yw(0) + 'x'), 1, -1)] + h3.n)
    k = Elt(yw(3)).lmul_N(dT(1))                              # = [y1, y2] = T1 y3
    assert k.value(rels) == cw(yw(1), yw(2))
    k3 = k * k * k
    assert k3.v == red(yw(3) * 3)
    s3 = d_simplify([('xxx', 1, -1)] + k3.n)
    sder = [s0, s1, s2, s3]
    for j in range(4):
        assert verify(sub_word(tc.rels[j], sigma), sder[j], rels), j
    dS = substitute(dG, sigma, sder)                          # derivation of y5.v
    assert verify(y5.v, dS, rels)
    d5 = d_simplify(dS + y5.n)                                # derivation of x^5 y x^-5
    assert verify(yw(5), d5, rels)
    dy = d_conj('XXXXX', d5)                                  # derivation of y
    d = d_simplify(d_inv(dy))                                 # derivation of Y = c
    return R, c, rels, d, dG, order


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else 'certificates'
    res = {}
    R, c, rels, d = deriv_L22_3()
    res['L22_3'] = (R, c, rels, d, None)
    R, c, rels, d, dG, order = deriv_L20_5()
    res['L20_5'] = (R, c, rels, d, dG)
    for name, (R, c, rels, d, dG) in res.items():
        ok = verify(c, d, rels)
        tot = sum(len(g) * 2 + len(rels[j]) for g, j, _ in d)
        print(name, 'R =', R, 'c =', c, 'relators', rels, 'atoms', len(d),
              'unreduced expansion length', tot, 'verify', ok)
        assert ok
        cert = {
            'format': 'round30-derivation-v1',
            'orbit': name, 'R': R, 'W': R, 'c': c,
            'relators': rels,
            'claim': 'c = prod_i g_i * r_{j_i}^{e_i} * g_i^-1 in the free group F2 = F(x,y); hence c = 1 in M3 = <x,y | W c, c^3>',
            'conventions': 'letters x,y; X = x^-1, Y = y^-1; atom [g, j, e] means g r_j^e g^-1 (r_j^-1 = formal inverse)',
            'atoms': [[g, j, e] for (g, j, e) in d],
        }
        if dG is not None:
            cert['gamma_derivation'] = {
                'group': '<B,C | B^3, C^3, (CB)^3, [B,C]^3> with B = x, C = y, [a,b] = a b a^-1 b^-1 (order 81)',
                'word': '[[B,C],[C,[B,C]]] reduced: xyyXYxYXyyxYXY',
                'relators': ['xxx', 'yyy', 'yxyxyx', 'xyXYxyXYxyXY'],
                'atoms': [[g, j, e] for (g, j, e) in dG]}
        with open(os.path.join(outdir, 'round30_levels_%s_m3deriv.json' % name), 'w') as f:
            json.dump(cert, f, indent=1)


if __name__ == '__main__':
    main()
