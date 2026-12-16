#!/usr/bin/env python3
"""round54_thick_pslsearch.py -- Round 54, track thick.  Written for this round.

Exhaustive search (numpy) for homomorphisms  G = <x, y, z | r_1, r_2, r_3>  ->  PSL(2, p),  p prime >= 5.
Used for the tight m = 31 orbits whose representation variety defeated the Groebner-basis scans
(round53_thick_fqvar.py --scan3, round54_thick_tight.py --scan3b): they all have a relator in only two generators.

Method.  Let r0 be a relator in exactly two generators a, b (if there is none: the first relator, a, b its first two
generators) and c the third generator.
  pass 1 (rho(a) != 1): every non-identity element of PSL(2, p) is PGL(2, p)-conjugate to a companion matrix
     A_t = [[0, -1], [1, t]] with 0 <= t <= (p - 1)/2 (rational canonical form; -A_t ~ A_{-t}).  Conjugation by
     PGL(2, p) is an automorphism of PSL(2, p), so we may assume rho(a) = A_t.  For every t: all B in PSL(2, p) with
     r0(A_t, B) = +-1 (vectorized over the p(p^2-1)/2 elements); the solutions are reduced modulo conjugation by the
     centralizer {alpha + beta A_t} of A_t in PGL(2, p); for every reduced B: all C in PSL(2, p) with every other
     relator = +-1.
  pass 2 (rho(a) = 1, rho(b) != 1) and pass 3 (rho(a) = rho(b) = 1): the same with fewer generators.
The search is exhaustive: "NONE p" means that G has no non-trivial homomorphism to PSL(2, p).
The first solution found is turned into the permutation certificate of round53_thick_fqvar.cert3 (Moebius action on the
p + 1 points of P^1(F_p), right action) and every ORIGINAL relator is re-checked on the permutations.

Usage:  python3 -I -B round54_thick_pslsearch.py P1,P2,...|LO-HI [TLIM_PER_KEY] [--all] < keys
Output: key<TAB>QUOT PSL(2,p) (pslsearch t=.. ) IMG Px ; Py ; Pz     or    key<TAB>NONE p in ...
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_thick_fqvar as F       # noqa: E402


def primes(lo, hi):
    return [n for n in range(max(lo, 5), hi + 1) if all(n % d for d in range(2, int(n ** 0.5) + 1))]


def psl(p):
    """representatives of PSL(2, p): a in 1..h (h = (p-1)/2), or a = 0 and b in 1..h"""
    h = (p - 1) // 2
    INV = np.array([0] + [pow(i, p - 2, p) for i in range(1, p)], dtype=np.int64)
    a, b, c = np.meshgrid(np.arange(1, h + 1), np.arange(p), np.arange(p), indexing='ij')
    a, b, c = a.ravel().astype(np.int64), b.ravel().astype(np.int64), c.ravel().astype(np.int64)
    d = (1 + b * c) % p * INV[a] % p
    b0, d0 = np.meshgrid(np.arange(1, h + 1), np.arange(p), indexing='ij')
    b0, d0 = b0.ravel().astype(np.int64), d0.ravel().astype(np.int64)
    a0 = np.zeros_like(b0)
    c0 = (-INV[b0]) % p
    return (np.concatenate([a, a0]), np.concatenate([b, b0]), np.concatenate([c, c0]), np.concatenate([d, d0]))


def mul(M, N, p):
    a, b, c, d = M
    e, f, g, h = N
    return ((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)


def minv(M, p):
    a, b, c, d = M
    return (d, (-b) % p, (-c) % p, a)


def word(w, mats, p):
    R = None
    for ch in w:
        R = mats[ch] if R is None else mul(R, mats[ch], p)
    return R


def is_pm1(M, p):
    a, b, c, d = M
    return (b == 0) & (c == 0) & (a == d) & ((a == 1) | (a == p - 1))


def filt(idx, Mr, p):
    ok = is_pm1(Mr, p)
    if np.ndim(ok) == 0:
        return idx if bool(ok) else idx[:0]
    return idx[np.nonzero(ok)[0]]


def take(M, idx):
    return tuple(np.asarray(m)[idx] for m in M)


def normkey(M, p):
    a, b, c, d = M
    h = (p - 1) // 2
    neg = np.where(a != 0, a > h, b > h)
    a, b, c, d = [np.where(neg, (-m) % p, m) for m in (a, b, c, d)]
    return ((a * p + b) * p + c) * p + d


def unkey(k, p):
    d = k % p
    k //= p
    c = k % p
    k //= p
    b = k % p
    a = k // p
    return (a, b, c, d)


def centralizer(t, p):
    """elements alpha + beta A_t of PGL(2, p) (alpha = 1 or (alpha, beta) = (0, 1)), A_t = [[0, -1], [1, t]]"""
    out = []
    for al, be in [(1, be) for be in range(p)] + [(0, 1)]:
        g = (al % p, (-be) % p, be % p, (al + be * t) % p)
        if (g[0] * g[3] - g[1] * g[2]) % p:
            out.append(g)
    return out


def conj(g, M, p):
    """g M g^-1 for g in GL(2, p) (scalar tuple), M arrays in SL(2, p)"""
    a, b, c, d = g
    det = (a * d - b * c) % p
    di = pow(det, p - 2, p)
    adj = (d * di % p, (-b) * di % p, (-c) * di % p, a * di % p)
    return mul(mul(g, M, p), adj, p)


def mats_for(gens, vals, p):
    mats = {}
    for g, M in zip(gens, vals):
        mats[g] = M
        mats[g.upper()] = minv(M, p)
    return mats


def search(key, p, ALL, deadline):
    rels = key.split(',')
    gens_all = 'xyz'
    used = [sorted(set(r.lower())) for r in rels]
    two = [i for i, u in enumerate(used) if len(u) == 2]
    i0 = two[0] if two else 0
    a, b = (used[i0] + [g for g in gens_all if g not in used[i0]])[:2]
    c = [g for g in gens_all if g not in (a, b)][0]
    r0 = rels[i0]
    others = [r for i, r in enumerate(rels) if i != i0]
    N = len(ALL[0])
    one = (1, 0, 0, 1)
    h = (p - 1) // 2
    if len(set(r0.lower())) == 3:
        return search3(rels, a, b, c, p, ALL, deadline)
    # pass 1: rho(a) = A_t != 1
    for t in range(0, h + 1):
        if time.time() > deadline:
            return None, 'TIMEOUT t=%d' % t
        A = (0, p - 1, 1, t)
        mats = mats_for((a, b), (A, ALL), p)
        ok = np.nonzero(is_pm1(word(r0, mats, p), p))[0]
        if len(ok) == 0:
            continue
        S = take(ALL, ok)
        kmin = normkey(S, p)
        for g in centralizer(t, p):
            kmin = np.minimum(kmin, normkey(conj(g, S, p), p))
        reps = np.unique(kmin)
        for k in reps:
            if time.time() > deadline:
                return None, 'TIMEOUT t=%d' % t
            B = tuple(int(v) for v in unkey(int(k), p))
            mats = mats_for((a, b, c), (A, B, ALL), p)
            idx = np.arange(N)
            for r in others:
                Mr = word(r, {kk: (take(v, idx) if isinstance(v[0], np.ndarray) else v) for kk, v in mats.items()}, p)
                idx = filt(idx, Mr, p)
                if len(idx) == 0:
                    break
            if len(idx):
                Cm = tuple(int(m[idx[0]]) for m in ALL)
                return {a: A, b: B, c: Cm}, 'pass1 t=%d reps=%d sols=%d' % (t, len(reps), len(idx))
    # pass 2: rho(a) = 1, rho(b) = B_s != 1 (b up to conjugacy), c free
    for s in range(0, h + 1):
        B = (0, p - 1, 1, s)
        mats = mats_for((a, b, c), (one, B, ALL), p)
        idx = np.arange(N)
        for r in rels:
            Mr = word(r, {kk: (take(v, idx) if isinstance(v[0], np.ndarray) else v) for kk, v in mats.items()}, p)
            idx = filt(idx, Mr, p)
            if len(idx) == 0:
                break
        if len(idx):
            Cm = tuple(int(m[idx[0]]) for m in ALL)
            return {a: one, b: B, c: Cm}, 'pass2 s=%d' % s
    # pass 3: rho(a) = rho(b) = 1, rho(c) = C_s != 1
    for s in range(0, h + 1):
        Cm = (0, p - 1, 1, s)
        mats = mats_for((a, b, c), (one, one, Cm), p)
        if all(bool(is_pm1(word(r, mats, p), p)) for r in rels):
            return {a: one, b: one, c: Cm}, 'pass3 s=%d' % s
    return None, 'NONE'


def search3(rels, a, b, c, p, ALL, deadline):
    """every relator involves all three generators: rho(a) = A_t (t = 0..h), rho(c) runs over representatives of
    PSL(2, p) modulo conjugation by the centralizer of A_t, rho(b) over all of PSL(2, p) (vectorized); then the passes
    rho(a) = 1 as in search().  Cost ~ p^6 / 4 relator evaluations: small p only."""
    h = (p - 1) // 2
    N = len(ALL[0])
    one = (1, 0, 0, 1)
    for t in range(0, h + 1):
        A = (0, p - 1, 1, t)
        kmin = normkey(ALL, p)
        for g in centralizer(t, p):
            kmin = np.minimum(kmin, normkey(conj(g, ALL, p), p))
        for k in np.unique(kmin):
            if time.time() > deadline:
                return None, 'TIMEOUT t=%d' % t
            Cm = tuple(int(v) for v in unkey(int(k), p))
            mats = mats_for((a, b, c), (A, ALL, Cm), p)
            idx = np.arange(N)
            for r in rels:
                Mr = word(r, {kk: (take(v, idx) if isinstance(v[0], np.ndarray) else v) for kk, v in mats.items()}, p)
                idx = filt(idx, Mr, p)
                if len(idx) == 0:
                    break
            if len(idx):
                B = tuple(int(m[idx[0]]) for m in ALL)
                return {a: A, b: B, c: Cm}, 'pass1(3) t=%d sols=%d' % (t, len(idx))
    for s in range(0, h + 1):
        B = (0, p - 1, 1, s)
        mats = mats_for((a, b, c), (one, B, ALL), p)
        idx = np.arange(N)
        for r in rels:
            Mr = word(r, {kk: (take(v, idx) if isinstance(v[0], np.ndarray) else v) for kk, v in mats.items()}, p)
            idx = filt(idx, Mr, p)
            if len(idx) == 0:
                break
        if len(idx):
            Cm = tuple(int(m[idx[0]]) for m in ALL)
            return {a: one, b: B, c: Cm}, 'pass2 s=%d' % s
    for s in range(0, h + 1):
        Cm = (0, p - 1, 1, s)
        mats = mats_for((a, b, c), (one, one, Cm), p)
        if all(bool(is_pm1(word(r, mats, p), p)) for r in rels):
            return {a: one, b: one, c: Cm}, 'pass3 s=%d' % s
    return None, 'NONE'


def certificate(key, sol, p, note):
    mats = {}
    for g in 'xyz':
        M = sol[g]
        mats[g] = M
        mats[g.upper()] = F.mat_inv(M, p)
    for r in key.split(','):
        if not F.is_pm_I(F.eval_word(r, mats, p), p):
            return None
    perms = [F.perm_cycles(mats[g], p) for g in 'xyz']
    if all(x == '()' for x in perms):
        return None
    return 'QUOT PSL(2,%d) (pslsearch %s) IMG %s' % (p, note, ' ; '.join(perms))


def main():
    spec = sys.argv[1]
    if '-' in spec:
        lo, hi = map(int, spec.split('-'))
        PS = primes(lo, hi)
    else:
        PS = [int(v) for v in spec.split(',')]
    tlim = float(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 600.0
    keys = [ln.split()[0] for ln in sys.stdin if ln.strip() and not ln.startswith('#')]
    cache = {}
    for key in keys:
        t0 = time.time()
        deadline = t0 + tlim
        done, tried = False, []
        for p in PS:
            if time.time() > deadline:
                break
            if p not in cache:
                cache[p] = psl(p)
            sol, note = search(key, p, cache[p], deadline)
            print('# %s p=%d %s %.1fs' % (key, p, note, time.time() - t0), file=sys.stderr, flush=True)
            if sol is not None:
                cert = certificate(key, sol, p, note)
                if cert is None:
                    print('# certificate check FAILED', file=sys.stderr, flush=True)
                    continue
                print('%s\t%s' % (key, cert), flush=True)
                done = True
                break
            if note == 'NONE':
                tried.append(str(p))
            else:
                tried.append('%d(%s)' % (p, note))
        if not done:
            print('%s\tNONE p in %s' % (key, ','.join(tried)), flush=True)


if __name__ == '__main__':
    main()
