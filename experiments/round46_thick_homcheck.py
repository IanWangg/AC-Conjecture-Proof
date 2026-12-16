#!/usr/bin/env python3
"""Round 46 (track thick): GAP-free check of the non-triviality certificates written by round46_thick_gapcheck.py.

Each certificate gives permutations X, Y (cycle notation, as printed by GAP).  The check: the relators of the orbit
key evaluate to the identity permutation (so x -> X, y -> Y defines a homomorphism of <x, y | r1, r2>) and the image
is non-trivial (X or Y is not the identity).  A non-trivial homomorphic image proves the group non-trivial.

Usage: python3 -I -B round46_thick_homcheck.py GAPCHECK.json
"""
import json
import re
import sys


def parse_perm(s):
    s = s.strip()
    cyc = re.findall(r'\(([^()]*)\)', s)
    pts = set()
    cycles = []
    for c in cyc:
        c = [int(t) for t in c.split(',') if t.strip()]
        cycles.append(c)
        pts.update(c)
    n = max(pts) if pts else 1
    p = list(range(n + 1))
    for c in cycles:
        for i, a in enumerate(c):
            p[a] = c[(i + 1) % len(c)]
    return p


def compose(p, q, n):        # apply p then q
    return [q[p[i]] if p[i] < len(q) else p[i] for i in range(n + 1)]


def pad(p, n):
    return p + list(range(len(p), n + 1))


def main():
    d = json.load(open(sys.argv[1]))
    ok = bad = 0
    for key, v in d['orbits'].items():
        det = v['detail']
        if 'IMG' not in det:
            bad += 1
            print('NO CERTIFICATE', key, v)
            continue
        imgs = det.split('IMG', 1)[1].split(';')
        X = parse_perm(imgs[0])
        Y = parse_perm(imgs[1])
        n = max(len(X), len(Y)) - 1
        X, Y = pad(X, n), pad(Y, n)
        Xi = [0] * (n + 1)
        Yi = [0] * (n + 1)
        for i in range(n + 1):
            Xi[X[i]] = i
            Yi[Y[i]] = i
        M = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
        ident = list(range(n + 1))
        good = True
        for w in key.split(','):
            p = ident[:]
            for c in w:
                p = compose(p, M[c], n)
            if p != ident:
                good = False
        nontriv = X != ident or Y != ident
        if good and nontriv:
            ok += 1
        else:
            bad += 1
            print('FAIL', key, v)
    print(json.dumps({'certificates_ok': ok, 'failed': bad}))


if __name__ == '__main__':
    main()
