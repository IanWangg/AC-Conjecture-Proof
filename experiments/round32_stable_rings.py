#!/usr/bin/env python3
"""Round 32 `stable`: which small multiplicity-free self-dual fusion rings admit a dimension function
of global dimension 0 over F_p?  (A necessary condition for a connected pure-null King solution with a
unit and w = quantum dimensions, as in Fib5 and Ver_p^+; Conjecture 2.5_AC predicts that every
connected pure-null solution is of this kind up to gauge and refinement.)

  python3 -B round32_stable_rings.py --rmax 5 --pmax 31 [--json out]

Fusion rings: labels 0..r-1, 0 the unit, all labels self-dual (trivial involution, as in King's
framework with unoriented labels), multiplicity free and commutative: N_ab^c = 1 iff the multiset
{a,b,c} is an admissible triad; the triads (0,a,a) are always admissible and (0,a,b), a != b, never.
Associativity sum_e N_ab^e N_ec^d = sum_e N_bc^e N_ae^d is checked for all a,b,c,d.  Rings are
listed up to relabelling of the non-unit labels.  For each ring and odd prime p <= pmax we list every
d: L -> F_p with d_0 = 1, d_a d_b = sum_c N_ab^c d_c, all d_a != 0 and sum_a d_a^2 = 0.
Each hit is classified: ZZ/2-graded (a non-trivial chi: L -> ZZ/2 with chi(a)+chi(b)+chi(c) = 0 on
every triad; such solutions reduce to their degree-0 part on contractible polyhedra, Lemma 3.1),
and whether the ring is the fusion ring of a known null sector (Fib at p = 5, Ver_p^+, their
products, refinements are not rings with a strict unit).
"""
import argparse
import itertools
import json
import sys


def triads_all(r):
    return list(itertools.combinations_with_replacement(range(1, r), 3))


def ring_N(r, T):
    Tset = set(T)
    N = [[[0] * r for _ in range(r)] for _ in range(r)]
    for a in range(r):
        for b in range(r):
            for c in range(r):
                s = tuple(sorted((a, b, c)))
                if s[0] == 0:
                    ok = (s[1] == 0 and s[2] == 0) or (s[1] == s[2] and s[1] != 0) or s == (0, 0, 0)
                    # (0,0,0) and (0,a,a)
                    ok = (s[1] == s[2])
                else:
                    ok = s in Tset
                N[a][b][c] = 1 if ok else 0
    return N


def associative(N, r):
    for a in range(r):
        for b in range(r):
            for c in range(r):
                for d in range(r):
                    l = sum(N[a][b][e] * N[e][c][d] for e in range(r))
                    rr = sum(N[b][c][e] * N[a][e][d] for e in range(r))
                    if l != rr:
                        return False
    return True


def associative_rings(r, allT):
    """all triad sets T giving an associative ring with non-zero products (numpy, in chunks)."""
    import numpy as np
    nt = len(allT)
    tidx = {t: i for i, t in enumerate(allT)}
    # N[a,b,c] = const or bit index
    const = np.zeros((r, r, r), dtype=np.int8)
    bit = -np.ones((r, r, r), dtype=np.int64)
    for a in range(r):
        for b in range(r):
            for c in range(r):
                s = tuple(sorted((a, b, c)))
                if s[0] == 0:
                    const[a, b, c] = 1 if s[1] == s[2] else 0
                else:
                    bit[a, b, c] = tidx[s]
    out = []
    chunk = 1 << 16
    for start in range(0, 1 << nt, chunk):
        masks = np.arange(start, min(start + chunk, 1 << nt), dtype=np.int64)
        bits = ((masks[:, None] >> np.arange(nt)[None, :]) & 1).astype(np.int8)
        N = np.broadcast_to(const, (len(masks), r, r, r)).copy()
        sel = bit >= 0
        N[:, sel] = bits[:, bit[sel]]
        Ni = N.astype(np.int32)
        lhs = np.einsum('kabe,kecd->kabcd', Ni, Ni)
        rhs = np.einsum('kbce,kaed->kabcd', Ni, Ni)
        ok = np.all((lhs == rhs).reshape(len(masks), -1), axis=1)
        nz = np.all(Ni.sum(axis=3) > 0, axis=(1, 2))
        for m in masks[ok & nz]:
            out.append([allT[i] for i in range(nt) if (int(m) >> i) & 1])
    return out


