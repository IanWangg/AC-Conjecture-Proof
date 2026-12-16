#!/usr/bin/env python3
"""Round 48 (track thick): GAP-free check of the permutation certificates of round48_thick_gapg.py (also reads the
Round 47 format of round47_thick_gap3.py).  Any number of generators (x, y, z, w).

For every orbit with method QUOT or LOWINDEX the detail ends with "IMG P_1 ; P_2 ; ... ; P_G" (GAP cycle notation).
The script parses the permutations of {1..n}, applies every relator letter by letter (right action, capitals = inverse
permutations) to every point, and accepts the certificate iff every relator acts trivially and some generator acts
non-trivially.  An accepted certificate proves that the group <x, y, ... | relators> is non-trivial.

Usage: python3 -I -B round48_thick_permcheck.py CERT.json [CERT2.json ...]
"""
import json
import re
import sys


def perm_from_cycles(text, n):
    p = list(range(n + 1))
    for body in re.findall(r'\(([^()]*)\)', text):
        pts = [int(t) for t in body.split(',') if t.strip()]
        for i, a in enumerate(pts):
            p[a] = pts[(i + 1) % len(pts)]
    return p


def check(key, detail):
    img = detail.split('IMG', 1)[1]
    parts = [t.strip() for t in img.split(';')]
    nums = [int(t) for t in re.findall(r'\d+', img)]
    n = max(nums) if nums else 1
    perms = [perm_from_cycles(t, n) for t in parts]
    act = {}
    for i, p in enumerate(perms):
        q = [0] * (n + 1)
        for a in range(n + 1):
            q[p[a]] = a
        g = 'xyzw'[i]
        act[g], act[g.upper()] = p, q
    for w in key.split(','):
        for c in w:
            if c not in act:
                return False
        for a in range(1, n + 1):
            b = a
            for c in w:
                b = act[c][b]
            if b != a:
                return False
    return any(p[a] != a for p in perms for a in range(1, n + 1))


def main():
    tot = good = 0
    bad = []
    for fn in sys.argv[1:]:
        for key, v in json.load(open(fn))['orbits'].items():
            if v['method'] not in ('QUOT', 'LOWINDEX'):
                continue
            tot += 1
            if check(key, v['detail']):
                good += 1
            else:
                bad.append(key)
    print(json.dumps({'certificates': tot, 'certificates_ok': good, 'bad': bad[:20]}))


if __name__ == '__main__':
    main()
