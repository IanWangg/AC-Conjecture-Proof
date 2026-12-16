#!/usr/bin/env python3
"""Round 47 `stable` (research/round-47-stable.md, section 4): falsification test of Theorem C (if every untwisted cell
of a contractible special polyhedron P with tw(P) >= 1 has an even number of corners, Gamma(P) is not free) on
Fagan-Qiu-Wang's complete tables (python3 -I -B; only the public CSV tables are read).

For every contractible row of complexity V: rebuild gluing and cells (round45_stable_fqwangles / round44_stable_angles,
twisting checked against FQW's trivial_j), compute tw and E = [every untwisted cell has even length], recompute the
label holonomy of every cell boundary (it must be (in out)^|f| (c d)^tw(f), Lemma 4.1) and write the programme code of
every row with tw >= 1 to OUTPREFIX.E.lt (E true) or OUTPREFIX.O.lt (E false), for Round 39's freeness prover.

  python3 -I -B round47_stable_parity.py REPO V OUTPREFIX
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round44_stable_angles as ang  # noqa: E402
import round45_stable_fqwangles as fa  # noqa: E402
from round32_stable_moves import canon, unpack  # noqa: E402


def holonomy_check(n, partner, perm, cl):
    """Lemma 4.1: transporting the vertex labels around the boundary walk of each cell gives the permutation that
    fixes or swaps the corner pair {in, out} according to the parity of |f| and swaps the side pair iff f is twisted."""
    PAIRS = ang.PAIRS
    for corners, tw in cl:
        # re-trace the walk exactly as ang.cells does, composing the label maps
        v, p = corners[0]
        a, b = PAIRS[p]
        # find the orientation used by cells(): start (cv, ci=a, co=b) or (b, a); try both, one reproduces the corners
        for ci, co in ((a, b), (b, a)):
            cv = v
            H = [0, 1, 2, 3]          # H[x] = current label of the start label x
            seq = []
            ok = True
            for _ in range(len(corners)):
                seq.append((cv, ang.PIDX[tuple(sorted((ci, co)))]))
                h = 4 * cv + co
                pm = perm[h]
                H = [pm[H[x]] for x in range(4)]
                h2 = partner[h]
                nv, ns, no = h2 >> 2, h2 & 3, pm[ci]
                cv, ci, co = nv, ns, no
            if seq == corners or sorted(seq) == sorted(corners):
                break
        assert (cv, ang.PIDX[tuple(sorted((ci, co)))]) == (v, p), 'walk does not close'
        s, t = PAIRS[p]
        c, d = [x for x in range(4) if x not in (s, t)]
        # roles at the start: ci0 = entry, co0 = exit
        ci0, co0 = (a, b) if seq[0] == corners[0] else (a, b)
        swap_corner = H[s] != s
        swap_side = H[c] != c
        assert set((H[s], H[t])) == {s, t} and set((H[c], H[d])) == {c, d}, 'pairs not preserved'
        assert swap_corner == (len(corners) % 2 == 1), ('corner parity', len(corners))
        assert swap_side == tw, 'side swap != twisting'


def main():
    repo, V, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    skel = {}
    with open(f'{repo}/data/one_skeleta.csv') as f:
        for row in csv.DictReader(f):
            skel[(int(row['complexity']), int(row['skeleton']))] = row['adjacency_matrix'].split()
    fe = open(outp + '.E.lt', 'w')
    fo = open(outp + '.O.lt', 'w')
    tally = {}
    for row in fa.rows_of(repo, V):
        if row['contractible'] != 'Y':
            continue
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
        for jj, cs in enumerate(corners_of):
            dk.setdefault(key(cs), []).append(jj)
        for corners, twd in cl:
            jj = dk[key(corners)].pop()
            assert (row[f'trivial_{jj + 1}'] == 'N') == twd, (name, 'twisting')
        holonomy_check(n, partner, perm, cl)
        tw = sum(1 for _, t in cl if t)
        E = all(len(cs) % 2 == 0 for cs, t in cl if not t)
        tally[(tw, E)] = tally.get((tw, E), 0) + 1
        if tw == 0:
            continue
        perms = [tuple(-1 if s == (h & 3) else perm[h][s] for s in range(4)) for h in range(4 * n)]
        P = unpack((n, tuple(partner), tuple(perms)))
        P.validate()
        flat = []
        for x in canon(P):
            flat.extend(x if isinstance(x, tuple) else (x,))
        (fe if E else fo).write(f"{tw} {n} {' '.join(map(str, flat))}\n")
    fe.close()
    fo.close()
    for kk in sorted(tally):
        print(f'# V={V} tw={kk[0]} E={"Y" if kk[1] else "N"}: {tally[kk]}')


if __name__ == '__main__':
    main()
