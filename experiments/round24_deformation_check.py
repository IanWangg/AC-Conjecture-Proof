#!/usr/bin/env python3
"""Independent second implementation for Round 24, track `deformation`.

Recomputes the Hom counts H and the twisted torsion sums T reported in
results/round24_deformation_invariants.json with different algorithms and
different matrix realizations, and compares:

  * groups are built differently: SL(2,p) by listing all 2x2 matrices of
    determinant 1 over F_p; S3 through its action on the sum-zero lattice
    of Z^3 (basis e1-e2, e2-e3), doubled; A5 as permutation tuples;
  * homomorphisms are enumerated by brute force over G^n (no backtracking);
  * Fox derivatives are evaluated through the Magnus-type embedding
    x_j -> [[rho(x_j), delta_ij I], [0, I]] (block 2x2 matrices), not by
    prefix sums;
  * determinants are computed by Gaussian elimination over Fractions (exact)
    or by a column-pivoting elimination mod p.

It also recomputes the order-averaged k^G contraction by explicit
enumeration of permutations (no dynamic programming) on small cases, checks
the reading-order formula K_read(P) = #Hom(P*_read, G), and checks
Proposition 4 of the report entrywise: for every substitution pair and every
rho in Hom(G_psi, G) (G = S3 doubled over Z, SL(2,3) mod 3, SL(2,5) mod 5),
rho(d psi(r_j)/d x_i) = sum_m A_jm rho(d w_m/d x_i), and the two presentations
have the same Hom set.

Usage: python3 experiments/round24_deformation_check.py results/round24_deformation_invariants.json
"""
from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from math import factorial

LET = "xyzuvw"


def parse(s, letters=LET):
    out = []
    for ch in s:
        i = letters.index(ch.lower()) + 1
        a = i if ch == ch.lower() else -i
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out


def subst(w, imgs):
    out = []
    for a in w:
        img = imgs[abs(a) - 1]
        seq = img if a > 0 else [-b for b in reversed(img)]
        for b in seq:
            if out and out[-1] == -b:
                out.pop()
            else:
                out.append(b)
    return out


# ------------------------------------------------------------------ groups

class Group:
    def __init__(self, name, elements, mul, d=None, mod=None, matrix=None):
        self.name, self.elements, self.mul, self.d, self.mod = name, elements, mul, d, mod
        self.matrix = matrix  # element -> d x d list matrix (for T)
        self.e = next(g for g in elements if all(mul(g, h) == h for h in elements[:5]))
        self.inv = {g: next(h for h in elements if mul(g, h) == self.e) for g in elements}


def matmul(A, B, mod=None):
    n, k, m = len(A), len(B), len(B[0])
    C = [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]
    if mod:
        C = [[v % mod for v in row] for row in C]
    return C


def sl2(p):
    els = []
    for a, b, c, d in itertools.product(range(p), repeat=4):
        if (a * d - b * c) % p == 1:
            els.append(((a, b), (c, d)))

    def mul(g, h):
        return tuple(tuple(v for v in row) for row in matmul(g, h, p))
    return Group(f"SL(2,{p})", els, mul, d=2, mod=p, matrix=lambda g: [list(r) for r in g])


def s3_doubled():
    perms = list(itertools.permutations(range(3)))

    def mul(g, h):  # (g h)(i) = g(h(i))
        return tuple(g[h[i]] for i in range(3))

    def std(g):
        # matrix of the permutation action e_i -> e_{g(i)} on basis f1 = e1-e2, f2 = e2-e3
        def vec(i):
            v = [0, 0, 0]
            v[g[i]] = 1
            return v
        cols = []
        for (i, j) in ((0, 1), (1, 2)):
            vi, vj = vec(i), vec(j)
            u = [vi[t] - vj[t] for t in range(3)]   # = a f1 + b f2 with u = (a, b - a, -b)
            a, b = u[0], -u[2]
            assert u[1] == b - a
            cols.append([a, b])
        M = [[cols[0][0], cols[1][0]], [cols[0][1], cols[1][1]]]
        Z = [[0, 0], [0, 0]]
        return [M[0] + Z[0], M[1] + Z[1], Z[0] + M[0], Z[1] + M[1]]
    return Group("S3 doubled", perms, mul, d=4, mod=None, matrix=std)


