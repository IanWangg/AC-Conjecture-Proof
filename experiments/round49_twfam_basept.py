#!/usr/bin/env python3
"""Round 49 twfam: the base-point lemma (research/round-49-twfam.md, section 3), checked against all recorded hits.

Setting (Rounds 46-48).  w = w'(gam, dlt) with ab gam = v = ab w; for a primitive u = (m, n) the code's Christoffel
basis (gam_u, dlt_u) has ab dlt_u = d_u (round47_twfam_xorbit.c / round48_twfam_fastcert.c `basis`), and the twist orbit
is psi_k : gam -> gam_u, dlt -> dlt_u^s gam_u^k, so the *frame* of the occurrence (u, s, k) is (u, d), d = s d_u + k u
= ab psi_k(dlt).  A coset C = Gamma M has the frames N M (v, d0) (N in Gamma, d0 = ab dlt).  Base point: (s, k) in
{(+1, 0), (-1, 1)}.

Lemma (proved in the report): for |n_u| >= 2, (s, k) is a base point  <=>  0 < n_d / n_u < 1  <=>  infinity lies in the
open arc of the projective line between d and u - d that does not contain u  <=>  u is the youngest vertex (largest
|denominator|) of the Farey triangle {d, u, u - d}.  Consequently, with B(C) := the closed arc from d through u to
u - d of any one frame of C:  every occurrence of C (any u, s, k) is a base point with |n_u| >= 2  iff  no point of
Gamma.infinity lies in N.B for the frame N M (v, d0) ... i.e. iff Gamma.infinity does not meet B(C) ('type I').
Type I is decided by reducing the arc B with the mirror reflections of Gamma (Round 45, Proposition F): an arc inside the
component ((P - sqrt(P^2 - 2P))/2, (P + sqrt(P^2 - 2P))/2) of the domain of discontinuity that contains the free side
[1, P/2] (its end points are the fixed points of the hyperbolic m2 m3) is type I; an arc containing infinity, 0 or an end
point of that component is type II.

usage: python3 round49_twfam_basept.py all WD       (members: all 1,159 Round 48 hits; c5 / w_min: all 152 Round 47 hits)
"""
import sys, os, gzip, math
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round45_twfam_funnel import in_gamma

P = 5


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def d_of(m, n):
    """the code's d_u (basis(): dlt = c(mL, nL), p nL - q mL = 1, 0 < nL <= q; signs of m, n applied)"""
    p, q = abs(m), abs(n)
    if p == 1 and q == 0:
        mL, nL = 0, 1
    elif p == 0 and q == 1:
        mL, nL = 1, 0
    else:
        g, a, b = egcd(p, q)
        nL = a % q
        if nL == 0:
            nL = q
        mL = (p * nL - 1) // q
        if q == 1:
            nL, mL = 1, p - 1
    return (-mL if m < 0 else mL, -nL if n < 0 else nL)


def slope(vv):
    m, n = vv
    return None if n == 0 else Fr(m, n)


def lt(a, b):                  # order on R u {inf}, inf largest
    if a is None:
        return False
    if b is None:
        return True
    return a < b


def cyc(a, b, c):              # True iff a, b, c distinct and in cyclic (increasing) order on the circle
    return (lt(a, b) and lt(b, c)) or (lt(b, c) and lt(c, a)) or (lt(c, a) and lt(a, b))


def in_arc(al, mu, be, x):
    """x in the closed arc from al to be that contains mu (al, mu, be distinct)"""
    if x == al or x == be:
        return True
    return cyc(al, x, be) == cyc(al, mu, be)


def refl(name, z):
    if name == 'm1':
        return None if z is None else -z
    if name == 'm2':
        return None if z is None else P - z
    if z is None:
        return Fr(1, 2)
    if 2 * z - 1 == 0:
        return None
    return z / (2 * z - 1)


def arc_type(al, mu, be, maxit=10000):
    """'I' if Gamma.inf misses the closed arc (al -> be through mu), 'II' otherwise (see module docstring)"""
    xm, xp = (P - math.sqrt(P * P - 2 * P)) / 2, (P + math.sqrt(P * P - 2 * P)) / 2   # fixed points of m2 m3
    for _ in range(maxit):
        if in_arc(al, mu, be, None) or in_arc(al, mu, be, Fr(0)):
            return 'II'
        pts = [al, mu, be]
        # the arc avoids inf and 0, so it is an interval [lo, hi] of R
        lo, hi = min(al, be), max(al, be)
        if xm < lo and hi < xp:
            return 'I'
        if lo < xm < hi or lo < xp < hi:
            return 'II'
        if hi < 0:
            nm = 'm1'
        elif lo > 0 and hi < 1:
            nm = 'm3'
        elif lo > Fr(P, 2):
            nm = 'm2'
        else:
            raise RuntimeError(f'arc reduction: unexpected arc [{lo}, {hi}]')
        al, mu, be = (refl(nm, z) for z in pts)
    raise RuntimeError('arc reduction did not terminate')


