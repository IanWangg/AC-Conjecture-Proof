#!/usr/bin/env python3
"""Round 51, track stable: concatenate descent segments (path files in Round 33's slot encoding, blocks
"stepK_KIND V" + 4V rows) into one certificate path.

  python3 -B round51_stable_concat.py OUT SEG1 SEG2 ...

Segments with a single block (exhausted searches, no move) are skipped.  The remaining segments are ordered by
their start V (descending; the descent lowers V by one per segment).  Each joint is checked: the first block of a
segment must be isomorphic (Round 32's canon) to the last block of the previous one; that first block is then
dropped and the steps are renumbered.  The output is verified independently by Round 33's verifier
(round34_e562_pathverify.py for E562's spine), which re-checks every step in both directions.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round33_stable_pathverify import read_path  # noqa: E402
from round32_stable_moves import canon  # noqa: E402


def blocks(fn):
    L = open(fn).read().split("\n")
    out, i = [], 0
    while i < len(L):
        if not L[i].strip():
            i += 1
            continue
        name, V = L[i].split()
        V = int(V)
        out.append((name, V, L[i + 1:i + 1 + 4 * V]))
        i += 1 + 4 * V
    return out


def main():
    out, segs = sys.argv[1], sys.argv[2:]
    S = []
    for fn in segs:
        b = blocks(fn)
        if len(b) < 2:
            print("skip %s (single block)" % fn)
            continue
        S.append((b[0][1], fn, b))
    S.sort(key=lambda t: -t[0])
    res, prev = [], None
    for V0, fn, b in S:
        steps = read_path(fn)
        if prev is not None:
            assert canon(prev) == canon(steps[0][1]), "joint mismatch before %s" % fn
            b = b[1:]
        res.extend(b)
        prev = steps[-1][1]
        print("segment %s: V %d -> %d, %d moves" % (fn, V0, b[-1][1], len(steps) - 1))
    with open(out, "w") as f:
        for k, (name, V, rows) in enumerate(res):
            kind = name.split("_", 1)[1] if k > 0 else "start"
            f.write("step%d_%s %d\n" % (k, kind, V))
            f.write("\n".join(rows) + "\n")
    print("wrote %s: %d moves, V %d -> %d" % (out, len(res) - 1, res[0][1], res[-1][1]))


if __name__ == "__main__":
    main()
