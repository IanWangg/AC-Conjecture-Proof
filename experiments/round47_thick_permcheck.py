#!/usr/bin/env python3
"""Round 47 (track thick): GAP-free check of the permutation certificates written by round47_thick_gap3.py.

For each orbit with method LOWINDEX or QUOT the detail is "... IMG P_x ; P_y ; P_z" with GAP cycle notation.  The
script parses the permutations, checks that every relator maps to the identity (right action, letters applied left to
right, capitals = inverse permutations) and that some generator maps to a non-identity permutation.  This proves the
group <x, y, z | r1, r2, r3> non-trivial.

Usage: python3 -I -B round47_thick_permcheck.py CERT.json [CERT2.json ...]
"""
import json
import re
import sys


def parse_perm(s, n):
    p = list(range(n + 1))
    for cyc in re.findall(r'\(([^()]*)\)', s):
        if not cyc.strip():
            continue
        pts = [int(t) for t in cyc.split(',')]
        for a, b in zip(pts, pts[1:] + pts[:1]):
            p[a] = b
    return p


def main():
    total = ok = 0
    for fn in sys.argv[1:]:
        data = json.load(open(fn))
        for key, v in data['orbits'].items():
            if v['method'] not in ('LOWINDEX', 'QUOT'):
                continue
            total += 1
            img = v['detail'].split(' IMG ', 1)[1]
            parts = [t.strip() for t in img.split(';')]
            nums = [int(t) for t in re.findall(r'\d+', img)]
            n = max(nums) if nums else 1
            P = [parse_perm(t, n) for t in parts]
            inv = []
            for p in P:
                q = [0] * (n + 1)
                for i in range(n + 1):
                    q[p[i]] = i
                inv.append(q)
            lett = {'x': P[0], 'X': inv[0], 'y': P[1], 'Y': inv[1], 'z': P[2], 'Z': inv[2]}
            good = True
            for w in key.split(','):
                for i in range(1, n + 1):
                    j = i
                    for c in w:
                        j = lett[c][j]
                    if j != i:
                        good = False
            nontriv = any(p[i] != i for p in P for i in range(1, n + 1))
            if good and nontriv:
                ok += 1
            else:
                print('BAD', key, v['method'], file=sys.stderr)
    print(json.dumps({'certificates': total, 'certificates_ok': ok}))


if __name__ == '__main__':
    main()
