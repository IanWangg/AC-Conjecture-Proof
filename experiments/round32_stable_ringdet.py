"""Round 32 (stable): which primes can carry a dimension-0 function of a small fusion ring at all.

For a commutative multiplicity-free self-dual fusion ring R (rank r) put x = sum_a a^2 and let M be the
matrix of multiplication by x (M = sum_a N_a^2).  det M = prod_chi chi(x)^{m_chi} over the characters
chi: R -> Qbar (with multiplicities), and chi(x) = sum_a chi(a)^2.  A dimension function d: R -> F_pbar
with sum d_a^2 = 0 is the reduction of a character chi (R is a finite free Z-algebra, so F_pbar-points
lift), hence sum chi(a)^2 lies in a prime above p and p divides det M.  So the primes dividing det M are
the only candidates, for every p.  This script lists, for every ring of rank <= rmax found by
round32_stable_rings.py, det M, its prime factors, and re-runs the exact mod-p search
(round32_stable_rings.dims_mod_p: all d_a != 0, d_0 = 1, sum d_a^2 = 0) for each odd prime factor.
"""
import argparse
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round32_stable_rings import triads_all, associative_rings, canon_T, ring_N, dims_mod_p  # noqa: E402


def det(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    d = Fraction(1)
    for i in range(n):
        piv = next((k for k in range(i, n) if A[k][i] != 0), None)
        if piv is None:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            d = -d
        d *= A[i][i]
        for k in range(i + 1, n):
            f = A[k][i] / A[i][i]
            if f:
                for j in range(i, n):
                    A[k][j] -= f * A[i][j]
    assert d.denominator == 1
    return int(d)


def factor(n):
    n = abs(n)
    out = []
    q = 2
    while q * q <= n:
        while n % q == 0:
            out.append(q)
            n //= q
        q += 1
    if n > 1:
        out.append(n)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rmax", type=int, default=5)
    a = ap.parse_args()
    for r in range(2, a.rmax + 1):
        allT = triads_all(r)
        seen, rings = set(), []
        for T in associative_rings(r, allT):
            c = canon_T(r, T)
            if c not in seen:
                seen.add(c)
                rings.append(list(c))
        for T in rings:
            N = ring_N(r, T)
            M = [[sum(N[a_][b][k] * N[a_][k][c] for a_ in range(r) for k in range(r)) for c in range(r)]
                 for b in range(r)]
            D = det(M)
            ps = sorted(set(factor(D)))
            hits = {}
            for p in ps:
                if p > 2:
                    sols = dims_mod_p(N, r, p)
                    if sols:
                        hits[p] = sols
            print("rank %d triads=%s  det(sum N_a^2)=%d = %s  odd primes with a dimension-0 function: %s"
                  % (r, " ".join("".join(map(str, t)) for t in T), D, "*".join(map(str, factor(D))) or "1",
                     ", ".join("%d %s" % (p, hits[p]) for p in hits) or "none"), flush=True)


if __name__ == "__main__":
    main()
