#!/usr/bin/env python3
"""Round 51 twfam (research/round-51-twfam.md, section 3): the box-free pipeline for one word w of W_t.

For P = 5 and P = 7 every coset of Gamma_P \\ GL_2(Z) is a core coset or lies in a funnel (R45 Proposition F; R49 for
P = 7).  This program
  1. checks membership of w in W_t (R38's keys: w in C_5 and phi(w) in C_5, phi = (yxx, x)), Whitehead-minimality,
     ab w (type A: +-(7, 3), type B: +-(3, 1)) and s* = max over the 8 orderings of the number of sign changes;
  2. evaluates every core coset (P = 5: the 28 cosets of R45, deduplicated by exact Gamma_5-membership; P = 7: the
     48 (edge, ordering) pairs of R49) and lists the (i)-cosets (rho_P psi(w) ~ rho_P(c_P)^{+-1}) with their matrices;
  3. bounds every funnel coset from below with the block automaton of round51_twfam_fullfsm.py (Proposition PQ* and
     Lemma C): the {1,2}-funnel and the inversion funnel {2,5/2} for P = 5, the {1,2}-, {2,3}- and the inversion funnel
     {3,7/2} for P = 7 (words S(eps w) resp. L S'(eps w), exact evaluation up to depth d0, the automaton beyond).
If every funnel bound exceeds the target length (34 resp. 22), the (i)-cosets of w are exactly the core ones listed.

usage: python3 round51_twfam_member.py WORDFILE_OR_TAG [label]
(WORDFILE: the last token of the first non-comment line is the word)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv, apply, ab, wmin
from round38_twinf_partners import fullkey, KEY, c0 as C7, c1 as C5
from round45_twfam_funnel import in_gamma, mmul, minv, CORE_WORDS, EPS_AUT
from round47_twfam_effc5 import matrix
import round49_twfam_p7theory as T7
import round51_twfam_fullfsm as F


def core5(w):
    """the 28 core cosets for P = 5 (R45), deduplicated modulo Gamma_5; returns [(M, imgx, imgy, length, hit)]"""
    T7.P = 5
    T7.TGT = None
    reps = []
    for name, (Lw, Uw) in CORE_WORDS.items():
        for en, (sx, sy) in EPS_AUT.items():
            imgx = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sx]
            imgy = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sy]
            M = matrix(imgx, imgy)
            if any(in_gamma(mmul(M, minv(R)), 5) for R, _, _ in reps):
                continue
            reps.append((M, imgx, imgy))
    out = []
    for M, ix, iy in reps:
        g = T7.evalw(w, T7.rho(ix), T7.rho(iy))
        out.append((M, ix, iy, T7.tlen(g), T7.is_hit(g)))
    return out


def core7(w):
    T7.P = 7
    T7.TGT = None
    out = []
    for nm, (c1, c2) in T7.CORE.items():
        for (X, Y) in T7.orderings(c1, c2):
            g = T7.evalw(w, T7.rho(X), T7.rho(Y))
            out.append((matrix(X, Y), X, Y, T7.tlen(g), T7.is_hit(g)))
    return out


def classes(hits, P):
    """group hit matrices into Gamma_P-classes"""
    cl = []
    for M in hits:
        for c in cl:
            if in_gamma(mmul(M, minv(c[0])), P):
                c.append(M)
                break
        else:
            cl.append([M])
    return cl


def main():
    arg = sys.argv[1]
    label = sys.argv[2] if len(sys.argv) > 2 else arg
    w = F.word(arg)
    n = len(w)
    m_ = wmin(w)
    phi = ('yxx', 'x')
    inC5 = fullkey(5, w) == KEY[5]
    phiC5 = fullkey(5, cred(apply(phi, w))) == KEY[5]
    v = ab(w)
    typ = 'A' if tuple(abs(t) for t in v) == (7, 3) else ('B' if tuple(abs(t) for t in v) == (3, 1) else '?')
    ss = F.sstar(w)
    print(f'# member {label}: |w| = {n}, Whitehead-minimal length {len(m_[0])}, ab w = {v} (type {typ}), '
          f'w in C_5: {inC5}, phi(w) in C_5: {phiC5}, s* = {ss}')
    ok_all = True
    for P in (5, 7):
        cs = core5(w) if P == 5 else core7(w)
        hits = [c for c in cs if c[4]]
        cl = classes([c[0] for c in hits], P)
        mn = min(c[3] for c in cs)
        print(f'#   P = {P}: core {len(cs)} {"cosets" if P == 5 else "(edge, ordering) pairs"}, min length {mn}, (i)-hits '
              f'{len(hits)} in {len(cl)} Gamma_{P}-classes: ' + '; '.join(f'M = {c[0]} (x -> {h[1]}, y -> {h[2]})'
                                                                       for c, h in zip(cl, [next(hh for hh in hits if hh[0] == c[0]) for c in cl])))
        tops = ['12', 'inv'] if P == 5 else ['12', '23', 'inv']
        for top in tops:
            for (k, d0) in ((3, 0), (4, 0), (3, 2), (4, 2), (5, 3)):   # refinements: more end letters, later start
                F.KK, F.TT, F.MIND0 = k, 2 * k + 1, d0
                ok, lb, mn0 = F.cmd_bfsm(arg, P, top)
                if ok:
                    break
            ok_all &= ok
    print(f'# member {label}: {"DECIDED: the (i)-cosets are exactly the core ones listed (P = 5, 7)" if ok_all else "NOT DECIDED (see the funnel lines)"}')


if __name__ == '__main__':
    main()
