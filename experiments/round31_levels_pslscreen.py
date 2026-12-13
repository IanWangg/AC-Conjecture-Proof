#!/usr/bin/env python3
"""Round 31 (levels): exhaustive PSL(2,p) screen of flip cokernels M_m(W,c) = <x,y | W c, c^m>.

For a prime p, every homomorphism F2 -> PSL(2,p) lifts to SL(2,p); up to conjugation x -> A with A
in a set of conjugacy-class representatives of SL(2,p) (we use all A = [[0,-1],[1,t]] and all
upper-triangular +-[[1,u],[0,1]], u in {0,1,nonsquare}: every element of SL(2,p) is conjugate in
GL(2,p) to one of these, and conjugating the pair by GL(2,p) does not change the property tested)
and y -> B over all of SL(2,p).  A pair with W(A,B) c(A,B) = +-I, c(A,B)^m = +-I and c(A,B) != +-I
gives M_m -> PSL(2,p) with c not killed: M_m is NOT cyclic (Round 29 Lemma D1).
Usage: python3 -B round31_levels_pslscreen.py WCFILE PLIST MLIST [OUT]
"""
import sys
import numpy as np


def sl2(p):
    els = []
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    if (a * d - b * c) % p == 1:
                        els.append((a, b, c, d))
    return np.array(els, dtype=np.int64)


def reps(p):
    R = [(0, p - 1, 1, t) for t in range(p)]                # companion matrices: trace t (all non-scalar classes up to GL-conj)
    ns = next(u for u in range(2, p) if pow(u, (p - 1) // 2, p) == p - 1) if p > 2 else 1
    for s in (1, p - 1):
        for u in (0, 1, ns):
            R.append((s, (s * u) % p, 0, s))
    return np.array(R, dtype=np.int64)


def mul(P, Q, p):
    a, b, c, d = P[:, 0], P[:, 1], P[:, 2], P[:, 3]
    e, f, g, h = Q[:, 0], Q[:, 1], Q[:, 2], Q[:, 3]
    return np.stack([(a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p], axis=1)


def minv(P, p):
    a, b, c, d = P[:, 0], P[:, 1], P[:, 2], P[:, 3]
    return np.stack([d, (-b) % p, (-c) % p, a], axis=1)


def evaluate(w, gens, ident, p):
    P = ident.copy()
    for ch in w:
        P = mul(P, gens[ch], p)
    return P


def is_pm_id(P, p):
    return (P[:, 1] == 0) & (P[:, 2] == 0) & (P[:, 0] == P[:, 3]) & ((P[:, 0] == 1) | (P[:, 0] == p - 1))


def proj_order(P, p, maxo):
    """order in PSL(2,p) (0 if > maxo)"""
    N = len(P)
    res = np.zeros(N, dtype=np.int64)
    Q = P.copy()
    done = is_pm_id(Q, p)
    res[done] = 1
    for k in range(2, maxo + 1):
        Q = mul(Q, P, p)
        hit = (~done) & is_pm_id(Q, p)
        res[hit] = k
        done |= hit
    return res


def main():
    wcfile, plist, mlist = sys.argv[1], [int(t) for t in sys.argv[2].split(',')], [int(t) for t in sys.argv[3].split(',')]
    out = open(sys.argv[4], 'w') if len(sys.argv) > 4 else sys.stdout
    cases = [tuple(l.split()[:2]) for l in open(wcfile) if l.strip() and not l.startswith('#')]
    Ws = sorted({w for w, c in cases}); cs = sorted({c for w, c in cases})
    result = {k: {m: '-' for m in mlist} for k in cases}
    for p in plist:
        S = sl2(p); Rp = reps(p)
        A = np.repeat(Rp, len(S), axis=0); B = np.tile(S, (len(Rp), 1))
        N = len(A)
        ident = np.tile(np.array([1, 0, 0, 1], dtype=np.int64), (N, 1))
        gens = {'x': A, 'X': minv(A, p), 'y': B, 'Y': minv(B, p)}
        Wv = {w: evaluate(w, gens, ident, p) for w in Ws}
        cv = {c: evaluate(c, gens, ident, p) for c in cs}
        co = {c: proj_order(cv[c], p, max(mlist)) for c in cs}
        nopen = 0
        for k in cases:
            w, c = k
            if all(result[k][m] != '-' for m in mlist):
                continue
            nopen += 1
            P = mul(Wv[w], cv[c], p)
            ok = is_pm_id(P, p) & (co[c] > 1)
            if not ok.any():
                continue
            ords = co[c][ok]
            for m in mlist:
                if result[k][m] == '-' and np.any(m % ords[ords > 0] == 0):
                    result[k][m] = p
        print('p', p, 'pairs', N, 'open', nopen, file=sys.stderr, flush=True)
    for k in cases:
        print('%s %s ' % k + ' '.join('m%d:%s' % (m, result[k][m]) for m in mlist), file=out)


if __name__ == '__main__':
    main()
