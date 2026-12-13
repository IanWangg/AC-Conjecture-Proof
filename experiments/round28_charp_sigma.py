#!/usr/bin/env python3
"""Round 28 `charp`: check that a label permutation is a symmetry of a CRT chart (report §3.5).

For the weight-free (-+-) chart, sigma = (0 2) preserves t = (-,+,-).  The script
  1. maps every vertex class Wk = |a b c; f e d| to the class of the relabelled colouring (canonical
     form via round27_nullsector_core.canon) and every weight w(x) to w(sigma x);
  2. checks that the image of every generator of `ideal I` is a non-zero scalar multiple of a generator
     (so sigma(I) = I);
  3. checks that every `poly TV_*` is mapped to itself exactly;
  4. prints the images of the requested classes (default W0, W65) and of a self-odd list.

  python3 -B experiments/round28_charp_sigma.py <chart.sing> [--perm 2,1,0] [--show W0,W65]
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import canon  # noqa: E402
from round28_charp_identify import parse_classes, parse_poly  # noqa: E402


def normalise(P, p):
    """scale a polynomial dict so that its largest monomial has coefficient 1; return a hashable form."""
    if not P:
        return ()
    m0 = max(P)
    inv = pow(P[m0], p - 2, p)
    return tuple(sorted((m, (c * inv) % p) for m, c in P.items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('chart')
    ap.add_argument('--perm', default='2,1,0', help='image of labels 0,1,2')
    ap.add_argument('--show', default='W0,W65')
    a = ap.parse_args()
    txt = open(a.chart).read()
    p = int(re.search(r"^ring r = (\d+),", txt, re.M).group(1))
    perm = [int(x) for x in a.perm.split(',')]
    classes = parse_classes(txt)
    inv_classes = {v: k for k, v in classes.items()}
    vmap = {}
    for k, key in classes.items():
        img = canon(tuple(perm[x] for x in key))
        vmap['W%d' % k] = 'W%d' % inv_classes[img]
    for x in range(len(perm)):
        vmap['w%d' % x] = 'w%d' % perm[x]
    assert sorted(vmap.values()) == sorted(vmap.keys()), "not a bijection on variables"

    def apply(P):
        Q = {}
        for mono, c in P.items():
            m2 = tuple(sorted((vmap[v], e) for v, e in mono))
            Q[m2] = (Q.get(m2, 0) + c) % p
        return {m: c for m, c in Q.items() if c}

    body = re.search(r"ideal I =(.*?);", txt, re.S).group(1)
    gens = [re.sub(r"\s+", "", g) for g in body.split(',')]
    gens = [g for g in gens if g]
    G = [parse_poly(g, p) for g in gens]
    Gset = {normalise(P, p) for P in G}
    bad = sum(1 for P in G if normalise(apply(P), p) not in Gset)
    print("chart %s  p = %d  perm %s" % (os.path.basename(a.chart), p, perm))
    print("generators: %d (distinct up to scalar: %d); images not among the generators: %d"
          % (len(G), len(Gset), bad))
    tv = re.findall(r"^poly (TV_\w+) = (.*?);", txt, re.M | re.S)
    tv_bad = [name for name, s in tv if apply(parse_poly(re.sub(r"\s+", "", s), p)) != parse_poly(re.sub(r"\s+", "", s), p)]
    print("TV polynomials: %d; not invariant: %d %s" % (len(tv), len(tv_bad), tv_bad))
    for w in a.show.split(','):
        print("  %s -> %s" % (w, vmap[w]))
    ok = bad == 0 and not tv_bad
    print("SYMMETRY", "OK" if ok else "FAILS")
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
