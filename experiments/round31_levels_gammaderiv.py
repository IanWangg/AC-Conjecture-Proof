#!/usr/bin/env python3
"""Round 31 (levels): structural derivations of c = 1 in M_3 = <x,y | W c, c^3> for witnesses whose
Reidemeister-Schreier relation, after reducing exponents mod 3, is a 'commutator recursion'
    a_{i+2} = REC(a_i, a_{i+1}),   a_i = t^i L t^-i  (c = L^{+-1}, t the other letter),
for which the frame group  Gamma_f = <B, C | B^3, C^3, P(B,C)^3, REC(B,C)^3>  (B = a_1, C = a_2, P the
'backward' relation: P(a_1, a_2) is a conjugate of a_1^{+-1} by a_0) is finite and kills
a_5 = REC(a_3, a_4) (computed by the proof-producing Todd-Coxeter of round30_levels_deriv).
This generalizes Round 30's L20_5 derivation (round30_levels_m3deriv.deriv_L20_5).
Steps (all exact in F2, every step verified):
  1. U = W c with L-exponents reduced mod 3 (syllable_mod), with a derivation of U;
  2. a cyclic rotation and t-shift of U is T = F(a_0, a_1) a_2^eps  (a_2 occurs once);
  3. a_3, a_4, a_5 as elements 'word * derivation' (class Elt);
  4. Gamma_f derivation of REC-iterate g5(B,C), substituted B -> a_1, C -> a_2;
  5. c = (t^-5 a_5 t^5)^{+-1}.
Usage: python3 -B round31_levels_gammaderiv.py W c OUT.json [ORBIT]
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round30_levels_deriv import red, inv, INV, Elt, d_inv, d_simplify, d_conj, verify, ProofTC, substitute, sub_word
from round30_levels_m3deriv import syllable_mod


def rs_letters(w, L, t):
    h = 0; out = []
    for ch in w:
        if ch.lower() == t:
            h += 1 if ch == t else -1
        else:
            out.append((h, 1 if ch == L else -1))
    return out, h


def main():
    W, c, out = sys.argv[1], sys.argv[2], sys.argv[3]
    orbit = sys.argv[4] if len(sys.argv) > 4 else '?'
    m = 3
    L = c.lower(); t = 'y' if L == 'x' else 'x'; T_ = t.upper()
    sign = 1 if c == L else -1                  # L^3 = r1^sign  (r1 = c^3)
    rels = [red(W + c), c * 3]
    tp = lambda k: t * k if k >= 0 else T_ * (-k)
    aw = lambda i: red(tp(i) + L + tp(-i))
    # 1. reduce mod 3
    e = syllable_mod(rels[0], L, 3, (1, sign))
    assert e.value(rels) == rels[0]
    U = e.v
    dU = d_simplify([('', 0, 1)] + d_inv(e.n))
    assert verify(U, dU, rels)
    # 2. rotation + shift to T = F(a0,a1) a2^eps
    found = None
    for k in range(len(U)):
        g = inv(U[:k])                                   # rotation = g U g^-1
        Uk0 = red(U[k:] + U[:k])
        dUk0 = d_conj(g, dU)
        e2 = syllable_mod(Uk0, L, 3, (1, sign))          # re-reduce exponents mod 3 after rotation
        Uk = e2.v
        dUk = d_simplify(dUk0 + d_inv(e2.n))
        assert verify(Uk, dUk, rels)
        lets, h = rs_letters(Uk, L, t)
        assert h == 0
        st = []
        for a in lets:
            if st and st[-1][0] == a[0] and st[-1][1] == -a[1]:
                st.pop()
            else:
                st.append(a)
        if not st:
            continue
        idx = [i for i, _ in st]
        top = max(idx)
        if idx.count(top) == 1 and idx[-1] == top and set(idx) <= {top, top - 1, top - 2}:
            found = (k, Uk, dUk, st, top); break
    assert found, 'no rotation of the mod-3 relator has the recursion shape'
    k, Uk, dUk, st, top = found
    s = 2 - top
    Tw = red(tp(s) + Uk + tp(-s))
    dT0 = d_conj(tp(s), dUk)
    assert verify(Tw, dT0, rels)
    F = [(i + s, ex) for (i, ex) in st[:-1]]
    eps = st[-1][1]
    assert all(i in (0, 1) for i, _ in F)
    Fw = lambda u, v: red(''.join((u if i == 0 else v) if ex > 0 else inv(u if i == 0 else v) for i, ex in F))
    assert red(Fw(aw(0), aw(1)) + (aw(2) if eps > 0 else inv(aw(2)))) == Tw
    # REC(u, v) as a word: a2 = F^-1 (eps = +1) or F (eps = -1)
    REC = (lambda u, v: inv(Fw(u, v))) if eps > 0 else (lambda u, v: Fw(u, v))
    dT = lambda i: d_conj(tp(i), dT0)
    def FE(Eu, Ev):
        r = Elt('')
        for i, ex in F:
            E = Eu if i == 0 else Ev
            r = r * (E if ex > 0 else E.inverse())
        return r
    def rec_elt(Eu, Ev, i):
        """Elt with value a_{i+2}, given Elts with values a_i, a_{i+1}"""
        if eps < 0:      # T_i = F_i a^-1  =>  a = T_i^-1 F_i
            return FE(Eu, Ev).lmul_N(d_inv(dT(i)))
        else:            # T_i = F_i a     =>  a = F_i^-1 T_i
            return FE(Eu, Ev).inverse() * Elt('', dT(i))
    E = {i: Elt(aw(i)) for i in (0, 1, 2)}
    E2r = rec_elt(E[0], E[1], 0)
    assert E2r.value(rels) == aw(2)
    E3 = rec_elt(E[1], E[2], 1); assert E3.value(rels) == aw(3)
    E4 = rec_elt(E[2], E3, 2); assert E4.value(rels) == aw(4)
    E5 = rec_elt(E3, E4, 3); assert E5.value(rels) == aw(5)
    # 3. frame group words in (B, C) = (x, y) of the derivation module
    B, C = 'x', 'y'
    g3 = REC(B, C); g4 = REC(C, g3); g5 = REC(g3, g4)
    # backward relation P: P(a1, REC(a0,a1)) must be a conjugate of a1^{+-1}
    Pw = None
    import itertools
    cands = [''.join(q) for n in (2, 3) for q in itertools.product('xXyY', repeat=n)]
    cands = [q for q in cands if red(q) == q and ('y' in q or 'Y' in q)]
    for cand in cands:
        wa = red(''.join({'x': aw(1), 'X': inv(aw(1)), 'y': REC(aw(0), aw(1)), 'Y': inv(REC(aw(0), aw(1)))}[ch] for ch in cand))
        # cyclic core
        cc = wa
        while len(cc) > 1 and cc[0] == INV[cc[-1]]:
            cc = cc[1:-1]
        if cc in (L, INV[L]):
            Pw = cand; break
    assert Pw, ('no backward conjugate relation found', Tw, eps, g3)
    grels = [B * 3, C * 3, Pw * 3, g3 * 3]
    tc = ProofTC(grels, maxcos=20000)
    order = tc.run()
    dG = tc.derive(g5)
    assert verify(g5, dG, tc.rels)
    sigma = {'x': aw(1), 'y': aw(2)}
    assert sub_word(g5, sigma) == E5.v, (sub_word(g5, sigma), E5.v)
    def cube_atom(wv):
        """wv = g L^{+-3} g^-1 (reduced): one atom"""
        n = (len(wv) - 3) // 2
        gg, core = wv[:n], wv[n:n + 3]
        assert red(gg + core + inv(gg)) == wv and core in (L * 3, INV[L] * 3), wv
        return (gg, 1, sign if core == L * 3 else -sign)
    s0 = [cube_atom(red(aw(1) * 3))]
    s1 = [cube_atom(red(aw(2) * 3))]
    # P(a1, a2)^3 via the recursion at i = 0
    PE = Elt('')
    for ch in Pw:
        PE = PE * {'x': E[1], 'X': E[1].inverse(), 'y': E2r, 'Y': E2r.inverse()}[ch]
    P3 = PE * PE * PE
    s2 = d_simplify([cube_atom(P3.v)] + P3.n)
    # REC(a1, a2)^3 = a3^3 via the recursion at i = 1
    K = rec_elt(E[1], E[2], 1)
    K3 = K * K * K
    # K.value = a3, K.v = REC(a1,a2) word
    assert K.v == sub_word(g3, sigma)
    s3w = sub_word(tc.rels[3], sigma)
    # derivation of s3w = K.v^3: value(K3) = a3^3 = (cube atom), K3.v = s3w  => s3w = a3^3 * expand(K3.n)^-1
    a3c = [cube_atom(red(aw(3) * 3))]
    assert red(K3.v) == s3w
    s3 = d_simplify(a3c + d_inv(K3.n))
    sder = [s0, s1, s2, s3]
    for j in range(4):
        assert verify(sub_word(tc.rels[j], sigma), sder[j], rels), j
    dS = substitute(dG, sigma, sder)
    assert verify(E5.v, dS, rels)
    d5 = d_simplify(dS + E5.n)
    assert verify(aw(5), d5, rels)
    dL = d_conj(tp(-5), d5)                       # derivation of L
    assert verify(L, dL, rels)
    d = dL if c == L else d_simplify(d_inv(dL))
    ok = verify(c, d, rels)
    tot = sum(2 * len(gg) + len(rels[j]) for gg, j, _ in d)
    print(orbit, 'W', W, 'c', c, 'T =', Tw, 'eps', eps, 'REC(B,C) =', g3, 'P =', Pw, '|Gamma_f| =', order,
          'atoms', len(d), 'unreduced length', tot, 'verify', ok)
    assert ok
    cert = {'format': 'round30-derivation-v1', 'orbit': orbit, 'W': W, 'c': c, 'm': m, 'relators': rels,
            'claim': 'c = prod_i g_i * r_{j_i}^{e_i} * g_i^-1 in F2; hence c = 1 in M_3 = <x,y | W c, c^3> (M_3 cyclic)',
            'conventions': 'letters x,y; X = x^-1, Y = y^-1; atom [g, j, e] means g r_j^e g^-1',
            'method': 'Reidemeister-Schreier commutator recursion + frame group of order %d (round31_levels_gammaderiv.py)' % order,
            'recursion': {'T': Tw, 'eps': eps, 'REC(B,C)': g3, 'P': Pw, 'frame_relators': grels, 'frame_order': order},
            'atoms': [[gg, j, ee] for (gg, j, ee) in d]}
    json.dump(cert, open(out, 'w'), indent=0)


if __name__ == '__main__':
    main()
