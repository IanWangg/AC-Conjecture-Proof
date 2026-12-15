#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 2.2): 0/1 ("taut-like") pi-angle structures.

For an all-twisted P a pi-angle structure with every angle 0 or pi is the same as a choice of one corner per cell
(its "pi-corner") such that at every vertex the chosen corners are pairwise opposite ({a,b} and {c,d}); then every
cell sum is pi and every truncation-triangle sum is <= pi.  The program decides by exhaustive depth-first search
whether such a choice exists, for FQW's all-twisted contractible rows of a given complexity (cells as corner lists of
FQW's disks, rebuilt by round45_stable_fqwangles.build_glue), and re-checks every choice found against (E) and (V).

  python3 -I -B round45_stable_taut01.py REPO COMPLEXITY OUT
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round45_stable_fqwangles as fa  # noqa: E402

PAIRS = fa.PAIRS
OPP = {i: PAIRS.index(tuple(sorted(set(range(4)) - set(p)))) for i, p in enumerate(PAIRS)}


def search(n, cells):
    order = sorted(range(len(cells)), key=lambda j: len(set(cells[j])))
    chosen = [[] for _ in range(n)]
    pick = [None] * len(cells)

    def ok(v, p):
        cs = chosen[v]
        return not cs or (len(cs) == 1 and OPP[cs[0]] == p)

    def dfs(i):
        if i == len(order):
            return True
        j = order[i]
        for (v, p) in sorted(set(cells[j])):
            if ok(v, p):
                chosen[v].append(p)
                pick[j] = (v, p)
                if dfs(i + 1):
                    return True
                chosen[v].pop()
        return False

    return pick if dfs(0) else None


def check(n, cells, pick):
    x = [0] * (6 * n)
    for (v, p) in pick:
        x[6 * v + p] = 1
    for cs in cells:
        if sum(x[6 * v + p] for (v, p) in cs) != 1:
            return False
    return all(sum(x[6 * v + k] for k, q in enumerate(PAIRS) if t not in q) <= 1 for v in range(n) for t in range(4))


def main():
    repo, comp, outfn = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    skel = {}
    with open(f'{repo}/data/one_skeleta.csv') as f:
        for row in csv.DictReader(f):
            skel[(int(row['complexity']), int(row['skeleton']))] = row['adjacency_matrix'].split()
    nrow = nyes = 0
    with open(outfn, 'w') as out:
        for row in fa.rows_of(repo, comp):
            if row['contractible'] != 'Y' or int(row['nontrivial_bundles']) != comp + 1:
                continue
            name = row['surface']
            n, k, _ = map(int, name.split('.'))
            disks = []
            j = 1
            while row.get(f'disk_{j}'):
                disks.append([int(x) for x in row[f'disk_{j}'].split()])
                j += 1
            _, _, cells = fa.build_glue(n, fa.skeleton_edges(n, skel[(n, k)]), disks)
            pick = search(n, cells)
            nrow += 1
            if pick is not None:
                assert check(n, cells, pick), name
                nyes += 1
                out.write('%s TAUT01 pi-corners=%s\n' % (name, ';'.join('%d:%s%s' % (v, *PAIRS[p]) for v, p in pick)))
            else:
                out.write('%s NO01\n' % name)
    print('complexity %d: %d all-twisted contractible rows, %d with a 0/1 structure, %d without'
          % (comp, nrow, nyes, nrow - nyes))


if __name__ == '__main__':
    main()
