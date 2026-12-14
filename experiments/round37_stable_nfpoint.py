#!/usr/bin/env python3
"""Round 37 `stable`: the mod-5 congruence of the King normal forms is a point evaluation (research/round-37-stable.md 3.3).

Usage: python3 -B round37_stable_nfpoint.py NF_FILE [NF_FILE ...]

1. Builds the Biedenharn-Elliott ideal I of round36_orbifold_tvtclass.py (same Round 25 core and variable table as
   round37_stable_nfscan.py), computes its reduced Groebner basis G0 over Q (ring (A,B,C,D,w2,t1,t2), dp, as in
   nfscan), checks that every element of G0 has integer coefficients and leading coefficient 1, and asks Singular
   whether the points with C = 2, D = 1, B = 2, w2 = 3, t2 = -t1 != 0, A^2 = 2 lie on V(G0 mod 5).
2. Evaluates every normal form of the given files (round37_stable_nfscan.py OUT format, or the candidate sections of
   results/round36_orbifold_tvtclass.txt) at (C, D, w2, t1, t2) = (2, 1, 3, 1, -1) mod 5.
Since G0 is monic with integer coefficients, tv(P) - NF(P) lies in the Z[x]-span of G0, so at a point of V(G0 mod 5)
the state sum and its normal form take the same value.
"""
import os
import subprocess
import sys
import tempfile
from collections import Counter

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round36_orbifold_tvtclass as T  # noqa: E402
from round25_kingtv_core import king_ideal, dedupe, poly_to_singular  # noqa: E402
from round37_stable_nflattice import read_nfs  # noqa: E402


def singular(lines):
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
        fh.write("\n".join(lines) + "\n")
        path = fh.name
    out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True, timeout=600).stdout
    os.unlink(path)
    return out


def main():
    gens = dedupe(king_ideal(T.VT, zero_classes=T.ZERO, one_classes=T.ONE, fixed=T.FIXED, which=('BE',)))
    gstr = sorted({poly_to_singular(g, T.NAMES) for _, _, g in gens})
    out = singular(["option(redSB); option(redTail);", "ring r0 = 0, (A,B,C,D,w2,t1,t2), dp;",
                    "ideal I = " + ",".join(gstr) + ";", "ideal G0 = std(I);", "print(\"BEGIN\");",
                    "int i; for (i = 1; i <= size(G0); i++) { print(G0[i]); print(leadcoef(G0[i])); }",
                    "print(\"END\");", "quit;"])
    body = out.split("BEGIN", 1)[1].split("END", 1)[0].split()
    g0, lc = body[0::2], body[1::2]
    syms = {n: sp.Symbol(n) for n in ["A", "B", "C", "D", "w2", "t1", "t2"]}
    integral = all(all(c.is_integer for c in sp.Poly(sp.sympify(g, locals=syms), *syms.values()).coeffs()) for g in g0)
    print(f"BE generators: {len(gstr)}; reduced Groebner basis over Q: {len(g0)} elements; "
          f"leading coefficients all 1: {all(x == '1' for x in lc)}; all coefficients integers: {integral}")
    out = singular(["option(redSB);", "ring r = 5, (A,B,C,D,w2,t1,t2,v), dp;", "ideal G0 = " + ",".join(g0) + ";",
                    "ideal J = G0, C-2, D-1, B-2, w2-3, t2+t1, t1*v-1;", "ideal G = std(J);", "print(G);",
                    "print(\"dim\"); dim(G);", "quit;"])
    print("std(G0 mod 5 + (C-2, D-1, B-2, w2-3, t1+t2, t1*v-1)) =", " ".join(out.split()))
    C, D, w2, t1, t2 = (syms[n] for n in ["C", "D", "w2", "t1", "t2"])
    for fn in sys.argv[1:]:
        nfs = sorted(set(read_nfs(fn)))
        vals = Counter(int(sp.sympify(nf, locals=syms).subs({C: 2, D: 1, w2: 3, t1: 1, t2: -1})) % 5 for nf in nfs)
        print(f"{os.path.basename(fn)}: {len(nfs)} normal forms; values at (C,D,w2,t1,t2) = (2,1,3,1,-1) mod 5: "
              f"{dict(vals)}")


if __name__ == "__main__":
    main()
