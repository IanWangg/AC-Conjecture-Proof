#!/usr/bin/env python3
"""Round 46 `stable` (research/round-46-stable.md, section 2.2): independent second checks of the census of
round46_stable_census.cpp, sharing no code with it.

  python3 -B round46_stable_crosscheck.py member LT ACYC      programme codes (lines "tw V [status] code", e.g. Round
        45's V = 7 samples) -> face pairings -> our isomorphism signature (re-implemented here); every all-twisted
        contractible class must occur among the census's acyclic classes (ACYC = output of round46_stable_censussum.py)
  python3 -B round46_stable_crosscheck.py recheck ACYC V [--sample N] [--seed S]
        decode census signatures; recompute the edge classes (cells) with a separate union-find, the twisting, H_1 by
        an exact integer determinant over a different spanning tree (DFS from the last vertex), and the existence of a
        pi-corner system by brute force over all 3^V pairings (no backtracking).

  python3 -B round46_stable_crosscheck.py tree ACYC V [--sample N] [--seed S]
        Theorem B (section 1) on the census's acyclic classes, independently of the C++ code: builds the cell graph K
        (node = cell; at every vertex t and every pairing p of its ends one edge joining the cells of the two corners
        of p), checks for every U subset of the vertices (i) Rado's condition c(K_U) <= V + 1 - |U| and (ii) that the
        boundary of the sum of the cells of each component of K_U takes one value on the four edge-ends at every
        vertex of U (the local step of the proof), then finds a rainbow spanning tree by brute force over all 3^V
        choices and verifies that it yields a pi-corner system ((E): one pi-corner per cell; (V): chosen corners at a
        vertex pairwise opposite).

  python3 -B round46_stable_crosscheck.py random V N [--seed S]
        Theorem B beyond the census: N random face pairings of V tetrahedra (random matching of the 4V faces, random
        gluing maps, any twisting); those with a connected 1-skeleton, V + 1 cells and H_2(P; F_2) = 0 (rank of the
        cell boundaries mod 2 over all edges = number of cells) must pass the checks of mode tree.

Signature: for every tetrahedron in BFS order and every face 0..3 (new labels), one entry 24 * (new index of the
partner tetrahedron) + (index of the gluing map in S4, lexicographic order), minimised over all 24 V starts.
"""
import itertools
import random
import sys
from fractions import Fraction

S4 = list(itertools.permutations(range(4)))
IDX = {p: k for k, p in enumerate(S4)}


def inv(p):
    q = [0] * 4
    for x in range(4):
        q[p[x]] = x
    return tuple(q)


def mul(a, b):
    return tuple(a[b[x]] for x in range(4))


def signature(V, gt, gp):
    """gt[t][f] = partner tetrahedron, gp[t][f] = gluing map (tuple, vertex x of t -> vertex gp[x] of partner)"""
    best = None
    for s in range(V):
        for pi in S4:
            new = {s: 0}
            sig = {s: pi}
            order = [s]
            code = []
            q = 0
            while q < len(order):
                t = order[q]
                q += 1
                si = inv(sig[t])
                for fn in range(4):
                    f = si[fn]
                    w, ph = gt[t][f], gp[t][f]
                    if w not in new:
                        new[w] = len(order)
                        order.append(w)
                        sig[w] = mul(sig[t], inv(ph))
                    psi = mul(mul(sig[w], ph), si)
                    code.append(24 * new[w] + IDX[psi])
            if best is None or code < best:
                best = code
    return best


def from_programme(code):
    c = [int(x) for x in code.split()]
    V = c[0]
    assert len(c) == 13 + 20 * V
    gt = [[None] * 4 for _ in range(V)]
    gp = [[None] * 4 for _ in range(V)]
    for i in range(V):
        for l in range(4):
            b = 13 + (4 * i + l) * 5
            w, lp = c[b], c[b + 1]
            others = [t for t in range(4) if t != l]
            ph = [None] * 4
            ph[l] = lp
            for j, t in enumerate(others):
                ph[t] = c[b + 2 + j]
            assert sorted(ph) == [0, 1, 2, 3]
            gt[i][l], gp[i][l] = w, tuple(ph)
    for i in range(V):  # consistency of the pairing
        for l in range(4):
            w, ph = gt[i][l], gp[i][l]
            assert gt[w][ph[l]] == i and gp[w][ph[l]] == inv(ph)
    return V, gt, gp


