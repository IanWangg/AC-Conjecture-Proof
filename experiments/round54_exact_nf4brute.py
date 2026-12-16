#!/usr/bin/env python3
"""Round 54, track exact: an independent brute-force check of the fold-pocket step of Lemma NF4 (Round 53, research/round-53-exact.md
section 1.2; second reading in research/round-54-exact.md section 1).

The fold pocket Z of Lemma NF / NF4 (ii) is a disc bounded by an arc sigma_Z of v (m >= 1 runs, i.e. m - 1 spoke junctions) and a
path pi of k interior edges from b_Y (end of Y's run) through the k - 1 inner vertices of pi to b_X (end of X's run); one inner
vertex z of pi (the end of epsilon, the switch) has no edge into Z, every other inner vertex of pi and every spoke junction has
exactly one, b_X and b_Y have none; every inner vertex of Z has degree 3 (Lemma NF4, "Degrees").  The graph G of the edges inside Z
is then a plane graph whose leaves are the m - 1 spokes and the k - 2 pi-ports.  This program does NOT use the forest count of the
proof: it enumerates

  (F) every plane forest G with these leaves (every non-crossing partition of the ports into blocks of size >= 2, every plane
      trivalent tree on each block), and
  (U) every plane graph G with one bounded face of length L (a cycle of length L with a plane trivalent tree, possibly a single
      edge, hanging off each cycle vertex) and any plane forest on the remaining ports,

computes all faces of G inside Z (boundary walks), and for each face its number r of sigma_Z runs and its number i of interior
edges of M (edges of G, counted with multiplicity, plus pi-edges).  With all vertices of degree 3 the curvature of Z is the sum of
kappa(face) = 6 - i - 2r, which must equal k (pocket identity with F = 3 far-side edges): asserted for every configuration (a check
of the enumeration).  A configuration is ADMISSIBLE if it violates none of the facts the lemma may use:
  no face has r >= 2 (NP4 (i)), every face with r = 1 has i >= 3 (v Dehn-reduced, 2 P2 < n: no 1- or 2-site), every face with
  r = 0 has i >= 7 (C(7)), the number s_Z of faces with r = 1, i = 3 (shells) is <= 4 (sigma <= 4).
Lemma NF4 (ii) claims: for k = 2, 3, 4 there is no admissible configuration.  The program counts configurations and admissible
ones for every k, switch position and m up to MMAX, for forests (F) and for one bounded face of length L = 7 .. 6 + (4 - k) (U)
(a bounded face has r = 0, so it has i = L >= 7 and defect L - 6 <= D_Z <= 4 - k; two bounded faces need 4 - k >= 2, i.e. k = 2,
whose forest count is c(G) = 0; the case k = 2 with two bounded faces is not enumerated).

usage: round54_exact_nf4brute.py MMAX [KMAX [MODE]]
  MODE strict (default) | shells5 (positive control: allow s_Z <= 5) | i2 (positive control: allow r = 1, i = 2)
"""
import sys, itertools, functools


@functools.lru_cache(maxsize=None)
def trees(p):
    """plane trivalent trees with leaves 0..p-1 in ccw order: list of tuples d[(a, b)] = tree distance between leaf a and leaf b,
    returned as tuples of the distances between cyclically consecutive leaves (j, j+1 mod p), and all-pairs not needed"""
    # a tree with p leaves = the edge from leaf 0 to a binary tree on leaves 1..p-1 (in order); full binary trees on q = p - 1
    # ordered leaves; for p = 2 a single edge.  We return, for each tree, the list of depths needed: dist(leaf j, leaf j+1).
    def binary(q):
        # full binary trees on q ordered leaves: return list of (depth list of the leaves, consecutive-distance list)
        if q == 1:
            return [((0,), ())]
        out = []
        for a in range(1, q):
            for dl, cl in binary(a):
                for dr, cr in binary(q - a):
                    depths = tuple(d + 1 for d in dl) + tuple(d + 1 for d in dr)
                    # distance between last leaf of left and first leaf of right: (dl[-1] + 1) + (dr[0] + 1)
                    cons = cl + (dl[-1] + dr[0] + 2,) + cr
                    out.append((depths, cons))
        return out
    if p == 2:
        return [(1, 1)]
    res = []
    for depths, cons in binary(p - 1):
        # leaf 0 is attached by one edge to the root of the binary tree: dist(0, j) = depths[j-1] + 1
        d01 = depths[0] + 1
        dlast0 = depths[-1] + 1
        res.append((d01,) + cons + (dlast0,))   # dist(0,1), dist(1,2), ..., dist(p-2,p-1), dist(p-1,0)
    return res


