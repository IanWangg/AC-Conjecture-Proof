#!/usr/bin/env python3
"""Round 44 twfam: bounded search for non-filling members (research/round-44-twfam.md section 1.5, Proposition D; superseded by the certificate of Proposition D').

A word w is non-filling if it is conjugate into H_p = <p, q p q^-1> for a basis (p, q) of F2.  Every element of H_p has
abelianisation in Z ab(p).  A member of W_t has ab(w) = (-7, -3), which is primitive, so the only candidate is the
primitive class with ab(p) = (7, 3) (Nielsen: unique up to conjugacy and inversion), p = xxxyxxyxxy, q = xxy, and
w must have exponent sum -1 in the free basis P1 = p, P2 = q p q^-1 of H_p.  Then chi(w) = 1 and chi(phi(w)) = 1, so by
Lemma K:  w in W_t  <=>  necklace(rho0(w)) = necklace(rho0(c))  and  necklace(rho0(phi(w))) = necklace(rho0(c)).
Mode 'c5' does the same for the class C_5 alone with ab = (-2, -1) (p = yxx, ab (2, 1)), the case of c_5 itself.
This is a bounded search over reduced words in P1, P2 of length <= L: a negative result is not a proof of filling.
Usage: python3 round44_twfam_nonfill.py L [L_c5]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ab
from round38_twinf_partners import c1, fullkey, KEY

P = 5
L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
LC = int(sys.argv[2]) if len(sys.argv) > 2 else L
PHI = ('yxx', 'x')


def push(st, g, e):
    m = P if g == 0 else 2
    e %= m
    if e == 0:
        return
    if st and st[-1][0] == g:
        ne = (st[-1][1] + e) % m
        if ne == 0:
            st.pop()
        else:
            st[-1] = (g, ne)
    else:
        st.append((g, e))


def gbar(word):
    st = []
    for ch in word:
        push(st, 0 if ch in 'xX' else 1, 1 if ch in 'xy' else -1)
    return tuple(st)


def gmul(u, v):
    st = list(u)
    for g, e in v:
        push(st, g, e)
    return tuple(st)


def ginv(u):
    return tuple((g, (-e) % (P if g == 0 else 2)) for g, e in reversed(u))


def necklace(u):
    sy = list(u)
    while len(sy) >= 2 and sy[0][0] == sy[-1][0]:
        g = sy[0][0]
        m = P if g == 0 else 2
        e = (sy[0][1] + sy[-1][1]) % m
        st = [(g, e)] if e else []
        for s in sy[1:-1]:
            push(st, *s)
        sy = st
    seq = tuple(e for g, e in sy if g == 0)
    return min(seq[i:] + seq[:i] for i in range(len(seq))) if seq else seq


def search(name, p, q, target_sum, Lmax, use_phi):
    P1, P2 = p, red(q + p + inv(q))
    gens = {'A': P1, 'a': inv(P1), 'B': P2, 'b': inv(P2)}
    keyc = necklace(gbar(c1))
    im = {k: gbar(v) for k, v in gens.items()}
    imf = {k: gbar(apply(PHI, v)) for k, v in gens.items()}
    INVL = {'A': 'a', 'a': 'A', 'B': 'b', 'b': 'B'}
    SUM = {'A': 1, 'a': -1, 'B': 1, 'b': -1}
    nb_c = len(keyc)
    stats = {'words': 0, 'sum_ok': 0, 'nb_ok': 0, 'hit1': 0, 'hits': []}
    # DFS over reduced words with prefix images
    stack = [('', (), (), 0)]
    while stack:
        wd, g1, g2, s = stack.pop()
        if wd:
            stats['words'] += 1
            if s == target_sum:
                stats['sum_ok'] += 1
                n1 = necklace(g1)
                if len(n1) == nb_c:
                    stats['nb_ok'] += 1
                    if n1 == keyc:
                        stats['hit1'] += 1
                        ok = True
                        if use_phi:
                            ok = necklace(g2) == keyc
                        if ok:
                            stats['hits'].append(wd)
        if len(wd) == Lmax:
            continue
        for ch in 'AaBb':
            if wd and INVL[ch] == wd[-1]:
                continue
            stack.append((wd + ch, gmul(g1, im[ch]), gmul(g2, imf[ch]) if use_phi else (), s + SUM[ch]))
    print(f'[{name}] p = {p}, q = {q}, ab(p) = {ab(p)}; reduced words in P1 = p, P2 = q p q^-1 of length <= {Lmax}: '
          f'{stats["words"]}; exponent sum {target_sum}: {stats["sum_ok"]}; with {nb_c} b-syllables: {stats["nb_ok"]}; '
          f'necklace of rho0(w) = that of rho0(c): {stats["hit1"]}; full hits'
          f'{" (also phi(w))" if use_phi else ""}: {len(stats["hits"])}')
    for h in stats['hits'][:20]:
        w = cred(apply((P1, P2), h.replace('A', 'x').replace('a', 'X').replace('B', 'y')
                                 .replace('b', 'Y')))
        lit = fullkey(P, w) == KEY[P] and (not use_phi or fullkey(P, cred(apply(PHI, w))) == KEY[P])
        print(f'   hit {h}: |w| = {len(w)}, ab(w) = {ab(w)}, literal Lemma K check {lit}: w = {w}')
    return stats


if __name__ == '__main__':
    print(f'# python3 experiments/round44_twfam_nonfill.py {L} {LC}')
    search('W_t members, ab (-7,-3)', 'xxxyxxyxxy', 'xxy', -1, L, True)
    search('C_5 alone, ab (-2,-1)', 'yxx', 'x', -1, LC, False)
