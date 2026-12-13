#!/usr/bin/env python3
"""Round 30, track bridgelemma: four-syllable (hub / Baumslag-Solitar type) partners among teleport states.

Reads famenum output lines "r,s a,b,c,d" (r torus, s partner), classifies each partner with
experiments/round28_finiteness_bridgecheck.py (classify; torus partners are skipped) and computes the minimal cyclic
syllable number over the Whitehead-minimal level set of s (experiments/round30_bridgelemma_shapes.py: shape).
Prints the distinct non-torus partner classes with at most 4 syllables, with the shortest state in which each occurs.

Usage: python3 round30_bridgelemma_seedshapes.py SEEDFILE [SEEDFILE ...]
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import classify, canon, cycred, minimal_set  # noqa: E402
from round30_bridgelemma_shapes import shape  # noqa: E402


def main():
    seen = {}
    hist = Counter()
    nlines = 0
    for fn in sys.argv[1:]:
        for line in open(fn):
            line = line.strip()
            if not line:
                continue
            nlines += 1
            pair = line.split()[0]
            r, s = pair.split(',')
            k = canon(cycred(s))
            L = len(r) + len(s)
            if k in seen:
                if L < seen[k][3]:
                    seen[k] = seen[k][:3] + (L, pair)
                continue
            c = classify(s)
            if c.startswith('T('):
                seen[k] = (c, None, None, L, pair)
                continue
            WL, S, _ = minimal_set(s)
            ns, kind = shape(S)
            seen[k] = (c, ns, (WL, min(S) if S else '', kind), L, pair)
    for k, v in seen.items():
        if v[1] is not None:
            hist[v[1]] += 1
    print(f'# {nlines} teleport lines; distinct partner classes: {len(seen)}; non-torus classes by minimal syllable number: '
          + ' '.join(f'{a}:{hist[a]}' for a in sorted(hist)))
    four = sorted((v[3], v[2][0], v[2][1], v[2][2], v[4]) for v in seen.values() if v[1] is not None and v[1] <= 4)
    for L, WL, rep, kind, pair in four:
        print(f'   {kind or "<=3syl"} WL {WL} class {rep}  shortest state length {L}: {pair}')


if __name__ == '__main__':
    main()