def a5_perm():
    def sign(p):
        s, seen = 1, set()
        for i in range(5):
            if i in seen:
                continue
            j, L = i, 0
            while j not in seen:
                seen.add(j)
                j = p[j]
                L += 1
            if L % 2 == 0:
                s = -s
        return s
    els = [p for p in itertools.permutations(range(5)) if sign(p) == 1]
    return Group("A5", els, lambda g, h: tuple(g[h[i]] for i in range(5)))


# ------------------------------------------------------------------ Hom and T

def evalw(G, w, imgs):
    g = G.e
    for a in w:
        h = imgs[abs(a) - 1]
        g = G.mul(g, h if a > 0 else G.inv[h])
    return g


def homs(G, n, rels):
    for imgs in itertools.product(G.elements, repeat=n):
        if all(evalw(G, r, imgs) == G.e for r in rels):
            yield imgs


def det_frac(M):
    A = [[Fraction(v) for v in row] for row in M]
    n = len(A)
    det = Fraction(1)
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(A[r][c]))
        if A[piv][c] == 0:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            if f:
                for k in range(c, n):
                    A[r][k] -= f * A[c][k]
    assert det.denominator == 1
    return int(det)


def det_p(M, p):
    A = [[v % p for v in row] for row in M]
    n = len(A)
    det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c]), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det = det * A[c][c] % p
        iv = pow(A[c][c], -1, p)
        for r in range(c + 1, n):
            f = A[r][c] * iv % p
            for k in range(c, n):
                A[r][k] = (A[r][k] - f * A[c][k]) % p
    return det % p


def magnus_fox(G, w, i, imgs):
    """rho(dw/dx_i) via products of block matrices [[rho(x), delta I],[0, I]]."""
    d, mod = G.d, G.mod
    I = [[1 if a == b else 0 for b in range(d)] for a in range(d)]
    Z = [[0] * d for _ in range(d)]

    def block(A, B):
        return [A[r] + B[r] for r in range(d)] + [Z[r] + I[r] for r in range(d)]

    M = block(I, Z)
    for a in w:
        j = abs(a)
        R = G.matrix(imgs[j - 1])
        D = I if j == i else Z
        if a > 0:
            L = block(R, D)
        else:
            Rinv = G.matrix(G.inv[imgs[j - 1]])
            L = block(Rinv, [[-v for v in row] for row in matmul(Rinv, D)])
        M = matmul(M, L, mod)
    return [row[d:] for row in M[:d]]


def T_value(G, n, rels):
    assert len(rels) == n
    tot = 0
    for imgs in homs(G, n, rels):
        d = G.d
        big = [[0] * (n * d) for _ in range(n * d)]
        for j, r in enumerate(rels):
            for i in range(1, n + 1):
                B = magnus_fox(G, r, i, imgs)
                for a in range(d):
                    for b in range(d):
                        big[j * d + a][(i - 1) * d + b] = B[a][b]
        if G.mod:
            tot = (tot + det_p(big, G.mod)) % G.mod
        else:
            tot += det_frac(big)
    return tot


def prop4_matrix_check(G, psis, P_list):
    """Proposition 4, entrywise: for every substitution pair and every rho in Hom(G_psi, G),
    rho(d psi(r_j)/d x_i) == sum_m A_jm rho(d w_m / d x_i), and Hom sets of K_psi(P), K_psi(std) agree."""
    checked, bad = 0, []
    d, mod = G.d, G.mod
    for psn, (w1, w2) in psis.items():
        imgs = [parse(w1, "ab"), parse(w2, "ab")]
        H_std = set(homs(G, 2, imgs))
        for pn, (n, rels0) in P_list.items():
            rels = [subst(r, imgs) for r in rels0]
            A = [[sum(1 if a == i else -1 if a == -i else 0 for a in r) for i in (1, 2)] for r in rels0]
            H_sub = set(homs(G, 2, rels))
            checked += 1
            if H_sub != H_std:
                bad.append(["prop4 Hom sets differ", G.name, psn, pn])
            for rho in H_std:
                for j in range(2):
                    for i in (1, 2):
                        lhs = magnus_fox(G, rels[j], i, rho)
                        rhs = [[0] * d for _ in range(d)]
                        for m in range(2):
                            B = magnus_fox(G, imgs[m], i, rho)
                            for a in range(d):
                                for b in range(d):
                                    rhs[a][b] += A[j][m] * B[a][b]
                        if mod:
                            lhs = [[v % mod for v in row] for row in lhs]
                            rhs = [[v % mod for v in row] for row in rhs]
                        checked += 1
                        if lhs != rhs:
                            bad.append(["prop4 Fox identity fails", G.name, psn, pn, j, i])
    return checked, bad


