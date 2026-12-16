#!/usr/bin/env python3
"""Round 47 `stable` (research/round-47-stable.md, section 3): the tw = V layer (exactly one untwisted cell) on
Fagan-Qiu-Wang's complete tables of contractible special polyhedra (V <= 6).  Only FQW's public CSV tables are read
(run with python3 -I -B; no downloaded code is executed).

Per contractible row with exactly one untwisted cell u (nontrivial_bundles = V):
  * gluing data and cells are rebuilt and checked exactly as in round45_stable_fqwangles.py (twisting must agree with
    FQW's trivial_j columns);
  * COV2  : a 0/1 pi-angle structure exists, i.e. a choice of one pairing p_v per vertex such that every twisted cell
            has >= 1 paired corner and u has >= 2 paired corners (exhaustive DFS over the 3^V choices);
  * TREE  : the cell graph K(P) has a rainbow spanning tree (one edge e(v, p_v) per colour v, no cycle);
  * TREE2 : it has a rainbow spanning tree in which u has degree >= 2 (sufficient for COV2);
  * LP    : if COV2 fails, the exact feasibility LP of round45_stable_fqwangles.solve_feas decides FEAS / NONE (NONE
            with an exactly re-checked Farkas certificate);
  * the programme's canonical code (round32_stable_moves.canon, as round45_stable_fqwcontrol.py) is written to an LT
    file in the same order, for Round 39's freeness prover (resid39) and Round 40's A5 counter (a5_40).

  python3 -I -B round47_stable_twv.py REPO V OUTPREFIX [--limit N]
Writes OUTPREFIX.tab (one line per row) and OUTPREFIX.lt, and prints tallies.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round44_stable_angles as ang  # noqa: E402
import round45_stable_fqwangles as fa  # noqa: E402
from round32_stable_moves import canon, unpack  # noqa: E402

# pairing k in {0,1,2} = the opposite corners PAIRS[k], PAIRS[5-k]: {01|23}, {02|13}, {03|12}
assert ang.PAIRS == [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def cov2(V, cellof, need):
    """exists p in {0,1,2}^V with #paired corners of f >= need[f] for all f (paired corners counted with
    multiplicity).  Returns the choice or None."""
    F = len(need)
    cnt = [0] * F
    # vertices that can still contribute to each cell, for pruning
    rem = [[0] * F for _ in range(V + 1)]
    for v in range(V - 1, -1, -1):
        rem[v] = rem[v + 1][:]
        for p in range(6):
            rem[v][cellof[v][p]] += 1
    choice = [0] * V

    def ok_rest(v):
        deficit = 0
        for f in range(F):
            d = need[f] - cnt[f]
            if d > 0:
                if rem[v][f] < d:
                    return False
                deficit += d
        return deficit <= 2 * (V - v)

    def dfs(v):
        if not ok_rest(v):
            return False
        if v == V:
            return True
        for k in range(3):
            a, b = cellof[v][k], cellof[v][5 - k]
            cnt[a] += 1
            cnt[b] += 1
            choice[v] = k
            if dfs(v + 1):
                return True
            cnt[a] -= 1
            cnt[b] -= 1
        return False
    return choice[:] if dfs(0) else None


def rainbow_trees(V, cellof, u):
    """(exists rainbow spanning tree, exists one with deg(u) >= 2, max deg(u) over rainbow trees)"""
    F = V + 1
    par = list(range(F))
    deg = [0] * F
    best = [-1]

    def find(x):
        while par[x] != x:
            x = par[x]
        return x

    def dfs(v):
        if v == V:
            best[0] = max(best[0], deg[u])
            return best[0] >= 2 + V    # never: explore all (V <= 6 is tiny)
        for k in range(3):
            a, b = cellof[v][k], cellof[v][5 - k]
            ra, rb = find(a), find(b)
            if ra == rb:
                continue
            par[ra] = rb
            deg[a] += 1
            deg[b] += 1
            dfs(v + 1)
            deg[a] -= 1
            deg[b] -= 1
            par[ra] = ra
        return False
    dfs(0)
    return best[0] >= 0, best[0] >= 2, best[0]


def subset_obstruction(V, cellof, need):
    """a set S of cells with sum_v mu_v(1_S) < sum_{f in S} need[f]: a dual certificate (round-45-stable Lemma 2.2(3)
    with targets need[f] = 1 or 2) that T(P) has no pi-angle structure.  mu_v(1_S) = max(max over pairings of the
    number of its two corners in S, max over ends t of half the number of corners containing t in S).  Returns the
    0/1 vector of S, or None."""
    F = len(need)
    ends = [[p for p in range(6) if t in ang.PAIRS[p]] for t in range(4)]
    for m in range(1, 1 << F):
        tot2 = 0          # 2 * sum_v mu_v
        for v in range(V):
            ins = [(m >> cellof[v][p]) & 1 for p in range(6)]
            best = max(2 * (ins[k] + ins[5 - k]) for k in range(3))
            best = max(best, max(sum(ins[p] for p in ends[t]) for t in range(4)))
            tot2 += best
        if tot2 < 2 * sum(need[f] for f in range(F) if (m >> f) & 1):
            return [(m >> f) & 1 for f in range(F)]
    return None


def main():
    repo, V, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    skel = {}
    with open(f'{repo}/data/one_skeleta.csv') as f:
        for row in csv.DictReader(f):
            skel[(int(row['complexity']), int(row['skeleton']))] = row['adjacency_matrix'].split()
    tab = open(outp + '.tab', 'w')
    ltf = open(outp + '.lt', 'w')
    tally = {}
    nrow = 0
    for row in fa.rows_of(repo, V):
        if row['contractible'] != 'Y' or int(row['nontrivial_bundles']) != V:
            continue
        if limit is not None and nrow >= limit:
            break
        nrow += 1
        name = row['surface']
        n, k, _ = map(int, name.split('.'))
        assert n == V
        edges = fa.skeleton_edges(n, skel[(n, k)])
        disks = []
        j = 1
        while f'disk_{j}' in row and row[f'disk_{j}']:
            disks.append([int(x) for x in row[f'disk_{j}'].split()])
            j += 1
        assert len(disks) == n + 1
        partner, perm, corners_of = fa.build_glue(n, edges, disks)
        cl = ang.cells(n, partner, perm)
        key = lambda cs: tuple(sorted(cs))
        dk = {}
        for jj, cs in enumerate(corners_of):
            dk.setdefault(key(cs), []).append(jj)
        assert len(cl) == n + 1
        for corners, twd in cl:
            jj = dk[key(corners)].pop()
            assert (row[f'trivial_{jj + 1}'] == 'N') == twd, (name, 'twisting')
        tw = sum(1 for _, t in cl if t)
        assert tw == V
        u = [i for i, (_, t) in enumerate(cl) if not t]
        assert len(u) == 1
        u = u[0]
        cellof = [[None] * 6 for _ in range(n)]
        for i, (corners, _) in enumerate(cl):
            for (v, p) in corners:
                assert cellof[v][p] is None
                cellof[v][p] = i
        need = [1 if t else 2 for _, t in cl]
        ch = cov2(n, cellof, need)
        has_tree, has_tree2, maxdeg = rainbow_trees(n, cellof, u)
        assert not (has_tree2 and ch is None), (name, 'TREE2 without COV2')
        cert = ''
        if ch is None:
            S = subset_obstruction(n, cellof, need)
            if S is not None and '--nosubset' not in sys.argv:
                lp, cert = 'NONE', ' obst=' + ''.join(map(str, S))
            else:
                lp, _ = fa.solve_feas(n, cl)
                cert = ' obst=lp'
        else:
            lp = 'FEAS'
        # programme code for resid39 / a5_40
        perms = [tuple(-1 if s == (h & 3) else perm[h][s] for s in range(4)) for h in range(4 * n)]
        P = unpack((n, tuple(partner), tuple(perms)))
        P.validate()
        assert sum(P.twisted()) == tw, (name, 'Poly twisting')
        flat = []
        for x in canon(P):
            flat.extend(x if isinstance(x, tuple) else (x,))
        assert len(flat) == 13 + 20 * n
        ulen = len(cl[u][0])
        uvert = len(set(v for v, _ in cl[u][0]))
        lens = sorted(len(c) for c, _ in cl)
        mono = sum(1 for c, t in cl if len(c) == 1)
        bi = sum(1 for c, t in cl if len(c) == 2)
        cv = 'Y' if ch is not None else 'N'
        tab.write(f"{name} V={n} cov2={cv} tree={'Y' if has_tree else 'N'} tree2={'Y' if has_tree2 else 'N'} "
                  f"maxdegu={maxdeg} lp={lp} ulen={ulen} uvert={uvert} short={mono}/{bi} "
                  f"lens={','.join(map(str, lens))}{cert}\n")
        ltf.write(f"{tw} {n} {' '.join(map(str, flat))}\n")
        kk = (cv, 'Y' if has_tree2 else 'N', lp)
        tally[kk] = tally.get(kk, 0) + 1
    tab.close()
    ltf.close()
    print(f"# V={V}: {nrow} contractible rows with tw = V")
    for kk in sorted(tally):
        print(f"# cov2={kk[0]} tree2={kk[1]} lp={kk[2]}: {tally[kk]}")


if __name__ == '__main__':
    main()
