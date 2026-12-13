#!/usr/bin/env python3
"""Round 28, track `finiteness`: complete list of Gbar-solutions of a torus family at the slopes that matter.

By Theorem A of research/round-28-finiteness.md (Length Lemma), a T(2,n) word (|n| >= 3) of twist slope u in the
fundamental domain F = {2/Q <= |u1/u2| <= P/2} has cyclic length >= (|n|-2) * ||gamma_u|| >= 2 min(|u1|,|u2|) in
Gbar = Z/P * Z/Q.  So every Gbar-solution of a family with |cbar| = L is Stab0-equivalent to one at a slope u in F
with 2 min(|u1|,|u2|) <= L, or at a cusp slope (1,0), (0,1).  This script enumerates, for every such slope:
  * all odd n with 3 <= |n| <= L/l + 2  (l = ||gamma_u||; Theorem A),
  * all B in the proven window |B| <= Bmax(n)  (Lemma W and the growth lemma of the report, Section 3.4),
and lists every (u, A = n + B, B) such that gamma^A eta gamma^B eta is conjugate in Gbar to cbar^{+-1} or
iota(cbar)^{+-1}.  At the cusp slopes (gamma elliptic) only residues of A, B modulo the order matter.

usage: python3 -B experiments/round28_finiteness_gsol.py FAMFILE [--only NAME] [--maxheight H]
Output lines:  SOL <family> u=(u1,u2) A=.. B=.. n=.. v=(v1,v2)   and a summary per family.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP, basis_for_slope, ab  # noqa: E402


def parse_fam(path):
    fams = []
    for line in open(path):
        t = line.split()
        if not t or t[0] != 'FAMILY':
            continue
        fams.append(dict(name=t[1], P=int(t[2]), Q=int(t[3]), rep=t[4], frame=t[5], key=t[6] if len(t) > 6 else ''))
    return fams


def key_necklace(G, key):
    k = [int(z) for z in key.split(',')]
    pairs = k[4:]
    core = []
    for i in range(0, len(pairs), 2):
        core.append((0, pairs[i] % G.P))
        core.append((1, pairs[i + 1] % G.Q))
    core = [s for s in core if s[1] != 0]
    return G.necklace(core)


def slopes_F(P, Q, L):
    """Primitive (u1, u2), u1 >= 1, u2 != 0, with 2|u2| <= Q|u1|, 2|u1| <= P|u2| and 2 min <= L."""
    out = []
    m = L // 2
    for mn in range(1, m + 1):
        # case |u2| = mn <= |u1|, |u1| <= P*mn/2
        for big in range(mn, (P * mn) // 2 + 1):
            for (a, b) in ((big, mn), (mn, big)):
                if math.gcd(a, b) != 1:
                    continue
                if min(a, b) != mn:
                    continue
                if not (2 * b <= Q * a and 2 * a <= P * b):
                    continue
                for s in (1, -1):
                    out.append((a, s * b))
    return sorted(set(out))


def minrot(core):
    n = len(core)
    return min(tuple(core[i:] + core[:i]) for i in range(n))


def variant_signs(G, core, ccore):
    """Admissible chi-signs: +1 if core ~ cbar or iota(cbar)^-1 (reversal), -1 if core ~ cbar^-1 or iota(cbar)."""
    o = G.order
    r = minrot(core)
    out = set()
    if r == minrot(ccore) or r == minrot(list(reversed(ccore))):
        out.add(1)
    if r == minrot([(f, (-e) % o[f]) for f, e in reversed(ccore)]) or r == minrot([(f, (-e) % o[f]) for f, e in ccore]):
        out.add(-1)
    return out


def enumerate_family(fam, verbose=False):
    P, Q = fam['P'], fam['Q']
    G = FP(P, Q)
    cbar = G.word(fam['rep'])
    _, ccore = G.cyc(cbar)
    target = G.necklace(ccore)
    L = len(ccore)
    if fam['key']:
        assert key_necklace(G, fam['key']) == target, ('key mismatch', fam['name'])
    # cbar must not be a proper power (used in Lemma W): check the core has no proper period
    n0 = len(ccore)
    proper_power = any(n0 % d == 0 and ccore == ccore[d:] + ccore[:d] for d in range(1, n0) if n0 % d == 0)
    sols = []
    ntests = 0
    maxwin = 0
    slopes = slopes_F(P, Q, L)
    for (u1, u2) in slopes:
        p, q = basis_for_slope(u1, u2)
        pb, qb = G.word(p), G.word(q)
        kappa, gamma = G.cyc(pb)
        eta = G.mul(G.inv(kappa), qb, kappa)
        l = len(gamma)
        assert l == 2 * min(abs(u1), abs(u2)), ('gamma length', u1, u2, l)
        e = G.tlen(eta)
        nmax = L // l + 2
        for n in range(-nmax, nmax + 1):
            if n % 2 == 0 or abs(n) < 3:
                continue
            an = abs(n)
            Mn = max(L, (L + (an + 2) * l) // 2)
            bstar = -(-(e + 3 * l) // l)
            bmax = max(bstar, (Mn + e + 2 * l) // l) + 1
            maxwin = max(maxwin, bmax)
            for B in range(-bmax, bmax + 1):
                A = n + B
                W = G.mul(G.pw(gamma, A), eta, G.pw(gamma, B), eta)
                ntests += 1
                _, core = G.cyc(W)
                if len(core) != L:
                    continue
                if G.necklace(core) == target:
                    pa, qa = ab(p), ab(q)
                    v = ((A + B) * pa[0] + 2 * qa[0], (A + B) * pa[1] + 2 * qa[1])
                    sols.append(((u1, u2), A, B, n, v, variant_signs(G, core, ccore), qa))
    # cusp slopes (1,0) and (0,1): gamma elliptic of order P resp. Q; residues only
    cusp = []
    for (u1, u2), o in (((1, 0), P), ((0, 1), Q)):
        p, q = basis_for_slope(u1, u2)
        pb, qb = G.word(p), G.word(q)
        for A in range(o):
            for B in range(o):
                W = G.mul(G.pw(pb, A), qb, G.pw(pb, B), qb)
                _, core = G.cyc(W)
                if len(core) == L and G.necklace(core) == target:
                    cusp.append(((u1, u2), A, B, o))
    ex, ey = ab(fam['rep'])
    chi0 = Q * ex - P * ey
    return dict(L=L, slopes=len(slopes), sols=sols, cusp=cusp, ntests=ntests, maxwin=maxwin,
                proper_power=proper_power, chi0=chi0)



# --- Theorem 4.6 (Round 27) chi-lifts, re-implemented independently ----------------------------------
def mm(X, Y):
    return ((X[0][0]*Y[0][0] + X[0][1]*Y[1][0], X[0][0]*Y[0][1] + X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0] + X[1][1]*Y[1][0], X[1][0]*Y[0][1] + X[1][1]*Y[1][1]))


def minv(X):
    d = X[0][0]*X[1][1] - X[0][1]*X[1][0]
    assert d in (1, -1)
    return ((X[1][1]*d, -X[0][1]*d), (-X[1][0]*d, X[0][0]*d))


def mv(X, v):
    return (X[0][0]*v[0] + X[0][1]*v[1], X[1][0]*v[0] + X[1][1]*v[1])


I2 = ((1, 0), (0, 1))


def reduce_into_F(P, Q, v):
    """Lemma 4.5(b): G in <A,B> with [Gv] in F (or at a cusp)."""
    G = I2
    z = v
    for _ in range(10000):
        z1, z2 = z
        if z2 != 0 and 2 * abs(z1) > P * abs(z2):
            k = round(z1 / (P * z2))
            M = ((1, -k * P), (0, 1))
        elif z1 != 0 and 2 * abs(z2) > Q * abs(z1):
            k = round(z2 / (Q * z1))
            M = ((1, 0), (-k * Q, 1))
        else:
            return G, z
        z = mv(M, z)
        G = mm(M, G)
    raise RuntimeError('no termination')


def group_closure(gens):
    gens = [((g[0], g[1]), (g[2], g[3])) for g in gens] + [((-1, 0), (0, -1))]
    S = {I2}
    frontier = [I2]
    while frontier:
        nf = []
        for X in frontier:
            for g in gens:
                Y = mm(X, g)
                if Y not in S:
                    S.add(Y)
                    nf.append(Y)
        frontier = nf
        if len(S) > 1000:
            raise RuntimeError('reference group not finite')
    return S


def chi_lifts(P, Q, chi0, sol, sign, q_ab):
    """Partner slopes (and standard-frame reflections) in the Stab0-orbit of a Gbar-solution."""
    (u, A, B, n, v) = sol
    Am = ((1, P), (0, 1)); Bm = ((1, 0), (Q, 1)); Sm = ((1, 0), (0, -1))
    if Q == 2:
        Ns = [I2, Sm, mm(Sm, minv(Bm)), minv(Bm)]
        Ss = [I2, mm(Am, Sm)]
    else:
        Ns, Ss = [I2], [I2]
    G, v0 = reduce_into_F(P, Q, v)
    Mu = ((u[0], q_ab[0]), (u[1], q_ab[1]))
    t = A + B
    rho = mm(mm(Mu, ((1, -t), (0, -1))), minv(Mu))
    out = set()
    for N0 in Ns:
        for s in Ss:
            M = mm(mm(minv(s), minv(N0)), G)
            chi = Q * mv(M, v)[0] - P * mv(M, v)[1]
            if chi == sign * chi0:
                pu = mv(M, u)
                if pu[0] < 0 or (pu[0] == 0 and pu[1] < 0):
                    pu = (-pu[0], -pu[1])
                R = mm(mm(M, rho), minv(M))
                out.add((pu, R))
    return out


def main():
    args = sys.argv[1:]
    path = args[0]
    only = None
    if '--only' in args:
        only = args[args.index('--only') + 1]
    fams = parse_fam(path)
    for fam in fams:
        if only and fam['name'] != only:
            continue
        r = enumerate_family(fam)
        P, Q = fam['P'], fam['Q']
        H0 = max(1, (P * r['L']) // 4)
        print(f"FAMILY {fam['name']} type ({P},{Q}) |cbar|={r['L']} H0={H0} proper_power={r['proper_power']} "
              f"slopes_in_F={r['slopes']} tests={r['ntests']} max_B_window={r['maxwin']}")
        ref = None
        if '--ref' in args:
            gens = [tuple(int(z) for z in g.split(',')) for g in args[args.index('--ref') + 1].split(';')]
            ref = group_closure(gens)
        fr = tuple(int(z) for z in fam['frame'].split(','))
        Phi = ((fr[0], fr[1]), (fr[2], fr[3]))
        partners = {}
        for (u, A, B, n, v, signs, qa) in r['sols']:
            print(f"  SOL {fam['name']} u=({u[0]},{u[1]}) A={A} B={B} n={n} v=({v[0]},{v[1]}) signs={sorted(signs)}")
            for sg in signs:
                for (pu, R) in chi_lifts(P, Q, r['chi0'], (u, A, B, n, v), sg, qa):
                    Rsrc = mm(mm(Phi, R), minv(Phi))
                    partners.setdefault(pu, set()).add(Rsrc)
        for pu in sorted(partners):
            for Rsrc in sorted(partners[pu]):
                inref = '' if ref is None else (' [in ref]' if Rsrc in ref else ' [OUTSIDE REF]')
                print(f"  LIFT {fam['name']} partner slope ({pu[0]},{pu[1]}) Rsrc={[list(Rsrc[0]), list(Rsrc[1])]}{inref}")
        print(f"  lifts {fam['name']}: chi0={r['chi0']} partner slopes {sorted(partners)}")
        for (u, A, B, o) in r['cusp']:
            print(f"  CUSP {fam['name']} u=({u[0]},{u[1]}) A={A} B={B} mod {o}")
        us = sorted(set(s[0] for s in r['sols']))
        print(f"  summary {fam['name']}: solutions={len(r['sols'])} at slopes {us}; cusp residue classes={len(r['cusp'])}")
        sys.stdout.flush()


if __name__ == '__main__':
    main()
