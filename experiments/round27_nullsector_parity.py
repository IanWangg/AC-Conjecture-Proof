#!/usr/bin/env python3
"""Round 27 nullsector: the parity constraint in characteristic 0 (report §3.2).

For a chart file over Q (round26_nilpotent_gen.py, t-signs fixed, w(0) = 1) and its Groebner basis
(written as "<leadcoef> ; <poly>" per line), compare
  * the vertex classes W_i that are themselves elements of the basis (forced V = 0), with
  * the vertex classes containing a triad (a,b,c) with t(a)t(b)t(c) = -1 ("odd" classes), and
  * the classes containing a triad (a,a,a) with t(a) = -1.
Not every odd class need be forced (three labels: 29 of 48 are; for the other 19 no power <= 8, also
times w(1)w(2), lies in the ideal, and for three of them experiments/round27_nullsector_rabin.sing
shows that they are not in the radical; report §3.2).

  python3 -B experiments/round27_nullsector_parity.py <chart.sing> <gb.txt> [...more pairs]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def triads(col):
    e = {(0, 1): col[0], (0, 2): col[1], (0, 3): col[2], (1, 2): col[3], (1, 3): col[4], (2, 3): col[5]}
    return [tuple(sorted(e[tuple(sorted((v, u)))] for u in range(4) if u != v)) for v in range(4)]


def check(chart, gbfile):
    from round25_kingtv_core import VarTable
    from round25_kingtv_pipeline import colourset
    head = open(chart).readline()
    m = re.search(r"colourset (\w+), t-signs ([+-]+),", head)
    cs, signs = m.group(1), m.group(2)
    F = colourset(cs)
    VT = VarTable(F)
    tsign = {}
    for o, sg in zip(VT.worbs, signs):
        lab = F.labels[o]
        tsign[lab] = 1 if sg == "+" else -1
        tsign[F.inv.get(lab, lab) if F.inv else lab] = tsign[lab]
    odd = set()
    for i, key in enumerate(VT.Wclasses):
        col = tuple(F.labels[j] for j in key)
        if any(tsign[a] * tsign[b] * tsign[c] == -1 for a, b, c in triads(col)):
            odd.add(i)
    single = set()
    for line in open(gbfile):
        if ";" not in line:
            continue
        poly = line.split(";", 1)[1].strip()
        if re.fullmatch(r"W\d+", poly):
            single.add(int(poly[1:]))
    # classes containing a "self-odd" triad (a,a,a) with t(a) = -1
    selfodd = set()
    for i, key in enumerate(VT.Wclasses):
        col = tuple(F.labels[j] for j in key)
        if any(a == b == c and tsign[a] == -1 for a, b, c in triads(col)):
            selfodd.add(i)
    print("%s (t-signs %s): %d classes, %d odd, %d single-variable basis elements; single = odd: %s; "
          "single within odd: %s; classes with a triad (a,a,a), t(a) = -1: %d, all forced: %s" % (
              cs, signs, len(VT.Wclasses), len(odd), len(single), single == odd, single <= odd,
              len(selfodd), selfodd <= single))
    return single <= odd and selfodd <= single


def main():
    args = sys.argv[1:]
    ok = True
    for i in range(0, len(args), 2):
        ok &= check(args[i], args[i + 1])
    print("PARITY: every forced single variable is an odd class, and every class with a triad (a,a,a), "
          "t(a) = -1, is forced" if ok else "PARITY: VIOLATED")


if __name__ == "__main__":
    main()
