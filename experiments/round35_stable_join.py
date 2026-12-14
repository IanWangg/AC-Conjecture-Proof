#!/usr/bin/env python3
"""Round 35 `stable`: join the per-class results of the two independent tests of "pi_1(P~) free" on one
low-twist dump (round35_stable_mm --dumptw):
  * GAP (round35_stable_cover.g on the records of round35_stable_cover.py --gap): FREE / NOTFREE:<reason> /
    UNDECIDED, with the cross-check K = ker(w) <= Gamma vs the direct cover presentation;
  * C++ (round35_stable_homcount): |Hom(Gamma, G)|, #epimorphisms, #homs with an image that is not an image of
    (Z/2)^{*2} (for tw = 2: an image of odd order > 1, or A4, A5, ...).
Consistency rules checked (Theorem 1.3 / Lemma 1.1 of round-35-stable):
  * FREE (tw = 2)  =>  |Hom(Gamma, A5)| = 256 and no non-dihedral image;
  * an epimorphism Gamma -> A5 (tw = 2)  =>  NOTFREE.
Classes are matched by their position among the lines of the dump with the given tw.

  python3 -B round35_stable_join.py LT_FILE --tw 2 [--gapres RES] [--hc HC] [--out OUT]
"""
import argparse
import re
from collections import Counter


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lt")
    ap.add_argument("--tw", type=int, default=2)
    ap.add_argument("--gapres", default=None)
    ap.add_argument("--hc", default=None)
    a = ap.parse_args()
    idx = []  # line numbers (k) of classes with this tw, in order
    for k, ln in enumerate(open(a.lt)):
        p = ln.split()
        if p and int(p[0]) == a.tw:
            idx.append(k)
    gap = {}
    if a.gapres:
        txt = open(a.gapres).read().replace("\\\n", "").replace("\n ", " ")
        for m in re.finditer(r'\[ "c(\d+)", (\d+), "([^"]+)"', txt):
            if int(m.group(2)) == a.tw:
                gap[int(m.group(1))] = m.group(3)
    hc = {}
    if a.hc:
        rows = [ln.split() for ln in open(a.hc) if ln.strip()]
        rows = [r for r in rows if int(r[0]) == a.tw]
        for k, r in zip(idx, rows):
            hc[k] = (int(r[3]), int(r[4]), int(r[6]) if len(r) > 6 else -1)
    print("%s: %d classes with tw = %d; GAP results %d; homcount results %d" % (a.lt, len(idx), a.tw, len(gap), len(hc)))
    joint = Counter()
    bad = []
    for k in idx:
        g = gap.get(k, "-")
        gk = g.split(":")[0]
        h = hc.get(k)
        hkey = "-" if h is None else ("aborted" if h[0] < 0 else ("hom=%d epi=%d nondih=%s" % (h[0], h[1], "yes" if h[2] > 0 else "no")))
        joint[(gk, hkey)] += 1
        if a.tw == 2 and h is not None and h[0] >= 0:
            if gk == "FREE" and (h[0] != 256 or h[2] > 0):
                bad.append((k, g, h))
            if h[1] > 0 and gk == "FREE":
                bad.append((k, g, h))
    for key, c in sorted(joint.items(), key=lambda x: -x[1]):
        print("  %6d  GAP=%-10s  C++: %s" % (c, key[0], key[1]))
    nfree = sum(c for (gk, _), c in joint.items() if gk == "FREE")
    print("FREE (pi_1(P~) free of rank tw-1, proved by Tietze in GAP): %d" % nfree)
    print("inconsistencies: %d %s" % (len(bad), bad[:5]))


if __name__ == "__main__":
    main()