def from_signature(V, sig):
    e = [int(x) for x in sig.strip('.').split('.')]
    assert len(e) == 4 * V
    gt = [[None] * 4 for _ in range(V)]
    gp = [[None] * 4 for _ in range(V)]
    for t in range(V):
        for f in range(4):
            gt[t][f], gp[t][f] = e[4 * t + f] // 24, S4[e[4 * t + f] % 24]
    for t in range(V):
        for f in range(4):
            w, ph = gt[t][f], gp[t][f]
            assert gt[w][ph[f]] == t and gp[w][ph[f]] == inv(ph)
    return gt, gp


def cells_of(V, gt, gp):
    """edge classes of T: union-find over (tet, edge) with orientation parity; returns list of (members, reversed)"""
    edges = [(x, y) for x in range(4) for y in range(x + 1, 4)]
    parent = {}
    parity = {}

    def find(a):
        p = 0
        while parent[a] != a:
            p ^= parity[a]
            a = parent[a]
        return a, p

    for t in range(V):
        for e in edges:
            parent[(t, e)] = (t, e)
            parity[(t, e)] = 0
    rev = {}
    for t in range(V):
        for f in range(4):
            w, ph = gt[t][f], gp[t][f]
            if (w, ph[f]) < (t, f):
                continue  # each pairing once
            for (x, y) in edges:
                if f in (x, y):
                    continue
                a, b = (t, (x, y)), (w, tuple(sorted((ph[x], ph[y]))))
                p = 1 if ph[x] > ph[y] else 0
                ra, pa = find(a)
                rb, pb = find(b)
                if ra != rb:
                    parent[rb] = ra
                    parity[rb] = pa ^ pb ^ p
                else:
                    rev[ra] = rev.get(ra, 0) | (pa ^ pb ^ p)
    classes = {}
    for k in parent:
        r, _ = find(k)
        classes.setdefault(r, []).append(k)
    return [(sorted(m), rev.get(r, 0)) for r, m in classes.items()]


