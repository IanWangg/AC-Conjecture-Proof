#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 2): pi-angle structures on T(P) for the rows of
Fagan-Qiu-Wang's complete tables of acyclic special polyhedra (github.com/lucasfagan/Fake-Surfaces, the copy read by
round44_public_fqw.py).  Only the public CSV tables are read (run with python3 -I -B; no downloaded code is executed).

Per row:
  1. the 1-skeleton is rebuilt exactly as in round44_public_fqw.py (edges along the upper triangle of the adjacency
     matrix, non-loop edges oriented from the earlier to the later vertex, a_ii = 2 * #loops); every vertex gets its
     4 half-edges (tail/head of each edge) numbered 0..3 in edge order;
  2. the disk words give the corners {arr(e_i), dep(e_{i+1})} and the label maps of the edges, i.e. the gluing data
     (partner, perm) of round44_stable_band.cpp's `glue` output (half-edge h = 4v + s; perm[h][x] = the end at the
     other vertex of the sheet that occupies corner {x, s} at v); every perm[h] is checked to be a permutation and the
     link of every vertex to be K_4 (each of the 6 corners exactly once);
  3. the cells and their twisting are recomputed by Round 44's code (round44_stable_angles.cells, label tracking) and
     compared with the disks (corner multisets) and with FQW's `trivial_j` columns (external) -- any mismatch aborts;
  4. the uniform assignment theta(c) = target(f(c)) / |f(c)| (target 1 for twisted, 2 for untwisted cells, in units of
     pi; |f| = number of corners of the cell, with multiplicity) is tested exactly (Fractions): if every truncation
     triangle sum is <= 1 it IS a pi-angle structure (round-45-stable Lemma 2.1) and the row is UNIFORM
     (UNIFORM_STRICT if all sums < 1 and all angles in (0, 1));
  4'. otherwise the monogon-forced uniform assignment (function forced) is tested exactly (FORCED if it works);
  5. otherwise the exact LP of round44_stable_angles.solve decides STRICT / NONSTRICT / NONE (NONE with an exactly
     re-checked Farkas certificate), or, with --feas, the feasibility-only LP (solve_feas, same simplex code, no
     slack variable) decides FEAS / NONE (Farkas certificate re-checked exactly; printed with --farkas).

Usage:
  python3 -I -B round45_stable_fqwangles.py REPO COMPLEXITY OUT [--select alltw|tw:K|all] [--sample N --seed S]
        [--lp-all] [--farkas] [--limit N] [--resume] [--feas] [--points]
