#!/usr/bin/env python3
"""Round 55 `stable` (research/round-55-stable.md, section 2): check that the corner successor `nxt` of the Lean file
lean/ACResearch/Round55/StableChainFaces.lean (transcribed here line by line) agrees with the slot data of the chain
spines P_V written by Round 54's builder (experiments/round54_stable_chain.py slots; file chainslots.txt: per
polyhedron "NAME V", then for each half-edge h = 4v + s a line "partner[h] perm[h][0..3]" with -1 at s).

  python3 -I -B round55_stable_nxtcheck.py chainslots.txt VMAX
For every V = 4 .. VMAX, every half-edge (v, o) and every in-slot i != o it compares the Lean successor
(v', s', perm(i)) with (partner >> 2, partner & 3, perm[h][i]) and prints the number of corners checked and of
mismatches.  It also traces all faces with the file's data and checks the face list of Round 54's Lemma 1.1 (V + 1
faces, two twisted bigons) by Round 35's rule.
"""
import sys


def pr(*p):
    return lambda i: p[i]


def nxt(m, v, i, o):
    c = lambda k: k + 3
    if v == 0:
        return {0: (1, 0, pr(0, 1, 2, 3)(i)), 1: (1, 1, pr(0, 1, 3, 2)(i)), 2: (1, 2, pr(0, 3, 2, 1)(i)),
                3: (2, 3, pr(0, 1, 2, 3)(i))}[o]
    if v == 1:
        return {0: (0, 0, pr(0, 1, 2, 3)(i)), 1: (0, 1, pr(0, 1, 3, 2)(i)), 2: (0, 2, pr(0, 3, 2, 1)(i)),
                3: (2, 1, pr(2, 0, 3, 3)(i))}[o]
    if v == 2:
        return {0: (c(0), 0, pr(0, 1, 2, 3)(i)), 1: (1, 3, pr(1, 1, 0, 2)(i)), 2: (c(0), 1, pr(3, 2, 2, 0)(i)),
                3: (0, 3, pr(0, 1, 2, 3)(i))}[o]
    k = v - 3
    if o == 0:
        return (2, 0, pr(0, 1, 2, 3)(i)) if k == 0 else (c(k - 1), 2, pr(0, 0, 3, 1)(i))
    if o == 1:
        return (2, 2, pr(3, 1, 1, 0)(i)) if k == 0 else (c(k - 1), 3, pr(1, 1, 0, 2)(i))
    if o == 2:
        return (c(k + 1), 0, pr(1, 3, 2, 2)(i)) if k < m else (c(m), 3, pr(1, 2, 2, 0)(i))
    return (c(k + 1), 1, pr(2, 0, 3, 3)(i)) if k < m else (c(m), 2, pr(3, 0, 1, 3)(i))


def read(fn):
    polys, cur = {}, None
    for line in open(fn):
        t = line.split()
        if not t:
            continue
        if not t[0].lstrip('-').isdigit():
            cur = t[0]; polys[cur] = []
        else:
            polys[cur].append([int(x) for x in t])
    return polys


polys = read(sys.argv[1])
vmax = int(sys.argv[2])
tot = bad = 0
for V in range(4, vmax + 1):
    rows = polys['P%d' % V]
    m = V - 4
    for v in range(V):
        for o in range(4):
            h = 4 * v + o
            part, perm = rows[h][0], rows[h][1:]
            for i in range(4):
                if i == o:
                    continue
                tot += 1
                if nxt(m, v, i, o) != (part >> 2, part & 3, perm[i]):
                    bad += 1
    # faces by Round 35's rule with the Lean successor
    used, faces = set(), []
    for v in range(V):
        for a in range(4):
            for b in range(4):
                if a == b or (v, a, b) in used or (v, b, a) in used:
                    continue
                cyc, x = [], (v, a, b)
                while True:
                    used.add(x); cyc.append(x)
                    x = nxt(m, *x)
                    if x == (v, a, b):
                        break
                lab = min(s for s in range(4) if s not in (a, b)); lab0 = lab
                for (cv, ci, co) in cyc:
                    lab = nxt(m, cv, lab, co)[2]
                faces.append((len(cyc), lab != lab0))
    nf, ntw = len(faces), sum(t for _, t in faces)
    lens = sorted(l for l, _ in faces)
    exp = sorted([2, 2, 10, 3, 2 * m + 7] + [4] * m) if m >= 1 else sorted([2, 2, 10, 7])
    ok = nf == V + 1 and ntw == 2 and sorted(l for l, t in faces if t) == [2, 2] and lens == (exp if m >= 1 else lens)
    if not ok:
        print('V=%d face check FAILED: %d faces, %d twisted, lengths %s' % (V, nf, ntw, lens))
print('corners checked %d, mismatches %d (V = 4 .. %d)' % (tot, bad, vmax))
