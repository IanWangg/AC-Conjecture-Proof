#!/usr/bin/env python3
"""Round 46, track en: compare a torus-ball closure Cl+(n, 0) (class dump cls_en{n}_und.txt in TBDIR) with the Round 37-cap closure
Cl(n, 0) and the raised-cap closures Cl(n, 2), Cl(n, 4) of Round 45 (class dumps in E45DIR/capr/runs or E45DIR/c2sym/runs or
E45DIR/runs): containment, the classes of WL <= 2n + 20 of Cl(n, c) missing from Cl(n, 0) and how many of them Cl+ contains,
and the classes of WL <= 2n + 20 of Cl+ outside Cl(n, c) (by WL - 2n).  research/round-46-en.md, section 2.2.
usage: python3 -B round46_en_compare.py TBDIR E45DIR n1,n2,...
"""
import os
import sys
from collections import Counter


def load(n, tag, dirs):
    for d in dirs:
        f = '%s/cls_en%d_und%s.txt' % (d, n, tag)
        if os.path.exists(f):
            return {l.split()[0] for l in open(f) if l.strip()}
    return None


def main():
    tbdir, e45 = sys.argv[1], sys.argv[2]
    for n in [int(a) for a in sys.argv[3].split(',')]:
        P = load(n, '', [tbdir])
        if P is None:
            print('n=%d: no Cl+ run' % n)
            continue
        A = load(n, '', [e45 + '/capr/runs', e45 + '/runs'])
        C2 = load(n, 'd2', [e45 + '/capr/runs', e45 + '/c2sym/runs'])
        C4 = load(n, 'd4', [e45 + '/capr/runs'])
        low = lambda S: {w for w in S if len(w) <= 2 * n + 20}
        s = 'n=%d: |Cl+| = %d, |Cl(n,0)| = %d, Cl(n,0) in Cl+: %s' % (n, len(P), len(A), A <= P)
        for c, Cc in ((2, C2), (4, C4)):
            if Cc is None:
                continue
            m = low(Cc) - A
            s += '; c=%d: |Cl(n,%d)| = %d, low(Cl(n,%d)) - Cl(n,0) = %d of which in Cl+ %d; low(Cl+) - Cl(n,%d) = %d %s' % (
                c, c, len(Cc), c, len(m), len(m & P), c, len(low(P) - Cc),
                sorted(Counter(len(w) - 2 * n for w in low(P) - Cc).items()))
        print(s)


if __name__ == '__main__':
    main()