@functools.lru_cache(maxsize=None)
def unicyclic(p, L):
    """plane graphs: a cycle of length L, a rooted plane trivalent tree (or a single edge) hanging off each cycle vertex outward,
    p leaves in total in ccw order.  Return tuples of consecutive distances along the outer boundary walk (p entries)."""
    @functools.lru_cache(maxsize=None)
    def rooted(q):
        # rooted trees hanging from a cycle vertex c by one edge, q >= 1 leaves: (depths from c of the leaves in order, consecutive dists)
        if q == 1:
            return [((1,), ())]
        out = []
        for a in range(1, q):
            for dl, cl in rooted(a):
                for dr, cr in rooted(q - a):
                    # the edge c - x, x has two subtrees: depths +1
                    depths = tuple(d + 1 for d in dl) + tuple(d + 1 for d in dr)
                    cons = cl + (dl[-1] + dr[0],) + cr
                    out.append((depths, cons))
        return out
    res = set()
    for comp in compositions(p, L):
        for parts in itertools.product(*[rooted(q) for q in comp]):
            cons = []
            for j in range(L):
                dj, cj = parts[j]
                cons.extend(cj)
                dn = parts[(j + 1) % L][0]
                cons.append(dj[-1] + 1 + dn[0])      # last leaf of subtree j -> c_j -> c_{j+1} -> first leaf of subtree j+1
            # cons[t] = dist(leaf t, leaf t+1) for t = 0..p-1 (cyclic); leaf 0 may sit anywhere in its subtree: all rotations
            for sft in range(p):
                res.add(tuple(cons[sft:] + cons[:sft]))
    return sorted(res)


def compositions(p, L):
    if L == 1:
        if p >= 1: yield (p,)
        return
    for a in range(1, p - L + 2):
        for rest in compositions(p - a, L - 1):
            yield (a,) + rest


def noncrossing_partitions(items):
    """all non-crossing partitions of the cyclically ordered list items into blocks of size >= 2"""
    if not items:
        yield []
        return
    first = items[0]
    rest = items[1:]
    # the block of `first`: choose a subset S of rest (size >= 1); the gaps between consecutive chosen elements must be partitioned
    # independently (non-crossing)
    n = len(rest)
    for size in range(1, n + 1):
        for S in itertools.combinations(range(n), size):
            gaps = []
            prev = -1
            for s in S:
                gaps.append(rest[prev + 1:s]); prev = s
            gaps.append(rest[prev + 1:])
            block = [first] + [rest[s] for s in S]
            for parts in itertools.product(*[list(noncrossing_partitions(g)) for g in gaps]):
                yield [block] + [b for part in parts for b in part]


