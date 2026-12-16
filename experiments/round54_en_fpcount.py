#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §2.2): second check of the Groebner-basis description of the irreducible character
variety of G_{W1}, W1 = x^8 y X^7 y^3 x y^3 x Y X Y^3, by brute force over F_p.
(1) Brute force: every trace triple (a, b, c) in F_p^3 with kappa = a^2 + b^2 + c^2 - abc - 4 != 0 (absolutely irreducible
    pair) is realised by A = [[0, -1], [1, a]], B solved as in round53_en_pslsep.cpp; count those with W1(A, B) = +-I and record
    tr x = a.
(2) Prediction: the F_p-points of the components found by Singular (round-54-en.md §2.2):
    eps = +1: {c^2 - c - 1, b - c, a - bc + c}, {c^2 + c - 1, b + c, a - bc + c}, {25c^4 - 117c^2 + 81, 27b - 25c^2 + 45, a - bc + c}
    eps = -1: {c^2 - c - 1, b + c, a - bc - c}, {c^2 + c - 1, b - c, a - bc - c}, {25c^4 - 117c^2 + 81, 27b + 25c^2 - 45, a - bc - c}
The two sets must coincide for every p not dividing the denominators (p != 3, 5).
usage: round54_en_fpcount.py p1 p2 ..."""
import sys
W = 'xxxxxxxxyXXXXXXXyyyxyyyxYXYYY'
def mul(m, n, p): return ((m[0]*n[0]+m[1]*n[2]) % p, (m[0]*n[1]+m[1]*n[3]) % p, (m[2]*n[0]+m[3]*n[2]) % p, (m[2]*n[1]+m[3]*n[3]) % p)
def inv(m, p): return (m[3], (-m[1]) % p, (-m[2]) % p, m[0])
def ev(w, A, B, p):
    g = {'x': A, 'X': inv(A, p), 'y': B, 'Y': inv(B, p)}; r = (1, 0, 0, 1)
    for ch in w: r = mul(r, g[ch], p)
    return r
def build(a, b, c, p):
    sq = {}
    for r in range(p): sq.setdefault(r * r % p, r)
    for cc in range(1, p):
        bb = (b + cc * a) % p; disc = (bb * bb - 4 * (1 + cc * cc + cc * c)) % p
        if disc not in sq: continue
        u = (bb + sq[disc]) * pow(2, p - 2, p) % p; b11 = (b - u) % p
        b12 = (b11 * u - 1) * pow(cc, p - 2, p) % p
        return (0, p - 1, 1, a), (b11, b12, cc, u)
    return None
def brute(p):
    pts = set()
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if (a*a + b*b + c*c - a*b*c - 4) % p == 0: continue
                AB = build(a, b, c, p)
                if AB is None: print('  unrealised irreducible triple', p, a, b, c); continue
                M = ev(W, AB[0], AB[1], p)
                if M == (1, 0, 0, 1): pts.add((1, a, b, c))
                elif M == (p - 1, 0, 0, p - 1): pts.add((-1, a, b, c))
    return pts
def predicted(p):
    pts = set(); i27 = pow(27, p - 2, p)
    for c in range(p):
        for eps in (1, -1):
            comps = []
            if (c*c - c - 1) % p == 0: comps.append(eps * c % p)            # b = c (eps +1) / b = -c (eps -1)
            if (c*c + c - 1) % p == 0: comps.append(-eps * c % p)
            if (25*c**4 - 117*c*c + 81) % p == 0: comps.append(eps * (25*c*c - 45) * i27 % p)
            for b in comps:
                a = (b * c - eps * c) % p
                pts.add((eps, a, b, c))
    return pts
for p in [int(v) for v in sys.argv[1:]]:
    B, P = brute(p), predicted(p)
    ax = sorted(set((a * a) % p for _, a, _, _ in B))
    print(f'p {p}: brute-force irreducible points {len(B)}, predicted {len(P)}, equal {B == P}; tr x^2 values {ax} (1 and 3 mod p: {1 % p}, {3 % p})')
