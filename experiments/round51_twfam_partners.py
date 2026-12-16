#!/usr/bin/env python3
"""Round 51 twfam: the T(2,5)-partners of a member of W_t, coset class by coset class, for ANY member (type A or B).

This is Round 48's experiments/round48_twfam_partners.py (R44 Theorem C, part B, applied to explicit representatives of
the four (i)-coset classes Gamma I, Gamma diag(-1,1), Gamma (2,1;1,0), Gamma (-2,-1;-1,0)) with the word read from the
command line, so that type B members (ab w = +-(3,1)) can be run.  For each class: condition (i) (necklace of
rho0 psi0(w) = that of rho0(c5)^eps), condition (ii) of Theorem C, the predicted coincidence psi checked on the LITERAL
word psi(w) (R38 fullkey: psi(w) in C_5), the partner t = psi^-1(T) and psi(t) ~ T^{+-1}, and the frame.
Usage: python3 round51_twfam_partners.py TAG [TAG ...]    TAG = m344 | m504 | w658 | FILE:path (last token of the
first non-comment line)
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
_argv = sys.argv
sys.argv = [sys.argv[0]]                      # round44_twfam_coset reads its own arguments at import time
import round44_twfam_coset as C
sys.argv = _argv
from round36_peak_wh import red, cred, inv, apply, ab, ccanon
from round36_peak_wh import mat as fmat
from round38_twinf_partners import fullkey, KEY, dleft, TH
import round51_twfam_fullfsm as F

C.MTH5 = fmat(TH[5])
P = 5
REPS = {
    'Gamma I':             (('x', 'y'), ('x', 'y')),
    'Gamma diag(-1,1)':    (('X', 'y'), ('X', 'y')),
    'Gamma (2,1;1,0)':     (('yxx', 'x'), ('y', 'xYY')),
    'Gamma (-2,-1;-1,0)':  (('YXX', 'X'), ('Y', 'yyX')),
}


def run(tag, keys):
    w = cred(F.word(tag))
    abw = ab(w)
    if fullkey(P, w) != KEY[P]:
        print(f'[{tag}] NOT in C_5')
        return False
    print(f'[{tag}] |w| = {len(w)}, ab(w) = {abw}, w in C_5 (fullkey): True')
    allok, partners = True, {}
    for name, (Fp, Ip) in REPS.items():
        assert red(apply(Fp, apply(Ip, 'x'))) == 'x' and red(apply(Fp, apply(Ip, 'y'))) == 'y', name
        M = C.ab_mat(*Fp)
        u = (M[0] * abw[0] + M[1] * abw[1], M[2] * abw[0] + M[3] * abw[1])
        Gp = (C.g_eval(Fp[0], C.AX, C.BY), C.g_eval(Fp[1], C.AX, C.BY))
        nk = C.rot_canon(C.g_necklace(C.g_eval(w, Gp[0], Gp[1])))
        eps = 1 if nk == keys[1] else (-1 if nk == keys[-1] else 0)
        if eps == 0:
            print(f'   {name}: M = {M}: condition (i) FAILS')
            allok = False
            continue
        u0, N = C.reduce_vec(u, P)
        assert C.mmul(N, (u0[0], 0, u0[1], 0))[0::2] == u
        assert C.in_F(P, *u0)
        num = eps - (2 * u0[0] - P * u0[1])
        if u0[1] == 0 or num % (2 * P * u0[1]) != 0:
            print(f'   {name}: M = {M}, eps = {eps}, u = {u}, u0 = {u0}: condition (ii) fails, no coincidence')
            continue
        k = num // (2 * P * u0[1])
        lam = C.rowmul(C.rowmul((2, -P), C.TP(P, k)), C.minv(N))
        wd = C.gamma_word(lam, P)
        assert wd is not None
        sig, h, tw = ('x', 'y'), (1, 0, 0, 1), C.TWORD
        for ty, e in wd:
            lift = ('x', 'x' * (e * P) + 'y' if e > 0 else 'X' * (-e * P) + 'y') if ty == 'T' else \
                   ('y' * (2 * e) + 'x' if e > 0 else 'Y' * (-2 * e) + 'x', 'y')
            liftinv = ('x', 'X' * (e * P) + 'y' if e > 0 else 'x' * (-e * P) + 'y') if ty == 'T' else \
                      ('Y' * (2 * e) + 'x' if e > 0 else 'y' * (-2 * e) + 'x', 'y')
            sig = (apply(sig, lift[0]), apply(sig, lift[1]))
            tw = apply(liftinv, tw)
            h = C.mmul(h, C.TP(P, e) if ty == 'T' else C.L2(e))
        assert C.ab_mat(*sig) == h and C.rowmul((2, -P), h) == lam
        psi = (red(apply(sig, Fp[0])), red(apply(sig, Fp[1])))
        Mpsi = C.ab_mat(*psi)
        lit = fullkey(P, cred(apply(psi, w))) == KEY[P]
        t = ccanon(cred(apply(Ip, tw)))
        pt = ccanon(cred(apply(psi, t)))
        okT = pt in (ccanon(C.TWORD), ccanon(inv(C.TWORD)))
        fr = dleft(C.mmul(C.mmul(C.minv(C.MTH5), Mpsi), C.MTH5))
        allowed = fr == dleft((1, 0, 0, 1))
        allok &= lit and okT
        tcls = min(ccanon(t), ccanon(inv(t)))
        partners.setdefault(tcls, []).append((name, fr, allowed))
        print(f'   {name}: M = {M}, eps = {eps}, u = {u}, u0 = {u0}, k = {k}, lambda = {lam}; transporter '
              f'mu(psi) = {Mpsi}, psi(w) in C_5 (literal fullkey): {lit}; partner t = {t} (|t| = {len(t)}), '
              f'psi(t) ~ T^(+-1): {okT}; frame {fr}{" (allowed, = D)" if allowed else " (NOT in D)"}')
    print(f'[{tag}] partners up to conjugacy and inversion: {len(partners)}')
    for tcls, lst in partners.items():
        print(f'   {tcls}: from {[x[0] for x in lst]}, frames {sorted(set(x[1] for x in lst))}')
    return allok


def main():
    cneck = C.g_necklace(C.g_eval(C.c1, C.AX, C.BY))
    keys = {1: C.rot_canon(cneck), -1: C.rot_canon(C.g_necklace(C.g_inv(C.g_eval(C.c1, C.AX, C.BY))))}
    allok = True
    for tag in sys.argv[1:]:
        allok &= run(tag, keys)
    print('ALL OK' if allok else 'FAILURES')


if __name__ == '__main__':
    main()
