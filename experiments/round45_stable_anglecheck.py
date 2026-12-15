#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 2.2): independent re-check of the pi-angle structures
printed by round45_stable_fqwangles.py --points, from FQW's disk words alone.

Shares no code with round45_stable_fqwangles.py, round44_stable_angles.py (cell tracer, LP) or band44: the constraint
system is rebuilt here directly from FQW's CSV rows.
  * Skeleton edges: the upper triangle of FQW's adjacency matrix, row by row, a_ii / 2 loops at i.
  * Ends ("slots") at a vertex are numbered in edge order, the tail of an edge before its head.
  * A disk is a cyclic word of signed edges; the junction of consecutive letters s, s' is the corner {end where s
    arrives, end where s' departs} at their common vertex.  Every one of the 6 corners of every vertex must occur in
    exactly one disk, once.
  * pi-angle structure, units of pi (x = theta / pi): x >= 0; at every vertex v and end t, the three corners of v not
    containing t sum to <= 1 (the truncation triangle at the tetrahedron vertex t); every disk's corners sum to 1 if
    FQW marks it twisted (trivial_j = N) and to 2 otherwise.
  * Variable order (the convention of --points): corner (v, {a, b}) at 6 v + index of (a, b) in
    (0,1), (0,2), (0,3), (1,2), (1,3), (2,3).
It also counts FQW's all-twisted contractible rows of the complexity, so that "every row has a structure" is checked
against FQW's own list.

  python3 -I -B round45_stable_anglecheck.py REPO COMPLEXITY RESULTS[.gz]
"""
import csv
import glob
import gzip
import sys
from fractions import Fraction

ORDER = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def fqw_rows(repo, comp):
    if comp <= 4:
        files = ['%s/data/complexity_%d.csv' % (repo, comp)]
    elif comp == 5:
        files = ['%s/data/complexity_5.csv.gz' % repo]
    else:
        files = sorted(glob.glob('%s/data/complexity_%d/skeleton_*.csv.gz' % (repo, comp)))
    for fn in files:
        with (gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)) as fh:
            yield from csv.DictReader(fh)


def check_row(n, adj, row, x):
    # skeleton edges and end slots
    ends = {}                     # (edge, +1 head / -1 tail) -> (vertex, slot)
    deg = [0] * n
    e = 0
    for i in range(n):
        for j in range(i, n):
            m = int(adj[i][j]) // 2 if i == j else int(adj[i][j])
            for _ in range(m):
                e += 1
                ends[(e, -1)] = (i, deg[i]); deg[i] += 1
                ends[(e, +1)] = (j, deg[j]); deg[j] += 1
    if e != 2 * n or deg != [4] * n:
        return 'bad skeleton'
    seen = {}
    sums = []
    j = 1
    while row.get('disk_%d' % j):
        w = [int(s) for s in row['disk_%d' % j].split()]
        tot = Fraction(0)
        for i in range(len(w)):
            s, t = w[i], w[(i + 1) % len(w)]
            v1, a = ends[(abs(s), +1 if s > 0 else -1)]          # where s arrives
            v2, b = ends[(abs(t), -1 if t > 0 else +1)]          # where t departs
            if v1 != v2 or a == b:
                return 'bad junction'
            c = (v1, ORDER.index(tuple(sorted((a, b)))))
            seen[c] = seen.get(c, 0) + 1
            tot += x[6 * c[0] + c[1]]
        sums.append((tot, 1 if row['trivial_%d' % j] == 'N' else 2))
        j += 1
    if j - 1 != n + 1:
        return 'cells != V + 1'
    if len(seen) != 6 * n or any(k != 1 for k in seen.values()):
        return 'corners not partitioned by the disks'
    if len(x) != 6 * n or any(xi < 0 for xi in x):
        return 'x < 0 or wrong length'
    if any(tot != want for tot, want in sums):
        return 'cell sum'
    for v in range(n):
        for t in range(4):
            if sum(x[6 * v + k] for k, p in enumerate(ORDER) if t not in p) > 1:
                return 'triangle sum > 1'
    return 'OK'


def main():
    repo, comp, resfn = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    pts = {}
    with (gzip.open(resfn, 'rt') if resfn.endswith('.gz') else open(resfn)) as fh:
        for l in fh:
            f = l.split()
            if not f or f[0].startswith('#'):
                continue
            xs = [w[2:] for w in f if w.startswith('x=')]
            if not xs:
                continue
            if not f[0].startswith('%d.' % comp):
                continue
            pts[f[0]] = [Fraction(q) for q in xs[0].split(',')]
    skel = {}
    with open('%s/data/one_skeleta.csv' % repo) as fh:
        for r in csv.DictReader(fh):
            skel[(int(r['complexity']), int(r['skeleton']))] = r['adjacency_matrix'].split()
    nall = nok = 0
    bad = []
    for row in fqw_rows(repo, comp):
        name = row['surface']
        if row['contractible'] != 'Y' or int(row['nontrivial_bundles']) != comp + 1:
            continue
        nall += 1
        if name not in pts:
            bad.append((name, 'no structure listed'))
            continue
        n, k, _ = map(int, name.split('.'))
        verdict = check_row(n, skel[(n, k)], row, pts.pop(name))
        if verdict == 'OK':
            nok += 1
        else:
            bad.append((name, verdict))
    print('complexity %d: FQW all-twisted contractible rows %d; structures verified %d; failures %d; '
          'listed rows not all-twisted contractible in FQW %d' % (comp, nall, nok, len(bad), len(pts)))
    for b in bad[:20]:
        print('  FAIL', *b)
    if bad or pts:
        sys.exit(1)


if __name__ == '__main__':
    main()
