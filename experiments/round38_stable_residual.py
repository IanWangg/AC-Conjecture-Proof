#!/usr/bin/env python3
"""Round 38 `stable`: the prover's greedy residual as a candidate search energy (research/round-38-stable.md, §7).

residual(P) = 0 if the greedy phase of round38_stable_freeproof (E, A, R moves and length-decreasing Whitehead moves,
no plateau search, 2 s cap) proves Gamma(P) free, else the total relator length left plus the number of alive
generators outside I.  Prints, per input lt file and twist: number of classes, zeros, minimum and median.

  python3 -B round38_stable_residual.py LTFILE [LTFILE ...]
"""
import os
import sys
import time
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round38_stable_freeproof as fp  # noqa: E402


def residual(code, cap=2.0):
    g, unt, tw, tree = fp.presentation(code)
    st = fp.State(range(1, g + 1), unt, tw, set(), [])
    fp.DEADLINE[0] = time.time() + cap
    try:
        st.normalise()
        st.simple_moves()
        while not st.done() and fp.reduce_total(st, plateau=0):
            st.simple_moves()
    except fp.Timeout:
        pass
    fp.DEADLINE[0] = None
    return 0 if st.done() else st.length() + len(st.alive - st.I)


def main():
    for fn in sys.argv[1:]:
        d = defaultdict(list)
        t0 = time.time()
        for ln in open(fn):
            p = ln.split()
            if len(p) < 4:
                continue
            d[int(p[0])].append(residual(" ".join(p[2:])))
        print(os.path.basename(fn), "%.0fs" % (time.time() - t0), "; ".join(
            "tw=%d: n=%d zero=%d min=%d median=%d" % (t, len(v), v.count(0), min(v), sorted(v)[len(v) // 2])
            for t, v in sorted(d.items())))


if __name__ == "__main__":
    main()
