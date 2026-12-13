#!/usr/bin/env python3
"""Round 25 (towers track): generating pairs (a,b) of SL_2(F_q) whose commutator has prescribed
order, i.e. homomorphisms Q_n = <x,y | [x,y]^n> -> PSL_2(F_q), x -> a, y -> b.

[a,b] has order n in PSL_2(F_q) iff its eigenvalues are zeta^{+-1} with zeta of order 2n (then
[a,b]^n = -I) or of order n with n odd (then [a,b]^n = I).  We use the trace condition
tr[a,b] = zeta + zeta^{-1} with zeta of exact order 2n in F_q^* or in the norm-1 subgroup of
F_{q^2}^*, which is equivalent for zeta != +-1.  For every trace triple (tr a, tr b, tr ab) the pair is
determined up to conjugation (absolutely irreducible case), so we list one pair per Fricke triple
(t1,t2,t3) with t1^2+t2^2+t3^2-t1 t2 t3-2 = tr[a,b], modulo the symmetries (t1,t2,t3) -> sign
changes of two entries and permutations (Aut(F)-moves that preserve the kernel of F -> Q_n), and print
explicit matrices.  Generation of PSL_2(F_q) is checked afterwards by round25_towers_fgbfs.cpp
(it prints |Q|).
Usage: python3 round25_towers_psl2pairs.py q n [max_pairs]
"""
import sys, itertools


def order_mod(z, q):
    k, w = 1, z % q
    while w != 1:
        w = w * z % q
        k += 1
    return k


def targets(q, n):
    """values c = zeta + zeta^-1 in F_q with zeta of exact order 2n (zeta in F_q or F_{q^2})."""
    out = set()
    # zeta in F_q
    if (q - 1) % (2 * n) == 0:
        for z in range(2, q):
            if order_mod(z, q) == 2 * n:
                out.add((z + pow(z, q - 2, q)) % q)
    # zeta in F_{q^2} \ F_q with norm 1: c = zeta + zeta^q; x^2 - c x + 1 irreducible and the root has order 2n
    if (q + 1) % (2 * n) == 0:
        # represent F_{q^2} = F_q[t]/(t^2 - r) with r a non-residue
        r = next(r for r in range(2, q) if pow(r, (q - 1) // 2, q) == q - 1)
        def mul(a, b):
            return ((a[0] * b[0] + r * a[1] * b[1]) % q, (a[0] * b[1] + a[1] * b[0]) % q)
        def power(a, e):
            res = (1, 0)
            while e:
                if e & 1:
                    res = mul(res, a)
                a = mul(a, a)
                e >>= 1
            return res
        for c in range(q):
            disc = (c * c - 4) % q
            if disc == 0 or pow(disc, (q - 1) // 2, q) == 1:
                continue  # roots in F_q
            # root zeta = (c + sqrt(disc))/2, sqrt(disc) = s*t with s^2 r = disc
            s2 = disc * pow(r, q - 2, q) % q
            s = next((s for s in range(q) if s * s % q == s2), None)
            if s is None:
                continue
            inv2 = pow(2, q - 2, q)
            z = (c * inv2 % q, s * inv2 % q)
            if power(z, 2 * n) == (1, 0) and all(power(z, 2 * n // pr) != (1, 0) for pr in prime_factors(2 * n)):
                out.add(c)
    return sorted(out)


def prime_factors(m):
    out, d = [], 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def matmul(A, B, q):
    return ((A[0] * B[0] + A[1] * B[2]) % q, (A[0] * B[1] + A[1] * B[3]) % q,
            (A[2] * B[0] + A[3] * B[2]) % q, (A[2] * B[1] + A[3] * B[3]) % q)


def matinv(A, q):
    return (A[3] % q, (-A[1]) % q, (-A[2]) % q, A[0] % q)


def pair_from_traces(t1, t2, t3, q):
    """a = [[t1, -1],[1, 0]], b = [[0, u],[-1/u, t2]]... solve for b with tr b = t2, tr ab = t3."""
    a = (t1 % q, (-1) % q, 1, 0)
    # b = [[p, r],[s, t2-p]] with det 1; tr(ab) = t1 p - s + r*? compute: ab = [[t1 p - s, t1 r - (t2-p)],[p, r]]
    # tr(ab) = t1 p - s + r. choose p, then need s, r with r - s = t3 - t1 p and p(t2-p) - r s = 1.
    for p in range(q):
        d = (t3 - t1 * p) % q  # r = s + d
        # p(t2-p) - (s+d) s = 1  ->  s^2 + d s + (1 - p(t2-p)) = 0
        cst = (1 - p * (t2 - p)) % q
        for s in range(q):
            if (s * s + d * s + cst) % q == 0:
                r = (s + d) % q
                b = (p, r, s, (t2 - p) % q)
                return a, b
    return None


def main():
    q, n = int(sys.argv[1]), int(sys.argv[2])
    maxp = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    T = targets(q, n)
    found = []
    seen = set()
    for c in T:
        for t1, t2, t3 in itertools.product(range(q), repeat=3):
            if (t1 * t1 + t2 * t2 + t3 * t3 - t1 * t2 * t3 - 2 - c) % q:
                continue
            # skip reducible-looking cases: need t1, t2 not +-2 (avoid parabolic/central generators)
            if t1 in (2 % q, q - 2) or t2 in (2 % q, q - 2) or t3 in (2 % q, q - 2):
                continue
            key = tuple(sorted([min(t1, q - t1), min(t2, q - t2), min(t3, q - t3)]))
            if key in seen:
                continue
            seen.add(key)
            pr = pair_from_traces(t1, t2, t3, q)
            if pr is None:
                continue
            a, b = pr
            # verify the commutator trace
            com = matmul(matmul(a, b, q), matmul(matinv(a, q), matinv(b, q), q), q)
            assert (com[0] + com[3]) % q == c
            found.append((c, (t1, t2, t3), a, b))
            if len(found) >= maxp:
                break
        if len(found) >= maxp:
            break
    for c, t, a, b in found:
        print(q, n, 'trcomm', c, 'traces', *t, 'a', *a, 'b', *b)


if __name__ == '__main__':
    main()
