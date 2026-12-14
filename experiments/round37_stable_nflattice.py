#!/usr/bin/env python3
"""Round 37 `stable`: lattice analysis of King normal forms (output of round37_stable_nfscan.py).

Usage: python3 round37_stable_nflattice.py B3_NF_FILE [B3_NF_FILE ...] --cand CAND_NF_FILE [--cand ...]

Each normal form is written as an integer vector over the monomials that occur.  For the B3 sample the script
computes the affine lattice spanned by the vectors (Smith normal form of the differences v - v_0), lists every
congruence  L.v = c (mod d)  that holds on the whole B3 sample (one per elementary divisor d > 1), and evaluates each
congruence, and the rational span, on the candidate normal forms.  A finite sample cannot prove that a functional is
an invariant of the class; the output only records what the samples show.
"""
import os
import re
import sys
import sympy as sp


def read_nfs(path):
    """normal forms of an OUT file of round37_stable_nfscan.py ("NF count minV nf") or of the candidate sections of
    results/round36_orbifold_tvtclass.txt (same parser as round37_stable_nfscan.parse_cand)."""
    out = []
    lines = open(path).read().splitlines()
    sec = None
    for i, l in enumerate(lines):
        m = re.match(r'^(\S+\.lt): \d+ polyhedra', l)
        if m:
            sec = m.group(1)
            continue
        m = re.match(r'\s+NF #(\d+): .*\(members (\d+)', l)
        if m and sec and not sec.startswith(('b3', 'tc_')) and ('tw2' in sec):
            out.append(lines[i + 1].strip())
        m = re.match(r'^NF\t(\d+)\t(\d+)\t(.+)$', l)
        if m:
            out.append(m.group(3).strip())
    return out

def to_dict(nf, syms):
    poly = sp.Poly(sp.sympify(nf, locals=syms), *[syms[k] for k in sorted(syms)])
    return {m: int(c) for m, c in zip(poly.monoms(), poly.coeffs())}

def smith(M):
    """Smith normal form of an integer matrix (list of rows): returns (diag, U) with U*M*V = D, U unimodular."""
    from sympy.matrices.normalforms import smith_normal_form
    A = sp.Matrix(M)
    D = smith_normal_form(A, domain=sp.ZZ)
    return [D[i, i] for i in range(min(D.shape))]

def congruences(vecs):
    """All (L, c, d): L.v = c mod d for every v in vecs, from the cokernel of the difference lattice."""
    v0 = vecs[0]
    diffs = [[a - b for a, b in zip(v, v0)] for v in vecs[1:]]
    n = len(v0)
    # Hermite-style: compute the dual lattice functionals via sympy's smith decomposition on the transpose
    A = sp.Matrix(diffs) if diffs else sp.zeros(1, n)
    # Work mod each prime p: functionals L (mod p) with A L = 0 mod p, beyond those that vanish over Q
    res = {}
    ratrank = A.rank()
    for p in [2, 3, 5, 7, 11, 13]:
        Ap = A.applyfunc(lambda x: x % p)
        # nullspace mod p by Gaussian elimination
        rows = [list(map(int, Ap.row(i))) for i in range(Ap.rows)]
        piv = []
        R = [r[:] for r in rows]
        rk = 0
        cols = []
        for c in range(n):
            pr = None
            for i in range(rk, len(R)):
                if R[i][c] % p:
                    pr = i; break
            if pr is None:
                continue
            R[rk], R[pr] = R[pr], R[rk]
            inv = pow(R[rk][c], p - 2, p)
            R[rk] = [(x * inv) % p for x in R[rk]]
            for i in range(len(R)):
                if i != rk and R[i][c] % p:
                    f = R[i][c]
                    R[i] = [(x - f * y) % p for x, y in zip(R[i], R[rk])]
            cols.append(c); rk += 1
        free = [c for c in range(n) if c not in cols]
        basis = []
        for fc in free:
            L = [0] * n
            L[fc] = 1
            for i, c in enumerate(cols):
                L[c] = (-R[i][fc]) % p
            basis.append(L)
        res[p] = (rk, basis)
    return ratrank, res

def main():
    args = sys.argv[1:]
    b3files, cfiles = [], []
    i = 0
    while i < len(args):
        if args[i] == '--cand':
            cfiles.append(args[i + 1]); i += 2
        else:
            b3files.append(args[i]); i += 1
    b3 = sorted(set(nf for f in b3files for nf in read_nfs(f)))
    cand = sorted(set(nf for f in cfiles for nf in read_nfs(f)))
    names = set()
    for nf in b3 + cand:
        names |= {str(s) for s in sp.sympify(nf).free_symbols}
    syms = {k: sp.Symbol(k) for k in sorted(names)}
    dicts_b = [to_dict(nf, syms) for nf in b3]
    dicts_c = [to_dict(nf, syms) for nf in cand]
    monos = sorted(set(m for d in dicts_b + dicts_c for m in d))
    vb = [[d.get(m, 0) for m in monos] for d in dicts_b]
    vc = [[d.get(m, 0) for m in monos] for d in dicts_c]
    order = sorted(syms)
    print(f"B3 normal forms: {len(vb)}; candidate normal forms: {len(vc)}; shared: {len(set(b3) & set(cand))}")
    print("monomials (variables " + ",".join(order) + "):", monos)
    const = [j for j in range(len(monos)) if len({v[j] for v in vb + vc}) == 1]
    print("coordinates constant on all normal forms:", [monos[j] for j in const])
    ratrank, res = congruences(vb)
    n = len(monos)
    # rational span test: is each candidate in the affine Q-span of the B3 sample?
    v0 = vb[0]
    A = sp.Matrix([[a - b for a, b in zip(v, v0)] for v in vb[1:]])
    outside = 0
    for v in vc:
        B = A.col_join(sp.Matrix([[a - b for a, b in zip(v, v0)]]))
        if B.rank() > ratrank:
            outside += 1
    print(f"rank of the B3 difference lattice over Q: {ratrank} (of {n} coordinates); "
          f"candidates outside the affine Q-span: {outside}")
    diffs = [[a - b for a, b in zip(v, v0)] for v in vb[1:]]
    try:
        print("elementary divisors of the B3 difference lattice:", smith(diffs))
    except Exception as e:
        print("smith failed:", e)
    for p, (rk, basis) in res.items():
        extra = n - rk - (n - ratrank)
        if extra <= 0:
            continue
        print(f"mod {p}: rank {rk} < {ratrank}; functionals constant mod {p} on B3 that are not constant over Q:")
        for L in basis:
            # keep only functionals that are not rational relations (i.e. not constant on all B3 vectors over Z)
            vals_b = {sum(a * b for a, b in zip(L, v)) for v in vb}
            if len(vals_b) == 1:
                continue
            cb = {x % p for x in vals_b}
            vals_c = [sum(a * b for a, b in zip(L, v)) % p for v in vc]
            ok = sum(1 for x in vals_c if x in cb)
            print(f"   L = {L}  value on B3 mod {p}: {sorted(cb)}; candidates with the same value: {ok}/{len(vc)}")

if __name__ == '__main__':
    main()