Writes OUT (one line per row: name V tw verdict short=<#monogons>/<#bigons> lens=<cell lengths>) and prints tallies.
With --points every structure is printed as x=<6V rationals>, in units of pi, corner (v, {a, b}) at index
6 v + (position of {a, b} in PAIRS); round45_stable_anglecheck.py re-checks these points from FQW's disks alone.
"""
import csv
import glob
import gzip
import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round44_stable_angles as ang  # noqa: E402  (Round 44's exact LP and cell tracer, programme code)

PAIRS = ang.PAIRS
PIDX = ang.PIDX
LAST = [None]          # the last assignment built by uniform() / forced() (printed with --points)


def skeleton_edges(n, rows):
    A = [[int(c) for c in r] for r in rows]
    assert len(A) == n and all(len(r) == n for r in A)
    edges = []
    for i in range(n):
        for j in range(i, n):
            cnt = A[i][j] // 2 if i == j else A[i][j]
            for _ in range(cnt):
                edges.append((i, j))
    assert len(edges) == 2 * n
    return edges


def build_glue(n, edges, disks):
    """FQW row -> (partner, perm) in band44's glue format; returns also the corner list of every disk."""
    he = {}                       # (edge, 0=tail/1=head) -> (vertex, local end)
    cnt = [0] * n
    for e, (a, b) in enumerate(edges, 1):
        he[(e, 0)] = (a, cnt[a]); cnt[a] += 1
        he[(e, 1)] = (b, cnt[b]); cnt[b] += 1
    assert all(c == 4 for c in cnt), cnt

    def dep(se):
        return he[(abs(se), 0 if se > 0 else 1)]

    def arr(se):
        return he[(abs(se), 1 if se > 0 else 0)]
    partner = [None] * (4 * n)
    perm = [[None] * 4 for _ in range(4 * n)]
    for e in range(1, 2 * n + 1):
        (v, s), (w, t) = he[(e, 0)], he[(e, 1)]
        partner[4 * v + s] = 4 * w + t
        partner[4 * w + t] = 4 * v + s
        perm[4 * v + s][s] = t
        perm[4 * w + t][t] = s
    corners_of = []
    link = {}
    for d in disks:
        k = len(d)
        cs = []
        for i in range(k):
            se, sn = d[i], d[(i + 1) % k]
            (v1, a1), (v2, a2) = arr(se), dep(sn)
            assert v1 == v2 and a1 != a2, (d, i)
            cs.append((v1, PIDX[tuple(sorted((a1, a2)))]))
            link[(v1, tuple(sorted((a1, a2))))] = link.get((v1, tuple(sorted((a1, a2)))), 0) + 1
        corners_of.append(cs)
        for i in range(k):
            se, sp, sn = d[i], d[(i - 1) % k], d[(i + 1) % k]
            e = abs(se)
            (v, s), (w, t) = he[(e, 0)], he[(e, 1)]
            if se > 0:
                x = arr(sp)[1]            # other end of the corner at the tail
                y = dep(sn)[1]            # other end of the corner at the head
            else:
                y = arr(sp)[1]
                x = dep(sn)[1]
            for h, src, dst in ((4 * v + s, x, y), (4 * w + t, y, x)):
                assert perm[h][src] in (None, dst), "label map clash"
                perm[h][src] = dst
    for v in range(n):
        for p in PAIRS:
            assert link.get((v, p), 0) == 1, ("link not K4", v, p)
    for h in range(4 * n):
        assert sorted(perm[h]) == [0, 1, 2, 3], ("perm", h, perm[h])
    return partner, perm, corners_of


def uniform(V, cl):
    """the uniform assignment theta = target/|f|; returns (ok, strict, min slack)"""
    th = [Fraction(0)] * (6 * V)
    for corners, tw in cl:
        tgt = Fraction(1 if tw else 2, len(corners))
        for (v, p) in corners:
            th[6 * v + p] += tgt
    if any(x > 1 for x in th):
        return False, False, None
    sl = min(1 - sum(th[6 * v + PIDX[p]] for p in PAIRS if t not in p) for v in range(V) for t in range(4))
    if sl < 0:
        return False, False, sl
    strict = sl > 0 and all(0 < x < 1 for x in th)
    LAST[0] = th
    return True, strict, sl


def uniform_th(V, cl):
    th = [Fraction(0)] * (6 * V)
    for corners, tw in cl:
        for (v, p) in corners:
            th[6 * v + p] += Fraction(1 if tw else 2, len(corners))
    return th


def forced(V, cl):
    """monogon-forced uniform assignment: a monogon corner gets its whole target; every corner sharing a truncation
    vertex with it is set to 0; every other cell spreads its target uniformly over its remaining corners.
    Returns True iff the result is a pi-angle structure (exact check)."""
    th = [None] * (6 * V)
    for corners, tw in cl:
        if len(corners) == 1:
            v, p = corners[0]
            if th[6 * v + p] is not None and th[6 * v + p] != (1 if tw else 2):
                return False
            th[6 * v + p] = Fraction(1 if tw else 2)
    for v in range(V):
        for p in PAIRS:
            if th[6 * v + PIDX[p]] is not None and th[6 * v + PIDX[p]] > 0:
                for q in PAIRS:
                    if q != p and len(set(p) | set(q)) == 3 and th[6 * v + PIDX[q]] is None:
                        th[6 * v + PIDX[q]] = Fraction(0)
    for corners, tw in cl:
        if len(corners) == 1:
            continue
        free = [(v, p) for (v, p) in corners if th[6 * v + p] is None]
        fixed = sum(th[6 * v + p] for (v, p) in corners if th[6 * v + p] is not None)
        rest = Fraction(1 if tw else 2) - fixed
        if rest < 0 or (rest > 0 and not free):
            return False
        for (v, p) in free:
            th[6 * v + p] = (th[6 * v + p] or 0) + rest / len(free)
    th = [x if x is not None else Fraction(0) for x in th]
    if any(x < 0 or x > 1 for x in th):
        return False
    for corners, tw in cl:
        if sum(th[6 * v + p] for (v, p) in corners) != (1 if tw else 2):
            return False
    LAST[0] = th
    return all(sum(th[6 * v + PIDX[p]] for p in PAIRS if t not in p) <= 1 for v in range(V) for t in range(4))


def solve_feas(V, cl):
    """feasibility-only version of round44_stable_angles.solve: x >= 0, truncation-triangle sums <= 1, cell sums =
    target (no slack variable, no x <= 1 rows: they follow from the triangle rows).  Returns ('FEAS', x) with x
    re-checked exactly, or ('NONE', 'farkas') with the Farkas certificate re-checked exactly."""
    n = 6 * V
    A, b = [], []
    for v in range(V):
        for t in range(4):
            r = [0] * n
            for p in PAIRS:
                if t not in p:
                    r[6 * v + PIDX[p]] = 1
            A.append(r)
            b.append(1)
    Aeq, beq = [], []
    for corners, tw in cl:
        r = [0] * n
        for (v, p) in corners:
            r[6 * v + p] += 1
        Aeq.append(r)
        beq.append(1 if tw else 2)
    st, val, x = ang.lp_min([0] * n, A, b, Aeq, beq)
    if st == "INFEASIBLE":
        y, z = x[:len(A)], x[len(A):]
        assert len(z) == len(Aeq) and all(v >= 0 for v in y)
        for j in range(n):
            assert (sum(y[i] * A[i][j] for i in range(len(A)) if A[i][j])
                    + sum(z[i] * Aeq[i][j] for i in range(len(Aeq)) if Aeq[i][j])) >= 0
        assert sum(yi * bi for yi, bi in zip(y, b)) + sum(zi * bi for zi, bi in zip(z, beq)) < 0
        return "NONE", ("farkas", y, z)
    assert st == "OPT"
    for r, rhs in zip(A, b):
        assert sum(a * xi for a, xi in zip(r, x) if a) <= rhs
    for r, rhs in zip(Aeq, beq):
        assert sum(a * xi for a, xi in zip(r, x) if a) == rhs
    assert all(xi >= 0 for xi in x)
    return "FEAS", x


def rows_of(repo, comp):
    if comp <= 4:
        files = [f'{repo}/data/complexity_{comp}.csv']
    elif comp == 5:
        files = [f'{repo}/data/complexity_5.csv.gz']
    else:
        files = sorted(glob.glob(f'{repo}/data/complexity_6/skeleton_*.csv.gz'))
    for fn in files:
        op = gzip.open if fn.endswith('.gz') else open
        with op(fn, 'rt') as fh:
            for row in csv.DictReader(fh):
                yield row


def main():
    repo, comp, outfn = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    sel = sys.argv[sys.argv.index('--select') + 1] if '--select' in sys.argv else 'alltw'
    sample = int(sys.argv[sys.argv.index('--sample') + 1]) if '--sample' in sys.argv else None
    seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 45
    limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    lp_all = '--lp-all' in sys.argv
    feas_only = '--feas' in sys.argv
    farkas = '--farkas' in sys.argv
    contractible_only = '--noncontractible' not in sys.argv
    rng = random.Random(seed)
    skel = {}
    with open(f'{repo}/data/one_skeleta.csv') as f:
        for row in csv.DictReader(f):
            skel[(int(row['complexity']), int(row['skeleton']))] = row['adjacency_matrix'].split()
    # selection
    picked = []
    for row in rows_of(repo, comp):
        n = comp
        tw = int(row['nontrivial_bundles'])
        if contractible_only and row['contractible'] != 'Y':
            continue
        if sel == 'alltw' and tw != n + 1:
            continue
        if sel.startswith('tw:') and tw != int(sel[3:]):
            continue
        picked.append(row)
    if sample is not None and sample < len(picked):
        picked = rng.sample(picked, sample)
        picked.sort(key=lambda r: [int(x) for x in r['surface'].split('.')])
    if limit is not None:
        picked = picked[:limit]
    tally = {}
    done = set()
    if '--resume' in sys.argv and os.path.exists(outfn):
        done = {l.split()[0] for l in open(outfn) if l.strip()}
    out = open(outfn, 'a' if done else 'w')
    for row in picked:
        name = row['surface']
        n, k, _ = map(int, name.split('.'))
        edges = skeleton_edges(n, skel[(n, k)])
        disks = []
        j = 1
        while f'disk_{j}' in row and row[f'disk_{j}']:
            disks.append([int(x) for x in row[f'disk_{j}'].split()])
            j += 1
        assert len(disks) == n + 1
        partner, perm, corners_of = build_glue(n, edges, disks)
        cl = ang.cells(n, partner, perm)
        # cells <-> disks (corner multisets) and twisting <-> FQW trivial_j (external)
        key = lambda cs: tuple(sorted(cs))
        dk = {}
        for j, cs in enumerate(corners_of):
            dk.setdefault(key(cs), []).append(j)
        assert len(cl) == n + 1
        for corners, twd in cl:
            js = dk.get(key(corners))
            assert js, (name, 'cell not a disk')
            j = js.pop()
            fqw_tw = row[f'trivial_{j + 1}'] == 'N'
            assert fqw_tw == twd, (name, 'twisting mismatch', j)
        tw = sum(1 for _, t in cl if t)
        assert tw == int(row['nontrivial_bundles'])
        lens = sorted(len(c) for c, _ in cl)
        mono = sum(1 for c, t in cl if len(c) == 1)
        bi = sum(1 for c, t in cl if len(c) == 2)
        if name in done:
            continue
        ok, strict, sl = uniform(n, cl)
        fo = (not ok) and forced(n, cl)
        if fo and not lp_all:
            verdict = 'FORCED'
            extra = ' x=%s' % ','.join(map(str, LAST[0])) if '--points' in sys.argv else ''
        elif ok and not lp_all:
            verdict = 'UNIFORM_STRICT' if strict else 'UNIFORM'
            extra = ' slack=%s' % sl
            if '--points' in sys.argv:
                extra += ' x=%s' % ','.join(map(str, uniform_th(n, cl)))
        elif feas_only:
            st, sol = solve_feas(n, cl)
            verdict = st
            extra = ''
            if st == 'NONE':
                extra = ' farkas=ok'
                if farkas:
                    y, z = sol[1], sol[2]
                    extra += ' y=%s z=%s' % (','.join(map(str, y)), ','.join(map(str, z)))
            else:
                extra = ' x=%s' % ','.join(map(str, sol)) if '--points' in sys.argv else ''
        else:
            st, sol = ang.solve(n, cl)
            verdict = st
            extra = ''
            if sol == 'farkas':
                extra = ' farkas=ok'
            elif sol is not None:
                extra = ' slack=%s' % sol[0]
            if ok:
                extra += ' uniform=ok'
        ctr = row['contractible']
        out.write(f"{name} V={n} tw={tw} c={ctr} {verdict}{extra} short={mono}/{bi} lens={','.join(map(str, lens))}"
                  f" tw_cells={''.join('t' if t else 'u' for _, t in sorted(cl, key=lambda x: len(x[0])))}\n")
        out.flush()
        kk = (n, tw, verdict)
        tally[kk] = tally.get(kk, 0) + 1
    out.close()
    for kk in sorted(tally):
        print('# (V, tw) = (%d, %d): %s %d' % (kk[0], kk[1], kk[2], tally[kk]))


if __name__ == '__main__':
    main()
