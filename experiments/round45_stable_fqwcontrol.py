#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 2.2): controls for the pi-angle dichotomy on FQW's
partially twisted contractible rows.

For a random sample of contractible complexity-C rows with a given number tw of twisted disks, the program
  * rebuilds the gluing data and the cells (round45_stable_fqwangles.build_glue / round44_stable_angles.cells; twisting
    must agree with FQW's trivial_j columns),
  * decides the existence of a pi-angle structure (uniform / monogon-forced / feasibility LP with Farkas certificate),
  * rebuilds the polyhedron as a round25_kingtv_core.Poly (validate(), and its own twisting must agree too) and writes
    the programme's canonical code (round32_stable_moves.canon) as an LT line "tw V code", so that Round 39's
    freeness prover (resid39: greedy residual 0 certifies Gamma = (Z/2)^{*tw}) and Round 37's non-freeness prover
    (exact37) can be run on exactly the same classes.

  python3 -I -B round45_stable_fqwcontrol.py REPO C OUTPREFIX --tw K --sample N [--seed S]
Writes OUTPREFIX.ang (name, tw, verdict, line number) and OUTPREFIX.lt (same order).
"""
import csv
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round44_stable_angles as ang  # noqa: E402
import round45_stable_fqwangles as fa  # noqa: E402
from round32_stable_moves import canon, unpack  # noqa: E402


def main():
    repo, comp, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    tw_want = int(sys.argv[sys.argv.index('--tw') + 1])
    sample = int(sys.argv[sys.argv.index('--sample') + 1])
    seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 45
    rng = random.Random(seed * 100 + tw_want)
    skel = {}
    with open(f'{repo}/data/one_skeleta.csv') as f:
        for row in csv.DictReader(f):
            skel[(int(row['complexity']), int(row['skeleton']))] = row['adjacency_matrix'].split()
    picked = [r for r in fa.rows_of(repo, comp) if r['contractible'] == 'Y' and int(r['nontrivial_bundles']) == tw_want]
    total = len(picked)
    if sample < total:
        picked = rng.sample(picked, sample)
    angf = open(outp + '.ang', 'w')
    ltf = open(outp + '.lt', 'w')
    tally = {}
    for row in picked:
        name = row['surface']
        n, k, _ = map(int, name.split('.'))
        edges = fa.skeleton_edges(n, skel[(n, k)])
        disks = []
        j = 1
        while f'disk_{j}' in row and row[f'disk_{j}']:
            disks.append([int(x) for x in row[f'disk_{j}'].split()])
            j += 1
        partner, perm, corners_of = fa.build_glue(n, edges, disks)
        cl = ang.cells(n, partner, perm)
        key = lambda cs: tuple(sorted(cs))
        dk = {}
        for j, cs in enumerate(corners_of):
            dk.setdefault(key(cs), []).append(j)
        for corners, twd in cl:
            j = dk[key(corners)].pop()
            assert (row[f'trivial_{j + 1}'] == 'N') == twd, (name, 'twisting')
        tw = sum(1 for _, t in cl if t)
        assert tw == tw_want
        # programme polyhedron and canonical code
        perms = [tuple(-1 if s == (h & 3) else perm[h][s] for s in range(4)) for h in range(4 * n)]
        P = unpack((n, tuple(partner), tuple(perms)))
        P.validate()
        assert sum(P.twisted()) == tw, (name, 'Poly twisting')
        flat = []
        for x in canon(P):
            flat.extend(x if isinstance(x, tuple) else (x,))
        code = ' '.join(map(str, flat))
        assert len(flat) == 13 + 20 * n
        ok, strict, sl = fa.uniform(n, cl)
        if ok:
            verdict = 'UNIFORM'
        elif fa.forced(n, cl):
            verdict = 'FORCED'
        else:
            verdict, _ = fa.solve_feas(n, cl)
        has = verdict != 'NONE'
        angf.write(f"{name} tw={tw} {verdict} struct={'Y' if has else 'N'}\n")
        ltf.write(f"{tw} {n} {code}\n")
        tally[verdict] = tally.get(verdict, 0) + 1
    angf.close()
    ltf.close()
    print(f"# C={comp} tw={tw_want}: {len(picked)} of {total} contractible rows; verdicts {tally}")


if __name__ == '__main__':
    main()