def faces(m, k, sw, blocks, uni):
    """ports: boundary positions; returns list of (r, i) of the faces of G in Z (bounded faces of a unicyclic block added).
    Boundary vertices ccw: 0 = b_Y, 1..m-1 spokes, m = b_X, m+1..m+k-1 inner vertices of pi (m+sw = z, the switch).
    Boundary edges: (t, t+1) for t = 0..m-1 are sigma_Z (runs); (t, t+1 mod m+k) for t = m..m+k-1 are pi-edges."""
    NB = m + k
    ports = [t for t in range(1, m)] + [m + t for t in range(1, k) if t != sw]
    if not ports:
        return [(m, k)]   # one face: all of sigma_Z (m runs) and pi (k edges)  [m >= 2 gives r >= 2]
    nxt = {ports[j]: ports[(j + 1) % len(ports)] for j in range(len(ports))}
    pred = {}; plen = {}
    for blk, cons in blocks:   # blk: ports in ccw order; cons[j] = dist(blk[j], blk[j+1 mod])
        q = len(blk)
        for j in range(q):
            pred[blk[(j + 1) % q]] = blk[j]; plen[blk[(j + 1) % q]] = cons[j]   # path from blk[j+1] back to blk[j]
    seen = set(); out = []
    for p0 in ports:
        if p0 in seen: continue
        r = 0; i = 0; p = p0
        while True:
            seen.add(p)
            q = nxt[p]
            # arc p -> q ccw along the boundary
            t = p
            while t != q:
                t2 = (t + 1) % NB
                if t < m: r += 1          # sigma_Z edge (t, t+1), t in 0..m-1
                else: i += 1              # pi-edge
                t = t2
            i += plen[q]
            p = pred[q]
            if p == p0: break
        out.append((r, i))
    for L in uni:
        out.append((0, L))
    return out


def main():
    MMAX = int(sys.argv[1]); KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    MODE = sys.argv[3] if len(sys.argv) > 3 else 'strict'
    IMIN1 = 2 if MODE == 'i2' else 3; SMAX = 5 if MODE == 'shells5' else 4
    print('# mode %s: r = 1 needs i >= %d, s_Z <= %d' % (MODE, IMIN1, SMAX))
    grand = 0
    for k in range(2, KMAX + 1):
        Ls = list(range(7, 7 + (4 - k) + 1)) if 4 - k >= 1 else []
        for m in range(1, MMAX + 1):
            for sw in range(1, k):
                ports = [t for t in range(1, m)] + [m + t for t in range(1, k) if t != sw]
                tot = adm = 0; minr = {}
                cases = []
                # (F) forests
                for part in noncrossing_partitions(ports):
                    cases.append(('F', part, None))
                # (U) one block unicyclic with cycle length L
                for L in Ls:
                    for part in noncrossing_partitions(ports):
                        for bi in range(len(part)):
                            cases.append(('U', part, (bi, L)))
                    # also: a unicyclic block may have a single leaf subtree per cycle vertex only if it has >= L leaves
                for kind, part, extra in cases:
                    opts = []
                    for bi, blk in enumerate(part):
                        if extra is not None and bi == extra[0]:
                            us = unicyclic(len(blk), extra[1]) if len(blk) >= extra[1] else []
                            opts.append([(blk, c) for c in us])
                        else:
                            opts.append([(blk, c) for c in trees(len(blk))])
                    if any(not o for o in opts): continue
                    uni = [extra[1]] if extra is not None else []
                    for choice in itertools.product(*opts):
                        fs = faces(m, k, sw, list(choice), uni)
                        kap = sum(6 - i - 2 * r for r, i in fs)
                        assert kap == k, (k, m, sw, part, choice, fs, kap)
                        tot += 1
                        ok = True; sZ = 0
                        for r, i in fs:
                            if r >= 2: ok = False; break
                            if r == 1 and i < IMIN1: ok = False; break
                            if r == 0 and i <= 6: ok = False; break
                            if r == 1 and i == 3: sZ += 1
                        if ok and sZ > SMAX: ok = False
                        if ok:
                            adm += 1
                            print('ADMISSIBLE k %d m %d switch %d %s %s faces %s' % (k, m, sw, kind, part, fs), flush=True)
                grand += tot
                print('k %d m %2d switch %d configurations %8d admissible %d' % (k, m, sw, tot, adm), flush=True)
    print('# total configurations %d' % grand)


if __name__ == '__main__':
    main()