def read_hits(path):
    op = gzip.open if path.endswith('.gz') else open
    out = []
    with op(path, 'rt') as f:
        for line in f:
            if line.startswith('H '):
                t = line.split()
                m, n, s, k = int(t[1]), int(t[2]), int(t[3]), int(t[4])
                M = tuple(int(z) for z in t[7][2:].split(','))
                out.append((m, n, s, k, M))
    return out


def mat_apply(M, vv):
    a, b, c, d = M
    return (a * vv[0] + b * vv[1], c * vv[0] + d * vv[1])


def analyse(tag, hits, v, d0):
    nb = nnb = bad = 0
    classes = {}                           # class representative matrix -> list of hits
    reps = []
    for (m, n, s, k, M) in hits:
        u = (m, n)
        du = d_of(m, n)
        d = (s * du[0] + k * m, s * du[1] + k * n)
        # the frame recorded by the matrix must be (M v, M d0)
        if mat_apply(M, v) != u or mat_apply(M, d0) != d:
            bad += 1
            print(f'FRAME MISMATCH {tag} {m} {n} {s} {k} {M}')
            continue
        base = (s, k) in ((1, 0), (-1, 1))
        r = Fr(d[1], n) if n != 0 else None
        crit = r is not None and abs(n) >= 2 and 0 < r < 1
        al, mu, be = slope(d), slope(u), slope((u[0] - d[0], u[1] - d[1]))
        inf_out = not in_arc(al, mu, be, None)        # infinity in the open arc (d, u - d) not containing u
        if base != crit or crit != inf_out:
            bad += 1
            print(f'CRITERION MISMATCH {tag} {m} {n} {s} {k}: base {base} ratio {r} inf_outside_B {inf_out}')
        nb += base
        nnb += not base
        # class of the hit modulo Gamma
        for i, R in enumerate(reps):
            a, b, c, dd = R
            det = a * dd - b * c
            Ri = (dd * det, -b * det, -c * det, a * det)        # inverse (det = +-1)
            Nm = (M[0] * Ri[0] + M[1] * Ri[2], M[0] * Ri[1] + M[1] * Ri[3], M[2] * Ri[0] + M[3] * Ri[2], M[2] * Ri[1] + M[3] * Ri[3])
            if in_gamma(Nm, P):
                classes[i].append((m, n, s, k, base))
                break
        else:
            reps.append(M)
            classes[len(reps) - 1] = [(m, n, s, k, base)]
    print(f'# basept {tag}: {len(hits)} hits; frames consistent with the matrices: {len(hits) - bad}; base-point hits {nb}, '
          f'non-base {nnb}; criterion (base <=> |n| >= 2 and 0 < n_d/n_u < 1 <=> inf outside B) violated: {bad}')
    allok = bad == 0
    for i, R in enumerate(reps):
        u, d = mat_apply(R, v), mat_apply(R, d0)
        al, mu, be = slope(d), slope(u), slope((u[0] - d[0], u[1] - d[1]))
        ty = arc_type(al, mu, be)
        hs = classes[i]
        ks = sorted({(h[2], h[3]) for h in hs})
        nbase = sum(1 for h in hs if h[4])
        # prediction: type I => every hit is a base point
        ok = (ty == 'II') or (nbase == len(hs))
        allok &= ok
        print(f'#   class {i} (rep M = {R}): frame arc B from {al} through {mu} to {be}: type {ty}; hits {len(hs)}, at base '
              f'points {nbase}; (s, k) values {ks}; prediction {"OK" if ok else "VIOLATED"}')
    return allok


def main(WD):
    ok = True
    # members: gam = XXXYXXYXXY, dlt = XXY  (v = (-7, -3), d0 = (-2, -1)); all Round 48 hit lines
    h = read_hits(os.path.join(REPO, 'results', 'round48_twfam_boxes.txt'))
    print('# members m344 + m504 (Round 48 boxes; the H lines of both members are listed together in the file):')
    ok &= analyse('members', h, (-7, -3), (-2, -1))
    # w_min of c5: x = BX = xYY, y = BY = Y in (gam, dlt): gam = x dlt^2 = xYY, dlt = Y; v = (1, -2), d0 = (0, -1)
    h = read_hits(os.path.join(REPO, 'results', 'round47_twfam_cert_wmin.txt.gz'))
    print('# c5 via w_min = xYXXXYxxx (Round 47 certificates, both boxes, both half-planes):')
    ok &= analyse('c5_wmin', h, (1, -2), (0, -1))
    # the member frame arcs explicitly
    for nm, (al, mu, be) in {'Gamma I': (Fr(2), Fr(7, 3), Fr(5, 2)), 'Gamma (2,1;1,0)': (Fr(5, 2), Fr(17, 7), Fr(12, 5))}.items():
        print(f'# member coset {nm}: B = arc {al} .. {mu} .. {be}: inside the free side [1, 5/2]: '
              f'{all(Fr(1) <= z <= Fr(5, 2) for z in (al, mu, be))}; type {arc_type(al, mu, be)}')
    print('# basept: ALL PREDICTIONS CONFIRMED' if ok else '# basept: FAILURES')


if __name__ == '__main__':
    if sys.argv[1] == 'all':
        main(sys.argv[2])
