#!/usr/bin/env python3
"""Round 43 `stable` (research/round-43-stable.md, section 2.4): independent check of |Hom(Gamma, A_5)| and of the
cone-removal counts kappa_i = |Hom(Gamma / <<W_i>>, A_5)| computed by round43_stable_meet.cpp (meet43 conecounts).

Independent code path: the presentation of Gamma is built by round38_stable_freeproof.presentation (Python, Round 38),
reduced by round41_stable_alexander.tietze, and homomorphisms into A_5 (even permutations of 5 points) are counted by a
plain backtracking over generator images (a relator is tested as soon as all its generators have images).  Only classes
whose reduced presentation has at most GMAX generators (default 3) are checked; the others are reported as skipped.

  python3 -B round43_stable_kappacheck.py LTFILE [--max N] [--gmax G]
Output per class: "line L: A5=COUNT kappa=[sorted counts]" (compare with meet43 conecounts: same multiset expected).
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round38_stable_freeproof import presentation  # noqa: E402
import round41_stable_alexander as AL  # noqa: E402


def a5():
    els = [p for p in itertools.permutations(range(5))
           if sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0]
    idx = {p: i for i, p in enumerate(els)}
    mul = [[idx[tuple(a[b[k]] for k in range(5))] for b in els] for a in els]   # (a*b)(k) = a(b(k))
    e = idx[tuple(range(5))]
    inv = [next(j for j in range(60) if mul[i][j] == e) for i in range(60)]
    return mul, inv, e


MUL, INV, E = a5()


def count(gens, rels):
    """number of homomorphisms <gens | rels> -> A_5; gens a list of positive generator ids, rels lists of +-ids."""
    order = list(gens)
    pos = {x: i for i, x in enumerate(order)}
    at = [[] for _ in order]
    for r in rels:
        if r:
            at[max(pos[abs(x)] for x in r)].append(r)
    img = {}
    n = len(order)

    def ok(r):
        h = E
        for x in r:
            y = img[abs(x)]
            h = MUL[h][y if x > 0 else INV[y]]
        return h == E

    def rec(i):
        if i == n:
            return 1
        tot = 0
        for v in range(60):
            img[order[i]] = v
            if all(ok(r) for r in at[i]):
                tot += rec(i + 1)
        return tot

    return rec(0)


def main():
    fn = sys.argv[1]
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else None
    gmax = int(sys.argv[sys.argv.index("--gmax") + 1]) if "--gmax" in sys.argv else 3
    done = skipped = 0
    for ln, line in enumerate(open(fn), 1):
        if mx is not None and done >= mx:
            break
        p = line.split()
        g, unt, tw, tree = presentation(" ".join(p[2:]))
        gens, U, W = AL.tietze(g, [list(u) for u in unt], [list(x) for x in tw])
        gens = sorted(gens)
        if len(gens) > gmax:
            skipped += 1
            continue
        base = [u for u in U if u] + [w + w for w in W if w]
        total = count(gens, base)
        kap = sorted(count(gens, base + [w]) for w in W)
        print("line %d: V=%s tw=%s gens=%d A5=%d kappa=%s" % (ln, p[1], p[0], len(gens), total, kap))
        sys.stdout.flush()
        done += 1
    print("checked %d classes, skipped %d (more than %d generators after Tietze)" % (done, skipped, gmax))


if __name__ == "__main__":
    main()
