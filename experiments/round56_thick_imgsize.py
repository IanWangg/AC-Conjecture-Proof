#!/usr/bin/env python3
"""round56_thick_imgsize.py -- Round 56, track thick.  Written for this round (research/round-56-thick.md section 2.2).

Names the image group of permutation certificates (format of experiments/round48_thick_permcheck.py, detail
"PSL(2,p) ... IMG P_x ; P_y ; P_z").  Writes a GAP script that, for every orbit, forms G = <P_x, P_y, P_z>, checks
that every relator of the key evaluates to the identity (second check, independent of permcheck), and prints
key, p, |G|, p(p^2-1)/2, IsTransitive and whether G is simple.  Run the script with
    gap -q -o 2g OUT.g < /dev/null > OUT.txt
Usage: python3 -I -B round56_thick_imgsize.py CERT.json OUT.g
"""
import json
import re
import sys


def gapword(w):
    return '*'.join({'x': 'a', 'y': 'b', 'z': 'c', 'X': 'a^-1', 'Y': 'b^-1', 'Z': 'c^-1'}[ch] for ch in w)


def main():
    d = json.load(open(sys.argv[1]))
    out = open(sys.argv[2], 'w')
    out.write('res := [];\n')
    for key, v in sorted(d['orbits'].items()):
        det = v['detail']
        m = re.search(r'PSL\(2,\s*(\d+)\)', det)
        p = int(m.group(1)) if m else 0
        img = det.split('IMG', 1)[1]
        perms = [t.strip() for t in img.split(';')]
        perms = [q if q else '()' for q in perms]
        rels = key.split(',')
        out.write('a := %s;; b := %s;; c := %s;;\n' % tuple(perms[:3]))
        out.write('G := Group(a, b, c);;\n')
        out.write('ok := ForAll([%s], r -> r = ());;\n' % ', '.join(gapword(r) for r in rels))
        out.write('Print("%s\\t", %d, "\\t", ok, "\\t", Size(G), "\\t", %d, "\\t", IsTransitive(G, MovedPoints(G)), '
                  '"\\t", IsSimpleGroup(G), "\\n");\n' % (key, p, p * (p * p - 1) // 2))
    out.write('QUIT;\n')


if __name__ == '__main__':
    main()