def det_int(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    d = Fraction(1)
    for k in range(n):
        piv = next((r for r in range(k, n) if A[r][k] != 0), None)
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            d = -d
        d *= A[k][k]
        for r in range(k + 1, n):
            if A[r][k] != 0:
                fct = A[r][k] / A[k][k]
                for c in range(k, n):
                    A[r][c] -= fct * A[k][c]
    return int(d)


def h1_trivial(V, gt, gp, cls):
    """|det| = 1 for the cell boundaries over the non-tree edges of the 1-skeleton (DFS tree from the last vertex).
    Cells are traced as cycles of (tet, edge) incidences; each step crosses a face pairing = an edge of the 1-skeleton,
    oriented from the smaller (tet, face) to the larger."""
    pairs = sorted({min((t, f), (gt[t][f], gp[t][f][f])) for t in range(V) for f in range(4)})
    pid = {}
    for k, (t, f) in enumerate(pairs):
        pid[(t, f)] = (k, +1)
        w, ph = gt[t][f], gp[t][f]
        if (w, ph[f]) != (t, f):
            pid[(w, ph[f])] = (k, -1)
    # spanning tree by DFS from the last vertex
    adj = {}
    for k, (t, f) in enumerate(pairs):
        w = gt[t][f]
        adj.setdefault(t, []).append((w, k))
        adj.setdefault(w, []).append((t, k))
    seen = {V - 1}
    stack = [V - 1]
    tree = set()
    while stack:
        u = stack.pop()
        for (w, k) in adj[u]:
            if w not in seen:
                seen.add(w)
                tree.add(k)
                stack.append(w)
    assert len(seen) == V
    cols = [k for k in range(len(pairs)) if k not in tree]
    col = {k: i for i, k in enumerate(cols)}
    rows = []
    for members, _ in cls:
        # trace the cycle through the members
        start = members[0]
        t, e = start
        f0 = [f for f in range(4) if f not in e][0]
        row = [0] * len(cols)
        cur, exitf = (t, e), f0
        n = 0
        while True:
            t, e = cur
            k, sgn = pid[(t, exitf)]
            if k in col:
                row[col[k]] += sgn
            w, ph = gt[t][exitf], gp[t][exitf]
            ne = tuple(sorted((ph[e[0]], ph[e[1]])))
            jf = ph[exitf]
            nf = [f for f in range(4) if f not in ne and f != jf][0]
            cur, exitf = (w, ne), nf
            n += 1
            if cur == start:
                break
        assert n == len(members)
        rows.append(row)
    if len(rows) != len(cols):
        return False
    return abs(det_int(rows)) == 1


def pc_bruteforce(V, cls):
    pair_of = {(0, 1): 0, (2, 3): 0, (0, 2): 1, (1, 3): 1, (0, 3): 2, (1, 2): 2}
    opts = [set((t, pair_of[e]) for (t, e) in m) for m, _ in cls]
    for a in itertools.product(range(3), repeat=V):
        if all(any(a[t] == p for (t, p) in o) for o in opts):
            return a
    return None


PAIRS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


def tree_check(V, gt, gp, cls):
    """returns (rado_ok, uniform_ok, tree, system_ok); tet-edge e = (x, y) of tetrahedron t is the corner of the
    vertex t bounded by the two edge-ends (faces) not in e"""
    cell = {}
    for i, (m, _) in enumerate(cls):
        for k in m:
            cell[k] = i
    F = len(cls)
    kedge = [[(cell[(t, e1)], cell[(t, e2)]) for (e1, e2) in PAIRS] for t in range(V)]

    def comps(U):
        par = list(range(F))

        def fd(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for t in U:
            for (a, b) in kedge[t]:
                ra, rb = fd(a), fd(b)
                if ra != rb:
                    par[ra] = rb
        groups = {}
        for x in range(F):
            groups.setdefault(fd(x), []).append(x)
        return list(groups.values())
    rado_ok = uniform_ok = True
    for r in range(V + 1):
        for U in itertools.combinations(range(V), r):
            cs = comps(U)
            if len(cs) > V + 1 - len(U):
                rado_ok = False
            for X in cs:
                Xs = set(X)
                # coefficient of the boundary of sum(X) at the edge-end (t, f): the three sheets along face f of t
                # are the corners = tet-edges e with f not in e
                coef = {}
                for t in range(V):
                    for f in range(4):
                        coef[(t, f)] = sum(1 for e in itertools.combinations(range(4), 2)
                                           if f not in e and cell[(t, e)] in Xs) % 2
                for t in range(V):  # the same sheets seen from the other end of the edge of the 1-skeleton
                    for f in range(4):
                        if coef[(t, f)] != coef[(gt[t][f], gp[t][f][f])]:
                            uniform_ok = False
                for t in U:
                    if len(set(coef[(t, f)] for f in range(4))) != 1:
                        uniform_ok = False
    tree = None
    for a in itertools.product(range(3), repeat=V):
        par = list(range(F))

        def fd(x):
            while par[x] != x:
                x = par[x]
            return x
        ok = True
        for t in range(V):
            x, y = fd(kedge[t][a[t]][0]), fd(kedge[t][a[t]][1])
            if x == y:
                ok = False
                break
            par[x] = y
        if ok and F == V + 1:
            tree = a
            break
    system_ok = False
    if tree is not None:
        chosen = {}
        for i, (m, _) in enumerate(cls):  # a pi-corner per cell: any of its corners in the chosen pairing
            cand = [(t, e) for (t, e) in m if e in PAIRS[tree[t]]]
            if cand:
                chosen[i] = cand[0]
        system_ok = len(chosen) == F
        for t in range(V):
            at = [e for (u, e) in chosen.values() if u == t]
            for e1, e2 in itertools.combinations(at, 2):
                if set(e1) & set(e2):
                    system_ok = False  # two chosen corners at one vertex must be opposite
    return rado_ok, uniform_ok, tree, system_ok


def f2_rank_boundary(V, gt, gp, cls):
    """rank over F_2 of the cell boundaries in C_1 (one coordinate per face pairing = edge of the 1-skeleton)"""
    pairs = sorted({min((t, f), (gt[t][f], gp[t][f][f])) for t in range(V) for f in range(4)})
    pid = {}
    for k, (t, f) in enumerate(pairs):
        pid[(t, f)] = k
        pid[(gt[t][f], gp[t][f][f])] = k
    rows = []
    for members, _ in cls:
        start = members[0]
        t, e = start
        exitf = [f for f in range(4) if f not in e][0]
        cur, row = (t, e), 0
        while True:
            t, e = cur
            row ^= 1 << pid[(t, exitf)]
            w, ph = gt[t][exitf], gp[t][exitf]
            ne = tuple(sorted((ph[e[0]], ph[e[1]])))
            jf = ph[exitf]
            nf = [f for f in range(4) if f not in ne and f != jf][0]
            cur, exitf = (w, ne), nf
            if cur == start:
                break
        rows.append(row)
    piv = {}
    r = 0
    for v in rows:
        x = v
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                r += 1
                break
    return r


def random_pairing(V, rng):
    faces = [(t, f) for t in range(V) for f in range(4)]
    rng.shuffle(faces)
    gt = [[None] * 4 for _ in range(V)]
    gp = [[None] * 4 for _ in range(V)]
    for i in range(0, 4 * V, 2):
        (t, f), (w, g) = faces[i], faces[i + 1]
        others = [x for x in range(4) if x != f]
        images = [x for x in range(4) if x != g]
        rng.shuffle(images)
        ph = [None] * 4
        ph[f] = g
        for x, y in zip(others, images):
            ph[x] = y
        ph = tuple(ph)
        gt[t][f], gp[t][f] = w, ph
        gt[w][g], gp[w][g] = t, inv(ph)
    seen, st = {0}, [0]
    while st:
        x = st.pop()
        for f in range(4):
            if gt[x][f] not in seen:
                seen.add(gt[x][f])
                st.append(gt[x][f])
    return (gt, gp) if len(seen) == V else (None, None)


def main():
    mode = sys.argv[1]
    if mode == 'member':
        lt, acyc = sys.argv[2], sys.argv[3]
        have = set(l.split()[4] for l in open(acyc) if l.strip())
        n = found = 0
        for l in open(lt):
            f = l.split()
            if not f or f[0].startswith('#') or not f[0].isdigit():
                continue
            code = ' '.join(f[3:] if not f[2].lstrip('-').isdigit() else f[2:])
            V, gt, gp = from_programme(code)
            sig = '.'.join(map(str, signature(V, gt, gp))) + '.'
            n += 1
            found += sig in have
            if sig not in have:
                print('MISSING', l.strip()[:80])
        print('# %d classes, %d found in the census, %d missing' % (n, found, n - found))
    elif mode == 'adj':
        # adj LT: for every programme code, the adjacency rows of the singular graph (loops count 2 on the diagonal)
        # and our signature; the rows go to `census canon V` to locate the skeleton in census/skelV.txt
        for l in open(sys.argv[2]):
            f = l.split()
            if not f or f[0].startswith('#') or not f[0].isdigit():
                continue
            code = ' '.join(f[3:] if not f[2].lstrip('-').isdigit() else f[2:])
            V, gt, gp = from_programme(code)
            A = [[0] * V for _ in range(V)]
            for t in range(V):
                for fc in range(4):
                    A[t][gt[t][fc]] += 1  # every face once: an edge t-w counts once at each end, a loop twice
            print(' '.join(''.join(str(x) for x in row) for row in A),
                  '.'.join(map(str, signature(V, gt, gp))) + '.')
    elif mode == 'recheck':
        acyc, V = sys.argv[2], int(sys.argv[3])
        N = int(sys.argv[sys.argv.index('--sample') + 1]) if '--sample' in sys.argv else None
        seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 46
        lines = [l for l in open(acyc) if l.strip()]
        if N is not None and N < len(lines):
            random.seed(seed)
            lines = random.sample(lines, N)
        bad = 0
        for l in lines:
            f = l.split()
            gt, gp = from_signature(V, f[4])
            cls = cells_of(V, gt, gp)
            ok = len(cls) == V + 1 and all(r for _, r in cls)
            ok = ok and h1_trivial(V, gt, gp, cls)
            mono = sum(1 for m, _ in cls if len(m) == 1)
            bi = sum(1 for m, _ in cls if len(m) == 2)
            ok = ok and (mono, bi) == (int(f[1]), int(f[2]))
            ok = ok and ','.join(map(str, sorted(len(m) for m, _ in cls))) == f[3]
            ok = ok and pc_bruteforce(V, cls) is not None
            # the signature is canonical: recomputing it from the decoded pairing gives the same string
            ok = ok and '.'.join(map(str, signature(V, gt, gp))) + '.' == f[4]
            if not ok:
                bad += 1
                print('FAIL', l.strip())
        print('# rechecked %d acyclic classes (V = %d): %d failures' % (len(lines), V, bad))
    elif mode == 'random':
        V, N = int(sys.argv[2]), int(sys.argv[3])
        seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 46
        rng = random.Random(seed)
        stats = {'disconnected': 0, 'F!=V+1': 0, 'not F2-acyclic': 0, 'tested': 0, 'with untwisted cells': 0}
        bad = 0
        for _ in range(N):
            gt, gp = random_pairing(V, rng)
            if gt is None:
                stats['disconnected'] += 1
                continue
            cls = cells_of(V, gt, gp)
            if len(cls) != V + 1:
                stats['F!=V+1'] += 1
                continue
            if f2_rank_boundary(V, gt, gp, cls) != len(cls):
                stats['not F2-acyclic'] += 1
                continue
            stats['tested'] += 1
            stats['with untwisted cells'] += any(not r for _, r in cls)
            rado_ok, uniform_ok, tree, _ = tree_check(V, gt, gp, cls)
            if not (rado_ok and uniform_ok and tree is not None):
                bad += 1
                print('FAIL', rado_ok, uniform_ok, tree, '.'.join(map(str, signature(V, gt, gp))) + '.')
        print('# random face pairings, V = %d, N = %d, seed %d: %s; Theorem B failures (Rado, Lemma 1.3, rainbow tree): %d'
              % (V, N, seed, ', '.join('%s %d' % kv for kv in stats.items()), bad))
    elif mode == 'tree':
        acyc, V = sys.argv[2], int(sys.argv[3])
        N = int(sys.argv[sys.argv.index('--sample') + 1]) if '--sample' in sys.argv else None
        seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 46
        lines = [l for l in open(acyc) if l.strip()]
        if N is not None and N < len(lines):
            random.seed(seed)
            lines = random.sample(lines, N)
        bad = 0
        for l in lines:
            gt, gp = from_signature(V, l.split()[4])
            cls = cells_of(V, gt, gp)
            rado_ok, uniform_ok, tree, system_ok = tree_check(V, gt, gp, cls)
            if not (rado_ok and uniform_ok and tree is not None and system_ok):
                bad += 1
                print('FAIL', rado_ok, uniform_ok, tree, system_ok, l.strip())
        print('# Theorem B checks on %d classes of %s (V = %d): Rado condition, uniform boundaries, rainbow '
              'spanning tree, pi-corner system from it: %d failures' % (len(lines), acyc, V, bad))


if __name__ == '__main__':
    main()
