#!/usr/bin/env python3
"""Round 27 (track `twisted`): integer trace test for T(2,3) families (type (P,Q) = (3,2)).

For type (3,2), Gbar = Z/3 * Z/2 = PSL_2(Z) and G_{3,2} has the faithful-on-Gbar representation
    rho : F(x,y) -> SL_2(Z),  x -> U = [[0,-1],[1,1]] (U^3 = -I),  y -> S = [[0,-1],[1,0]] (S^2 = -I),
which kills x^3 y^2.  If w is a Gbar-solution of the family V = Fam(x^3 y^2, c) (image in Gbar
conjugate to that of c^{+-1} or iota(c)^{+-1}), then tr rho(w) = +-tr rho(c): rho o iota has the
same character (1, 0, -2) as rho, hence is conjugate to it, and trace is invariant under inversion.

A T(2,n) word is theta(x^n y^2) for an automorphism theta.  With a = tr rho(theta x), b = tr
rho(theta y), c = tr rho(theta(x) theta(y)) one has
    tr rho(theta(x^n y^2)) = U_{n-1}(a)(b c - a) - U_{n-2}(a)(b^2 - 2)       (Chebyshev U_k),
and (a, b, c) runs over the Aut(F_2)-orbit of (1, 0, -2) (moves (a,b,c) -> (b,a,c), (a,b,ab-c),
(a,c,ac-b); invariant a^2 + b^2 + c^2 - abc = 5).

The script enumerates the orbit inside the box max(|a|,|b|,|c|) <= B and lists all (triple, n) with
n odd, 3 <= n <= NMAX, and |trace| = |tr rho(c)|, for each T(2,3) family of a FAMILY file.
This is a NECESSARY condition only (trace does not determine conjugacy classes, and the box is
finite): a family with no hit has no Gbar-solution whose character triple lies in the box.

Usage: python3 -B experiments/round27_twisted_trace_int.py FAMFILE [--B 2000] [--nmax 400]
"""
import argparse
from collections import deque

U = ((0, -1), (1, 1))
S = ((0, -1), (1, 0))


def mul(X, Y):
    return ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]),
            (X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]))


def inv(X):
    return ((X[1][1], -X[0][1]), (-X[1][0], X[0][0]))


def rho_word(w):
    M = ((1, 0), (0, 1))
    gen = {'x': U, 'X': inv(U), 'y': S, 'Y': inv(S)}
    for ch in w:
        M = mul(M, gen[ch])
    return M


def orbit(B):
    start = (1, 0, -2)
    seen = {start}
    dq = deque([start])
    while dq:
        a, b, c = dq.popleft()
        for t in ((b, a, c), (a, b, a * b - c), (a, c, a * c - b), (c, b, b * c - a)):
            if max(abs(t[0]), abs(t[1]), abs(t[2])) <= B and t not in seen:
                seen.add(t)
                dq.append(t)
    return seen


def t2_traces(a, b, c, nmax):
    """Yield (n, tr) for odd n in [3, nmax]; U_{n-1}(a)(bc-a) - U_{n-2}(a)(b^2-2)."""
    um2, um1 = 0, 1          # U_{-1}, U_0
    # iterate k = n-1 from 0 upward: U_k = a U_{k-1} - U_{k-2}
    Uk = {-1: 0, 0: 1}
    for k in range(1, nmax):
        Uk[k] = a * Uk[k - 1] - Uk[k - 2]
    for n in range(3, nmax + 1, 2):
        yield n, Uk[n - 1] * (b * c - a) - Uk[n - 2] * (b * b - 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("famfile")
    ap.add_argument("--B", type=int, default=2000)
    ap.add_argument("--nmax", type=int, default=400)
    a = ap.parse_args()
    fams = []
    for line in open(a.famfile):
        if line.startswith("FAMILY"):
            f = line.split()
            if int(f[2]) == 3 and int(f[3]) == 2:
                fams.append((f[1], f[4]))
    orb = orbit(a.B)
    for (a1, b1, c1) in list(orb)[:1]:
        assert a1 * a1 + b1 * b1 + c1 * c1 - a1 * b1 * c1 == 5
    assert all(x * x + y * y + z * z - x * y * z == 5 for (x, y, z) in orb)
    print(f"# round27_twisted_trace_int {a.famfile}: orbit of (1,0,-2) in box {a.B}: {len(orb)} triples; "
          f"n odd in [3,{a.nmax}]")
    for label, rep in fams:
        M = rho_word(rep)
        T0 = M[0][0] + M[1][1]
        hits = []
        for (x, y, z) in orb:
            for n, tr in t2_traces(x, y, z, a.nmax):
                if abs(tr) == abs(T0):
                    hits.append((n, x, y, z, tr))
        hits.sort()
        print(f"FAMILY {label}: |tr rho(c)| = {abs(T0)}; (triple, n) hits: {len(hits)}"
              + ("" if not hits else "; smallest n: " + ", ".join(
                  f"n={h[0]} (a,b,c)=({h[1]},{h[2]},{h[3]})" for h in hits[:4])))


if __name__ == "__main__":
    main()
