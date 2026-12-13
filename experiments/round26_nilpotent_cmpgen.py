#!/usr/bin/env python3
"""Round 26 nilpotent: compare two component files written by round26_nilpotent_gen.py, one from the
first implementation (round25_kingtv_core.py) and one with --second (round25_kingtv_second.py):
same ring line, same generator set up to sign, identical state sums (exact rational parsing by the
second implementation's own polynomial parser).

  python3 -B round26_nilpotent_cmpgen.py <first.sing> <second.sing>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round25_kingtv_second as S2  # noqa: E402


def load(path):
    txt = open(path).read()
    m = re.search(r'ideal I = (.*?);\n', txt, re.S)
    gens = [g.strip() for g in m.group(1).split(',\n')]
    sums = dict(re.findall(r'poly (TV_\w+) = (.*?);\n', txt))
    ring = re.search(r'ring r = (.*?);', txt).group(1)
    return ring, gens, sums


def key(s):
    P = S2.parse_poly(s)
    a = tuple(sorted(P.items()))
    b = tuple(sorted((m, -c) for m, c in P.items()))
    return min(a, b)


def main():
    r1, g1, s1 = load(sys.argv[1])
    r2, g2, s2 = load(sys.argv[2])
    K1 = {key(g) for g in g1}
    K2 = {key(g) for g in g2}
    same_sums = set(s1) == set(s2) and all(S2.parse_poly(s1[k]) == S2.parse_poly(s2[k]) for k in s1)
    print("ring equal: %s | generators: first %d, second %d, identical up to sign: %s | %d state sums identical: %s" % (
        r1 == r2, len(K1), len(K2), K1 == K2, len(s1), same_sums))


if __name__ == '__main__':
    main()
