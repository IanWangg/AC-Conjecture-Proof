#!/usr/bin/env python3
"""Round 42 `stable` (research/round-42-stable.md, sec. 1.3): independent recount of |Hom(Gamma(P), A_5)|.

Second check of `a5_40t a5 --countonly 1` (experiments/round40_stable_a5.cpp), sharing only the presentation
(round38_stable_freeproof.presentation) and Round 41's Tietze step: A_5 as even permutations of 5 points, backtracking
over the remaining generators with every relator (untwisted words, squares of twisted words) checked as soon as its
letters are assigned.  Free value for tw = k: 16^k.

  python3 -B round42_stable_a5check.py FILE.lt [--max N] [--every M]     # lines "tw V code"
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round41_stable_alexander as AL  # noqa: E402
from round38_stable_freeproof import presentation  # noqa: E402


def a5():
    els = [p for p in itertools.permutations(range(5))
           if sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0]
    idx = {p: i for i, p in enumerate(els)}
    mul = [[idx[tuple(a[b[x]] for x in range(5))] for b in els] for a in els]
    inv = [idx[tuple(sorted(range(5), key=lambda x: p[x]))] for p in els]
    return els, mul, inv


def count_homs(g, U, W):
    els, mul, inv = a5()
    gens, U2, W2 = AL.tietze(g, U, W)
    gens = sorted(gens)
    pos = {x: i for i, x in enumerate(gens)}
    rels = [AL.red(u) for u in U2] + [AL.red(w + w) for w in W2]
    rels = [r for r in rels if r]
    # relators indexed by the position of their last-assigned generator
    by_last = [[] for _ in gens]
    for r in rels:
        by_last[max(pos[abs(x)] for x in r)].append([(pos[abs(x)], x > 0) for x in r])
    val = [0] * len(gens)

    def ok(r):
        e = 0  # identity is els[0] = (0,1,2,3,4)
        for p, s in r:
            e = mul[e][val[p] if s else inv[val[p]]]
        return e == 0

    def rec(i):
        if i == len(gens):
            return 1
        c = 0
        for v in range(60):
            val[i] = v
            if all(ok(r) for r in by_last[i]):
                c += rec(i + 1)
        return c

    return rec(0), len(gens)


def main():
    fn = sys.argv[1]
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 10 ** 9
    every = int(sys.argv[sys.argv.index("--every") + 1]) if "--every" in sys.argv else 1
    done = 0
    for i, ln in enumerate(open(fn)):
        if i % every:
            continue
        if done >= mx:
            break
        p = ln.split()
        g, unt, tw, tree = presentation(" ".join(p[2:]))
        c, ng = count_homs(g, [list(u) for u in unt], [list(x) for x in tw])
        print("line %d (tw %s, V %s): %d generators after Tietze, |Hom(Gamma, A5)| = %d (free: %d)"
              % (i + 1, p[0], p[1], ng, c, 16 ** int(p[0])))
        sys.stdout.flush()
        done += 1


if __name__ == "__main__":
    main()