# ------------------------------------------------------------------ k^G contraction

def occurrences(rels, n):
    occ = {i: [] for i in range(1, n + 1)}
    for j, r in enumerate(rels):
        for a in r:
            occ[abs(a)].append((j, 1 if a > 0 else -1))
    return occ


def K_avg_bruteforce(G, n, rels):
    occ = occurrences(rels, n)
    tot = Fraction(0)
    for hs in itertools.product(G.elements, repeat=len(rels)):
        wgt = Fraction(1)
        for i in range(1, n + 1):
            labels = [hs[j] if s > 0 else G.inv[hs[j]] for (j, s) in occ[i]]
            good = 0
            for perm in itertools.permutations(range(len(labels))):
                g = G.e
                for t in perm:
                    g = G.mul(g, labels[t])
                if g == G.e:
                    good += 1
            wgt *= Fraction(good, factorial(len(labels)))
            if not wgt:
                break
        tot += wgt
    return tot


def K_read_via_dual(G, n, rels):
    """#Hom(<h_1..h_m | prod_j h_j^{e_ji} (i = 1..n)>, G) with e_ji the exponent sum of x_i in r_j."""
    m = len(rels)
    E = [[sum(1 if a == i else -1 if a == -i else 0 for a in r) for i in range(1, n + 1)] for r in rels]
    dual = []
    for i in range(n):
        w = []
        for j in range(m):
            e = E[j][i]
            w += [j + 1] * e if e > 0 else [-(j + 1)] * (-e)
        dual.append(w)
    return sum(1 for _ in homs(G, m, dual))


def K_read_direct(G, n, rels):
    occ = occurrences(rels, n)
    cnt = 0
    for hs in itertools.product(G.elements, repeat=len(rels)):
        ok = True
        for i in range(1, n + 1):
            g = G.e
            for (j, s) in occ[i]:
                g = G.mul(g, hs[j] if s > 0 else G.inv[hs[j]])
            if g != G.e:
                ok = False
                break
        cnt += ok
    return cnt


# ------------------------------------------------------------------ data

def presentations():
    P = {}
    P["trivial <x,y|x,y>"] = (2, [parse("x"), parse("y")])
    P["AK(2)"] = (2, [parse("xxYYY"), parse("xyxYXY")])
    P["AK(3)"] = (2, [parse("xxxYYYY"), parse("xyxYXY")])
    P["Q8 <x,y|xyxY,yxyX>"] = (2, [parse("xyxY"), parse("yxyX")])
    P["2T=SL(2,3) <x,y|(xy)^2=x^3=y^3>"] = (2, [parse("xyxyXXX"), parse("xxxYYY")])
    P["2I=SL(2,5) <x,y|(xy)^2=x^3=y^5>"] = (2, [parse("xyxyXXX"), parse("xxxYYYYY")])
    P["B3/<x^3=y^3> (H_1=Z)"] = (2, [parse("xyxYXY"), parse("xxxYYY")])
    P["Z/3 <x|x^3>"] = (1, [parse("xxx")])
    P["Z/5 <x|x^5>"] = (1, [parse("xxxxx")])
    return P


def free_product(A, B):
    n, ra = A
    m, rb = B
    return (n + m, ra + [[a + n if a > 0 else a - n for a in r] for r in rb])


