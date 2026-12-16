#!/usr/bin/env python3
"""Round 49 twfam: the type II cosets of Proposition B' (research/round-49-twfam.md, section 3.3), explored to a given
Stern-Brocot depth.  Computed exploration, NOT a certificate (the family is infinite).

For a word w with v = ab w primitive, (gam, dlt) = prim_basis(v), d0 = ab dlt, the type II cosets are the cosets of
psi = s o alpha_r^-1 with
  * r a primitive vector in the closed Farey interval B0 between d0 and v - d0 (the one containing v): the end points and
    all Stern-Brocot descendants (depth <= DEPTH; depth 0 = the two end points, depth 1 = v);
  * alpha_r = (x -> gam_r, y -> dlt_r), (gam_r, dlt_r) = prim_basis(r)  (so alpha_r(x) = c(r), ab = r);
  * s = (x -> x^e, y -> x^k y), e = +-1, k = 0..P-1 (representatives of Gamma \\ Gamma Stab(+-e1)).
By construction psi(c(r)) = x^e, so rho psi(c(r)) is elliptic of order P and the coset is of type II.  For each such psi
the script evaluates rho_P psi(w) = w(X_r(a^e, a^k b), Y_r(a^e, a^k b)) ((X_r, Y_r) = alpha_r^-1) and tests
rho_P psi(w) ~ rho_P(c_P)^{+-1}; hits are grouped modulo Gamma_P (exact membership, round45 in_gamma).
Sanity: for w_min = xYXXXYxxx (c5) and P = 5 the four (i)-cosets found by Round 47 (all of type II by Lemma B) must
appear.
usage: python3 round49_twfam_type2.py TAG P DEPTH      (TAG: m344, m504, w658, wmin)
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, ab, inv
from round46_twfam_gbar import prim_basis, inverse_aut, check_inverse
from round45_twfam_funnel import in_gamma, mmul, minv
import round49_twfam_p7theory as T7


def word(tag):
    if tag == 'wmin':
        return 'xYXXXYxxx'
    if tag == 'w658':
        for ln in open(os.path.join(HERE, '..', 'results', 'round40_twcase_witness.txt')):
            if ln.startswith('w = '):
                return cred(ln.split()[2])
    Lw = {'m344': 344, 'm504': 504}[tag]
    for ln in open(os.path.join(HERE, '..', 'results', 'round41_twfam_short.txt')):
        ln = ln.strip()
        if ln and not ln.startswith('#') and len(ln.split()[-1]) == Lw:
            return cred(ln.split()[-1])


def sb_points(L, R, depth):
    """primitive vectors of the closed Farey interval between the neighbours L and R, Stern-Brocot depth <= depth"""
    out = [(L, 0), (R, 0)]

    def rec(a, b, d):
        if d > depth:
            return
        m = (a[0] + b[0], a[1] + b[1])
        out.append((m, d))
        rec(a, m, d + 1)
        rec(m, b, d + 1)
    rec(L, R, 1)
    return out


def main():
    tag, P, depth = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    T7.P = P
    T7.TGT = None
    w = word(tag)
    v = ab(w)
    gam, dlt = prim_basis(v)
    d0 = ab(dlt)
    L, R = d0, (v[0] - d0[0], v[1] - d0[1])
    assert abs(L[0] * R[1] - L[1] * R[0]) == 1 and (L[0] + R[0], L[1] + R[1]) == v
    pts = sb_points(L, R, depth)
    tgt = T7.target()
    print(f'# type2 {tag} P = {P}: |w| = {len(w)}, v = {v}, d0 = {d0}, B0 = [{L}, {v}, {R}]; target length {tgt[2]}; '
          f'{len(pts)} points r (depth <= {depth}), {2 * P} representatives s each')
    a = [1]
    hits, mins = [], {}
    for (r, d) in pts:
        gr, dr = prim_basis(r)
        Xr, Yr = inverse_aut((gr, dr))
        assert check_inverse((gr, dr), (Xr, Yr))
        Ar = (ab(gr)[0], ab(dr)[0], ab(gr)[1], ab(dr)[1])          # (a, b, c, d): columns ab gam_r, ab dlt_r
        for e in (1, -1):
            for k in range(P):
                ax = T7.gpow(a, e)
                by = T7.mul(T7.gpow(a, k), [0])
                gx, gy = T7.evalw(Xr, ax, by), T7.evalw(Yr, ax, by)
                W = T7.evalw(w, gx, gy)
                ln = T7.tlen(W)
                mins[d] = min(mins.get(d, 10 ** 9), ln)
                if T7.is_hit(W):
                    Ms = (e, k, 0, 1)
                    M = mmul(Ms, minv(Ar))
                    hits.append((r, d, e, k, M))
    for d in sorted(mins):
        print(f'#   depth {d}: min ||rho psi(w)|| = {mins[d]}')
    classes = []
    for (r, d, e, k, M) in hits:
        for cl in classes:
            if in_gamma(mmul(M, minv(cl[0])), P):
                cl[1].append((r, d, e, k))
                break
        else:
            classes.append([M, [(r, d, e, k)]])
    print(f'# type2 {tag} P = {P}: {len(hits)} hits (rho psi(w) ~ rho(c_P)^+-1) in {len(classes)} classes modulo Gamma_{P}')
    for M, lst in classes:
        print(f'#   Gamma {M}: {len(lst)} (r, depth, e, k), first {lst[:3]}')


if __name__ == '__main__':
    main()
