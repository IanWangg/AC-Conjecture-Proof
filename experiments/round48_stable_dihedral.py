#!/usr/bin/env python3
"""Round 48 `stable` (research/round-48-stable.md, section 3): the dihedral boundary test (Corollary D.2), a
polynomial-time special case of Theorem D, by linear algebra over F_p (no GAP).

For a character chi: Gamma -> {+-1} (an element of H^1(Gamma; F_2), tree-gauged) and a prime p, a crossed
homomorphism c in Z^1(Gamma; F_p^chi) gives rho(e): x -> chi(e) x + c(e) (mod p) on the fibre F_p (traversing e
forward).  rho(Gamma) is transitive on F_p iff c is not a coboundary (p prime: a subgroup of the dihedral group
without a fixed point contains the rotations).  rho(H_Sigma) has a fixed point iff c restricted to the Sigma graph
is a coboundary there.  So Gamma is not free (Theorem D) as soon as
    Z_Sigma := { c in Z^1 : c|Sigma in B^1(Sigma) }  is larger than  B^1(Gamma).
The program computes dim Z_Sigma and dim B^1 exactly for every chi and p in PRIMES, and for the first obstruction
writes an explicit BCERT line (the affine action on p points; checked by round48_stable_bcheck.py).

  python3 -B round48_stable_dihedral.py LT OUTPREFIX [--primes 2,3,5,7] [--rows a:b]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402


def rref(rows, ncols, p):
    """row-reduce a list of dict rows {col: val} mod p; returns list of (pivot col, row dict) in echelon form"""
    piv = {}
    for r in rows:
        r = {k: v % p for k, v in r.items() if v % p}
        while r:
            c = min(r)
            if c in piv:
                pr = piv[c]
                f = r[c]
                for k, v in pr.items():
                    r[k] = (r.get(k, 0) - f * v) % p
                    if r[k] == 0:
                        del r[k]
            else:
                inv = pow(r[c], p - 2, p) if p > 2 else 1
                r = {k: (v * inv) % p for k, v in r.items()}
                # reduce other pivots by r (keep full reduction optional)
                piv[c] = r
                break
    return piv


def nullspace(rows, ncols, p):
    """basis of the solution space of the homogeneous system (list of dicts) over F_p, as lists"""
    piv = rref(rows, ncols, p)
    # back-substitute to reduced form
    cols = sorted(piv, reverse=True)
    for c in cols:
        r = piv[c]
        for c2 in list(r):
            if c2 != c and c2 in piv and c2 > c:
                pass
    free = [j for j in range(ncols) if j not in piv]
    basis = []
    for fj in free:
        x = [0] * ncols
        x[fj] = 1
        for c in sorted(piv, reverse=True):
            r = piv[c]
            s = sum(v * x[k] for k, v in r.items() if k != c) % p
            x[c] = (-s) % p
        basis.append(x)
    return basis


def rank(rows, ncols, p):
    return len(rref(rows, ncols, p))


def setup(code):
    V, partner, perm = decode(code)
    edges = [h for h in range(4 * V) if h < partner[h]]
    eidx = {h: i for i, h in enumerate(edges)}
    tail = [h // 4 for h in edges]
    head = [partner[h] // 4 for h in edges]

    def step(h):
        h2 = partner[h]
        return (eidx[h], 1) if h < h2 else (eidx[h2], -1)
    fcs = [([step(4 * cv + co) for (cv, ci, co) in cyc], tw) for cyc, tw in faces(V, partner, perm)]
    sig = []                       # Sigma adjacencies (x, y, edge, sign): traversal of edge from triangle x to y
    for h in range(4 * V):
        if h > partner[h]:
            continue               # each adjacency once, from the tail side
        v, j = h // 4, h % 4
        w = partner[h] // 4
        for i in range(4):
            if i != j:
                sig.append((4 * v + i, 4 * w + perm[h][i], eidx[h]))
    return V, edges, tail, head, fcs, sig


def characters(V, edges, tail, head, fcs):
    """all homomorphisms Gamma -> {+-1}, as 0/1 vectors on edges vanishing on a BFS tree"""
    ne = len(edges)
    adj = [[] for _ in range(V)]
    for e in range(ne):
        adj[tail[e]].append((head[e], e))
        adj[head[e]].append((tail[e], e))
    seen, tree, q = {0}, set(), [0]
    while q:
        v = q.pop()
        for w, e in adj[v]:
            if w not in seen:
                seen.add(w)
                tree.add(e)
                q.append(w)
    rows = [{e: 1} for e in tree]
    for st, tw in fcs:
        if not tw:
            r = {}
            for e, s in st:
                r[e] = (r.get(e, 0) + 1) % 2
            rows.append(r)
    basis = nullspace(rows, ne, 2)
    out = []
    for m in range(1 << len(basis)):
        x = [0] * ne
        for j, b in enumerate(basis):
            if m >> j & 1:
                x = [(a + bb) % 2 for a, bb in zip(x, b)]
        out.append(x)
    return out, len(basis)


def test(V, edges, tail, head, fcs, sig, chi01, p):
    """returns an explicit c (list mod p) in Z_Sigma minus B, or None"""
    ne = len(edges)
    chi = [(-1) ** b for b in chi01]
    # unknowns: c_e (0..ne-1), b_x (ne .. ne + 4V - 1)
    nb = 4 * V
    rows = []
    for st, tw in fcs:
        # holonomy x -> M x + T; T = sum_j tau_j prod_{i > j} mu_i
        coef = {}
        M = 1
        for e, s in reversed(st):
            # processing from the last step backwards: current M = prod of multipliers after this step
            if s > 0:
                coef[e] = (coef.get(e, 0) + M) % p
            else:
                coef[e] = (coef.get(e, 0) - M * chi[e]) % p
            M *= chi[e]
        if tw and (M == -1 or p == 2):
            continue
        rows.append(coef)
    zrows = list(rows)
    for (x, y, e) in sig:
        # c_e = chi_e b_x - b_y
        r = {e: 1, ne + x: (-chi[e]) % p}
        r[ne + y] = (r.get(ne + y, 0) + 1) % p
        rows.append(r)
    W = nullspace(rows, ne + nb, p)
    # projection to c, and membership in B = { chi_e a_tail - a_head }
    Bgen = []
    for v in range(V):
        c = [0] * ne
        for e in range(ne):
            if tail[e] == v:
                c[e] = (c[e] + chi[e]) % p
            if head[e] == v:
                c[e] = (c[e] - 1) % p
        Bgen.append(c)
    rB = rank([{j: x for j, x in enumerate(c) if x} for c in Bgen], ne, p)
    for wv in W:
        c = wv[:ne]
        if any(c):
            rows2 = [{j: x for j, x in enumerate(cc) if x} for cc in Bgen + [c]]
            if rank(rows2, ne, p) > rB:
                # sanity: c is a cocycle
                for r in zrows:
                    assert sum(v * c[k] for k, v in r.items()) % p == 0
                return c
    return None


def main():
    lt, outp = sys.argv[1], sys.argv[2]
    primes = [int(x) for x in sys.argv[sys.argv.index('--primes') + 1].split(',')] if '--primes' in sys.argv \
        else [2, 3, 5, 7]
    rows = [l.split() for l in open(lt) if l.strip()]
    a, b = 0, len(rows)
    if '--rows' in sys.argv:
        a, b = (int(x) for x in sys.argv[sys.argv.index('--rows') + 1].split(':'))
    fv = open(outp + '.dver', 'w')
    fc = open(outp + '.dcert', 'w')
    tally = {}
    for i in range(a, b):
        p_ = rows[i]
        code = ' '.join(p_[2:])
        V, edges, tail, head, fcs, sig = setup(code)
        chars, dimH1 = characters(V, edges, tail, head, fcs)
        found = None
        for p in primes:
            for chi01 in chars:
                c = test(V, edges, tail, head, fcs, sig, chi01, p)
                if c is not None:
                    found = (p, chi01, c)
                    break
            if found:
                break
        if found:
            p, chi01, c = found
            chi = [(-1) ** bb for bb in chi01]
            imgs = [[(chi[e] * x + c[e]) % p for x in range(p)] for e in range(len(edges))]
            rho = ';'.join('.'.join(map(str, im)) for im in imgs)
            fc.write('BCERT dihedral%d n=%d rho=%s code=%s\n' % (p, p, rho, code))
            verdict = 'NONFREE_D%d' % p
        else:
            verdict = 'NO_DIHEDRAL_OBSTRUCTION'
        tally[verdict] = tally.get(verdict, 0) + 1
        fv.write('%d dimH1F2=%d %s\n' % (i + 1, dimH1, verdict))
    for k in sorted(tally):
        print('# %s %d' % (k, tally[k]))


if __name__ == '__main__':
    main()