def main(argv):
    ref = json.load(open(argv[1]))
    S3, SL23, SL25, A5 = s3_doubled(), sl2(3), sl2(5), a5_perm()
    assert (len(S3.elements), len(SL23.elements), len(SL25.elements), len(A5.elements)) == (6, 24, 120, 60)
    key = {"S3": "S3 on std+std (Z)", "SL23": "SL(2,3) natural (F_3)", "SL25": "SL(2,5) natural (F_5)",
           "A5": "A5 (perm matrices)"}
    G_of = {"S3": S3, "SL23": SL23, "SL25": SL25, "A5": A5}
    report = {"checked": 0, "mismatches": []}

    def cmp(section, name, field, val):
        report["checked"] += 1
        rv = ref[section][name][field]
        if rv != val:
            report["mismatches"].append([section, name, field, rv, val])

    P = presentations()
    for name, (n, rels) in P.items():
        for g in ("S3", "SL23", "SL25", "A5"):
            cmp("values", name, f"H[{key[g]}]", sum(1 for _ in homs(G_of[g], n, rels)))
        for g in ("S3", "SL23", "SL25"):
            cmp("values", name, f"T[{key[g]}]", T_value(G_of[g], n, rels))

    for qn in ("Z/3", "Z/5", "Q8", "2T"):
        Q = {"Z/3": P["Z/3 <x|x^3>"], "Z/5": P["Z/5 <x|x^5>"], "Q8": P["Q8 <x,y|xyxY,yxyX>"],
             "2T": P["2T=SL(2,3) <x,y|(xy)^2=x^3=y^3>"]}[qn]
        for pn in ("AK(3)", "AK(2)", "std"):
            Pp = {"AK(3)": P["AK(3)"], "AK(2)": P["AK(2)"], "std": P["trivial <x,y|x,y>"]}[pn]
            n, rels = free_product(Q, Pp)
            for g in ("S3", "SL23"):
                cmp("free_products", f"{qn} * {pn}", f"H[{key[g]}]", sum(1 for _ in homs(G_of[g], n, rels)))
                cmp("free_products", f"{qn} * {pn}", f"T[{key[g]}]", T_value(G_of[g], n, rels))

    psis = {"Q8: w=(abaB, babA)": ("abaB", "babA"), "2T: w=(ababAAA, aaaBBB)": ("ababAAA", "aaaBBB"),
            "2I: w=(ababAAA, aaaBBBBB)": ("ababAAA", "aaaBBBBB"), "Z/3: w=(aab, bab)": ("aab", "bab"),
            "1: w=(abABa, b)": ("abABa", "b")}
    for psn, (w1, w2) in psis.items():
        imgs = [parse(w1, "ab"), parse(w2, "ab")]
        for pn in ("AK(3)", "AK(2)", "std"):
            Pp = {"AK(3)": P["AK(3)"], "AK(2)": P["AK(2)"], "std": P["trivial <x,y|x,y>"]}[pn]
            rels = [subst(r, imgs) for r in Pp[1]]
            for g in ("S3", "SL23", "SL25", "A5"):
                cmp("substitutions", f"{psn} | P={pn}", f"H[{key[g]}]", sum(1 for _ in homs(G_of[g], 2, rels)))
            for g in ("S3", "SL23", "SL25"):
                cmp("substitutions", f"{psn} | P={pn}", f"T[{key[g]}]", T_value(G_of[g], 2, rels))

    # Proposition 4 checked entrywise on all substitution pairs (S3 over Z, SL(2,3) mod 3, SL(2,5) mod 5)
    P_list = {"AK(3)": P["AK(3)"], "AK(2)": P["AK(2)"]}
    p4 = {}
    for g in ("S3", "SL23", "SL25"):
        c, b = prop4_matrix_check(G_of[g], psis, P_list)
        p4[key[g]] = c
        report["checked"] += c
        report["mismatches"] += b
    report["prop4_entrywise_checks"] = p4

    # k^G contraction checks with S3 as permutations (independent of the matrix S3 used before)
    S3p = Group("S3 perms", list(itertools.permutations(range(3))), lambda g, h: tuple(g[h[i]] for i in range(3)))
    kchk = {}
    for name in ("trivial <x,y|x,y>", "AK(2)", "AK(3)", "Q8 <x,y|xyxY,yxyX>"):
        n, rels = P[name]
        val = K_avg_bruteforce(S3p, n, rels)
        nm = {"trivial <x,y|x,y>": "trivial", "AK(2)": "AK(2)", "AK(3)": "AK(3)", "Q8 <x,y|xyxY,yxyX>": "Q8"}[name]
        report["checked"] += 1
        if str(val) != ref["K_avg_on"][nm]:
            report["mismatches"].append(["K_avg_on", nm, ref["K_avg_on"][nm], str(val)])
        kd, kr = K_read_direct(S3p, n, rels), K_read_via_dual(S3p, n, rels)
        kchk[nm] = {"K_avg": str(val), "K_read_direct": kd, "K_read_dual_presentation": kr}
        report["checked"] += 1
        if kd != kr:
            report["mismatches"].append(["K_read identity", nm, kd, kr])
    report["K_checks"] = kchk
    report["K_read_AK3_reference"] = ref["K_on_AK3_by_order"]["reading order"]
    report["all_agree"] = not report["mismatches"]
    print(json.dumps(report, indent=1))
    return 0 if report["all_agree"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
