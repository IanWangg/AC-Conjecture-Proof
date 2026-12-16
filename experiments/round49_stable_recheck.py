#!/usr/bin/env python3
"""Round 49 `stable`: independent re-check (Round 34's Python decoder and face tracer, not the C++ engine) of the
Theorem C verdicts in sample files written by `walk49 ... --sample FILE` (lines "tw V code verdict D3 D5 D7"):
tw(P) from the faces equals the stored tw, and the verdict is THMC iff tw >= 1 and every untwisted face has even
length (Round 47 Theorem C), else the first stage that fired is reported consistently (TW0 iff tw = 0).
The Delta_p verdicts are re-checked by `walk49 hcheck` (Round 36's backtracking hom counter); B4 lines by
round48_stable_bcheck.py.

  python3 -B round49_stable_recheck.py SAMPLEFILE [...]
"""
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402


def main():
    for fn in sys.argv[1:]:
        c = Counter()
        bad = 0
        for line in open(fn):
            p = line.split()
            if len(p) < 8:
                continue
            tw, V = int(p[0]), int(p[1])
            verdict = p[-4]
            d3, d5, d7 = int(p[-3]), int(p[-2]), int(p[-1])
            code = ' '.join(p[2:-4])
            Vd, partner, perm = decode(code)
            fcs = faces(Vd, partner, perm)
            k = sum(1 for cyc, t in fcs if t)
            alleven = all(len(cyc) % 2 == 0 for cyc, t in fcs if not t)
            thmc = k >= 1 and alleven
            exp = ('TW0' if k == 0 else 'THMC' if thmc else 'D3' if d3 > 0 else 'D5' if d5 > 0 else 'D7' if d7 > 0
                   else None)
            ok = Vd == V and k == tw and (exp == verdict if exp else verdict in ('B4', 'SURV', 'SURV_B4LIM'))
            ok = ok and len(fcs) == V + 1
            c[verdict] += 1
            if not ok:
                bad += 1
                print('MISMATCH', line[:100])
        print('%s: %d lines, %d mismatches; verdicts %s' % (os.path.basename(fn), sum(c.values()), bad, dict(c)))


if __name__ == '__main__':
    main()