def canon_T(r, T):
    best = None
    for perm in itertools.permutations(range(1, r)):
        mp = {0: 0}
        for i, x in enumerate(perm):
            mp[i + 1] = x
        t = tuple(sorted(tuple(sorted(mp[x] for x in tri)) for tri in T))
        if best is None or t < best:
            best = t
    return best


def graded(r, T):
    """non-trivial ZZ/2 gradings chi with chi(0)=0."""
    out = []
    for bits in itertools.product((0, 1), repeat=r - 1):
        chi = (0,) + bits
        if not any(bits):
            continue
        if all((chi[a] + chi[b] + chi[c]) % 2 == 0 for a, b, c in T):
            out.append(chi)
    return out


def det_mod(M, p):
    M = [row[:] for row in M]
    n = len(M)
    d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d = d * M[c][c] % p
        inv = pow(M[c][c], p - 2, p)
        for r in range(c + 1, n):
            f = M[r][c] * inv % p
            if f:
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return d % p


def dims_mod_p(N, r, p):
    """d_a must be an eigenvalue of the fusion matrix (N_a)_{bc} = N_ab^c: backtrack over the roots of
    the characteristic polynomials mod p, then check every equation."""
    roots = {}
    for a in range(1, r):
        roots[a] = [x for x in range(1, p)
                    if det_mod([[(N[a][b][c] - (x if b == c else 0)) % p for c in range(r)] for b in range(r)], p) == 0]
    sols = []
    for vals in itertools.product(*[roots[a] for a in range(1, r)]):
        d = (1,) + vals
        if sum(x * x for x in d) % p:
            continue
        if all((d[a] * d[b] - sum(N[a][b][c] * d[c] for c in range(r))) % p == 0
               for a in range(r) for b in range(a, r)):
            sols.append(d)
    return sols


def dims_mod_p_old(N, r, p):
    sols = []
    # candidate values: roots of char poly of each N_a; simplest: brute force over F_p^* per label with
    # the equations d_a^2 = sum_c N_aa^c d_c used for pruning in a backtracking search
    def rec(k, d):
        if k == r:
            for a in range(r):
                for b in range(a, r):
                    if (d[a] * d[b] - sum(N[a][b][c] * d[c] for c in range(r))) % p:
                        return
            if sum(x * x for x in d) % p == 0:
                sols.append(tuple(d))
            return
        for x in range(1, p):
            d.append(x)
            ok = True
            # check equations involving only labels < k+1
            for a in range(k + 1):
                for b in range(a, k + 1):
                    if any(N[a][b][c] for c in range(k + 1, r)):
                        continue
                    if (d[a] * d[b] - sum(N[a][b][c] * d[c] for c in range(k + 1))) % p:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                rec(k + 1, d)
            d.pop()
    rec(1, [1])
    return sols


def primes(pmax):
    return [p for p in range(3, pmax + 1) if all(p % q for q in range(2, p))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rmax", type=int, default=5)
    ap.add_argument("--pmax", type=int, default=31)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    out = []
    for r in range(2, a.rmax + 1):
        allT = triads_all(r)
        seen = set()
        rings = []
        for T in associative_rings(r, allT):
            c = canon_T(r, T)
            if c in seen:
                continue
            seen.add(c)
            rings.append(list(c))
        nhit = 0
        for T in rings:
            N = ring_N(r, T)
            gr = graded(r, T)
            for p in primes(a.pmax):
                for d in dims_mod_p(N, r, p):
                    nhit += 1
                    rec = dict(rank=r, triads=["".join(map(str, t)) for t in T], p=p, dims=d,
                               graded=bool(gr), gradings=gr)
                    out.append(rec)
                    print("rank %d p=%2d dims=%s graded=%s triads=%s" % (r, p, d, bool(gr), " ".join(rec["triads"])),
                          flush=True)
        print("# rank %d: %d associative rings up to relabelling, %d dimension-0 hits (p <= %d)"
              % (r, len(rings), nhit, a.pmax), flush=True)
    if a.json:
        json.dump(out, open(a.json, "w"), indent=0)


if __name__ == "__main__":
    main()
