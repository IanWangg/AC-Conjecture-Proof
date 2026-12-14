#!/usr/bin/env python3
"""Round 37 `stable`: independent line checker for the non-freeness certificates of round37_stable_exact.cpp.

A certificate line reads
    CERT kind n=N p=P dim=D pred_r=R pred_a=A rho=E_0,E_1,...,E_{2V-1} code=c_0 c_1 ...
where `code` is a canonical code of a special polyhedron (slot encoding, round35_stable_mm) and E_e is the image of
the e-th edge of the singular graph (edges ordered by their smaller half-edge h < partner[h]) as a permutation of
{0..N-1} written as a digit string (point d -> E_e[d], right action).

The checker does not use the C++ program's presentation.  It decodes the code with Round 34's decoder, traces the
faces with Round 34's `faces` (twistedness included), and then:
  1. checks that the edge images define a homomorphism Gamma(P) -> S_N: the holonomy of every untwisted face is the
     identity and that of every twisted face is an involution (Gamma = pi_1 of the graph with untwisted faces and
     squared twisted faces attached, round-35-stable Lemma 1.1);
  2. builds the N-fold cover of this 2-complex (V*N vertices, 2V*N edges, one lifted cell per face and fibre point,
     attached along the lift of the face word, squared for twisted faces), checks that it is connected (the action
     is transitive), and computes dim H_1(cover; F_P) = (2VN - VN + 1) - rank_P(boundary matrix) by its own Gaussian
     elimination; the cover's fundamental group is the point stabiliser H, so this is dim H_1(H; F_P);
  3. computes the Kurosh prediction of Lemma 1.1 of research/round-37-stable.md for Gamma = (Z/2)^{*k}:
     a = sum over twisted faces of fix(hol f), r = 1 - N + sum of the numbers of 2-cycles of hol f,
     predicted dim = r + (a if P = 2 else 0);
  4. accepts the line iff the claimed dim, r, a are reproduced and dim != predicted dim (a proof that
     Gamma(P) is not (Z/2)^{*k}, hence by Theorem 1.3' that P does not meet the cover criterion).

  python3 -B round37_stable_certcheck.py CERTFILE [CERTFILE ...] [--negctl]
  --negctl: perturb every line (claimed dim + 1) and require that every line is rejected.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402


def rank_mod(rows, ncols, p):
    M = [[x % p for x in r] for r in rows]
    rank, col, nr = 0, 0, len(M)
    while rank < nr and col < ncols:
        piv = next((i for i in range(rank, nr) if M[i][col]), None)
        if piv is None:
            col += 1
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], p - 2, p)
        M[rank] = [(x * inv) % p for x in M[rank]]
        for i in range(rank + 1, nr):
            if M[i][col]:
                c = M[i][col]
                M[i] = [(a - c * b) % p for a, b in zip(M[i], M[rank])]
        rank += 1
        col += 1
    return rank


def check_line(line, negctl=False):
    head, code = line.split(" code=")
    parts = head.split()
    assert parts[0] == "CERT"
    kv = dict(x.split("=", 1) for x in parts[2:])
    n, p, dim, pr, pa = (int(kv[x]) for x in ("n", "p", "dim", "pred_r", "pred_a"))
    if negctl:
        dim += 1
    imgs = [[int(ch) for ch in s] for s in kv["rho"].split(",")]
    V, partner, perm = decode(code.strip())
    edges = [h for h in range(4 * V) if h < partner[h]]
    eidx = {h: i for i, h in enumerate(edges)}
    if len(imgs) != len(edges) or any(sorted(im) != list(range(n)) for im in imgs):
        return False, "bad edge images"
    inv = [[0] * n for _ in imgs]
    for i, im in enumerate(imgs):
        for d in range(n):
            inv[i][im[d]] = d
    fcs = faces(V, partner, perm)
    k = sum(1 for _, t in fcs if t)
    # face words as lists of (edge index, sign, start vertex); holonomy (right action)
    a = c2 = 0
    cells = []  # (list of (edge, sign, vertex at start of the step)), squared for twisted faces
    for cyc, tw in fcs:
        steps = []
        for (cv, ci, co) in cyc:
            h = 4 * cv + co
            h2 = partner[h]
            if h < h2:
                steps.append((eidx[h], +1, cv, h2 // 4))
            else:
                steps.append((eidx[h2], -1, cv, h2 // 4))
        hol = list(range(n))
        for d in range(n):
            x = d
            for e, s, _, _ in steps:
                x = imgs[e][x] if s > 0 else inv[e][x]
            hol[d] = x
        if not tw:
            if hol != list(range(n)):
                return False, "untwisted holonomy not trivial"
            cells.append(steps)
        else:
            if any(hol[hol[d]] != d for d in range(n)):
                return False, "twisted holonomy not an involution"
            a += sum(1 for d in range(n) if hol[d] == d)
            c2 += sum(1 for d in range(n) if hol[d] > d)
            cells.append(steps + steps)
    r = 1 - n + c2
    # cover: vertex (v, d) -> v*n + d; edge (e, d) from (tail(e), d) to (head(e), img_e(d)) -> e*n + d
    tail = {}
    for i, h in enumerate(edges):
        tail[i] = (h // 4, partner[h] // 4)
    # connectivity
    par = list(range(V * n))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for i in range(len(edges)):
        u, w = tail[i]
        for d in range(n):
            ra, rb = find(u * n + d), find(w * n + imgs[i][d])
            par[ra] = rb
    ncomp = len({find(x) for x in range(V * n)})
    if ncomp != 1:
        return False, "action not transitive (cover disconnected)"
    rows = []
    for steps in cells:
        u0 = steps[0][2]
        for d0 in range(n):
            row = [0] * (len(edges) * n)
            d = d0
            vcur = u0
            for e, s, vstart, vend in steps:
                assert vstart == vcur
                if s > 0:
                    row[e * n + d] += 1
                    d = imgs[e][d]
                else:
                    d = inv[e][d]
                    row[e * n + d] -= 1
                vcur = vend
            assert d == d0 and vcur == u0
            rows.append(row)
    ne, nv = len(edges) * n, V * n
    got = ne - nv + 1 - rank_mod(rows, ne, p)
    want = r + (a if p == 2 else 0)
    if (r, a) != (pr, pa):
        return False, "prediction mismatch: own (r, a) = (%d, %d), claimed (%d, %d)" % (r, a, pr, pa)
    if got != dim:
        return False, "dim mismatch: own %d, claimed %d" % (got, dim)
    if got == want:
        return False, "no deviation from the free value"
    return True, "ok: k=%d n=%d p=%d dim=%d free value %d" % (k, n, p, got, want)


def main():
    files = [x for x in sys.argv[1:] if not x.startswith("--")]
    neg = "--negctl" in sys.argv
    tot = ok = 0
    from collections import Counter
    kinds = Counter()
    for fn in files:
        for line in open(fn):
            if not line.startswith("CERT"):
                continue
            tot += 1
            good, msg = check_line(line.rstrip("\n"), negctl=neg)
            if good:
                ok += 1
                kinds[line.split()[1]] += 1
            elif not neg:
                print("REJECTED:", msg, "|", line[:120])
    print("%s: %d certificate lines, %d accepted%s; accepted by kind %s"
          % (",".join(os.path.basename(f) for f in files), tot, ok, " (NEGATIVE CONTROL)" if neg else "", dict(kinds)))


if __name__ == "__main__":
    main()
