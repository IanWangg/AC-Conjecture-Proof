#!/usr/bin/env python3
"""Round 37, track census: certificate that C2 = < x, y | x^5 y x^-2 y, x y^7 x y^-6 > is NON-TRIVIAL.

extract: parse the first 'HIT C2 -> 3D4(2)' block printed by experiments/round37_census_invscreen.g (GAP cycle
         notation, points 1..819) and write the certificate file (two image lists, 1-based, GAP convention
         i^(p*q) = (i^p)^q, i.e. words are evaluated left to right).
verify:  independent of GAP (pure Python; sympy only for the optional group order):
         - X, Y are permutations of {1..819};
         - the two ORIGINAL relators x^5 y x^-2 y and x y^7 x y^-6 evaluate to the identity;
         - X != identity (so the homomorphism C2 -> Sym(819) is non-trivial and C2 != 1);
         - orders of X, Y and the H2 relations (x^-2 y)^2 = (y^-6 x)^2 = 1 (consistency);
         - transitivity, and |<X,Y>| by sympy's Schreier-Sims (expected 211341312 = |3D4(2)|).
usage: python3 -B experiments/round37_census_c2cert.py extract GAP_OUTPUT CERTFILE
       python3 -B experiments/round37_census_c2cert.py verify CERTFILE [--order]
"""
import re
import sys


def parse_cycles(text, n):
    img = list(range(n + 1))
    for cyc in re.findall(r'\(([^()]*)\)', text):
        pts = [int(t) for t in cyc.split(',')]
        for i, a in enumerate(pts):
            img[a] = pts[(i + 1) % len(pts)]
    return img[1:]


def extract(gapout, cert):
    s = open(gapout).read()
    k = s.index('HIT C2 -> 3D4(2): x = ')
    s = s[k + len('HIT C2 -> 3D4(2): x = '):]
    xs, rest = s.split('\n  y = ', 1)
    ys = rest.split('\n  original relators', 1)[0]
    xs, ys = re.sub(r'\s+', '', xs), re.sub(r'\s+', '', ys)
    n = 819
    X, Y = parse_cycles(xs, n), parse_cycles(ys, n)
    with open(cert, 'w') as f:
        f.write('# Round 37 census: C2 = <x,y | x^5 y x^-2 y, x y^7 x y^-6> maps onto 3D4(2) (degree 819).\n')
        f.write('# Images of 1..819 under X (= image of x) and Y (= image of y); GAP convention, words evaluated left to right.\n')
        f.write('# Found by experiments/round37_census_invscreen.g (S = PrimitiveGroup of degree 819 and order 211341312).\n')
        f.write('X ' + ' '.join(map(str, X)) + '\n')
        f.write('Y ' + ' '.join(map(str, Y)) + '\n')
    print(f'wrote {cert}')


def load(cert):
    P = {}
    for line in open(cert):
        if line.startswith('#') or not line.strip():
            continue
        t = line.split()
        P[t[0]] = [int(v) - 1 for v in t[1:]]
    return P['X'], P['Y']


def mul(p, q):          # left to right: i -> q[p[i]]
    return [q[i] for i in p]


def inv(p):
    r = [0] * len(p)
    for i, a in enumerate(p):
        r[a] = i
    return r


def power(p, e):
    n = len(p)
    r = list(range(n))
    b = p if e >= 0 else inv(p)
    for _ in range(abs(e)):
        r = mul(r, b)
    return r


def word(w, X, Y):
    gens = {'x': X, 'y': Y, 'X': inv(X), 'Y': inv(Y)}
    r = list(range(len(X)))
    for c in w:
        r = mul(r, gens[c])
    return r


def order(p):
    n, ident, r, k = len(p), list(range(len(p))), p, 1
    while r != ident:
        r, k = mul(r, p), k + 1
    return k


def verify(cert, want_order):
    X, Y = load(cert)
    n = len(X)
    assert n == len(Y) == 819 and sorted(X) == list(range(n)) and sorted(Y) == list(range(n)), 'not permutations'
    ident = list(range(n))
    r1 = word('xxxxxyXXy', X, Y)            # x^5 y x^-2 y
    r2 = word('xyyyyyyyxYYYYYY', X, Y)      # x y^7 x y^-6
    h1 = word('XXyXXy', X, Y)               # (x^-2 y)^2
    h2 = word('YYYYYYxYYYYYYx', X, Y)       # (y^-6 x)^2
    print(f'degree {n}; order(X) = {order(X)}, order(Y) = {order(Y)}')
    print(f'relator x^5 y x^-2 y trivial: {r1 == ident}; relator x y^7 x y^-6 trivial: {r2 == ident}')
    print(f'(x^-2 y)^2 trivial: {h1 == ident}; (y^-6 x)^2 trivial: {h2 == ident}; X non-trivial: {X != ident}')
    seen, stack = {0}, [0]
    while stack:
        i = stack.pop()
        for g in (X, Y):
            if g[i] not in seen:
                seen.add(g[i]); stack.append(g[i])
    print(f'<X,Y> transitive on {n} points: {len(seen) == n}')
    ok = r1 == ident and r2 == ident and X != ident
    print('CERTIFICATE VALID: C2 has a non-trivial permutation image, hence C2 != 1' if ok else 'CERTIFICATE INVALID')
    if want_order:
        from sympy.combinatorics import Permutation, PermutationGroup
        G = PermutationGroup([Permutation(X), Permutation(Y)])
        print(f'|<X,Y>| (sympy Schreier-Sims) = {G.order()}  (|3D4(2)| = 211341312)')
    return ok


if __name__ == '__main__':
    if sys.argv[1] == 'extract':
        extract(sys.argv[2], sys.argv[3])
    else:
        sys.exit(0 if verify(sys.argv[2], '--order' in sys.argv) else 1)
