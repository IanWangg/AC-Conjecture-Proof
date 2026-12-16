#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §4.1): second check that G_W has no absolutely irreducible SL(2)-representation with
W -> +-I, by brute force over F_p (independent of Singular): every trace triple (a, b, c) in F_p^3 with
kappa = a^2 + b^2 + c^2 - abc - 4 != 0 is realised by an explicit pair (A, B) (the construction of round54_en_fpcount.py), and the
script counts the triples with W(A, B) = +I and = -I.  Singular (round54_en_charvar.py) found J_{+1} = J_{-1} = (1) for
W = x^10 y X^9 y x y^3 x y^3 x Y X Y^3 X Y, i.e. no irreducible character over C; then the count is 0 for all but finitely
many p.
usage: round54_en_fpempty.py W p1 p2 ..."""
import sys
def mul(m, n, p): return ((m[0]*n[0]+m[1]*n[2]) % p, (m[0]*n[1]+m[1]*n[3]) % p, (m[2]*n[0]+m[3]*n[2]) % p, (m[2]*n[1]+m[3]*n[3]) % p)
def inv(m, p): return (m[3], (-m[1]) % p, (-m[2]) % p, m[0])
def ev(w, A, B, p):
    g = {'x': A, 'X': inv(A, p), 'y': B, 'Y': inv(B, p)}; r = (1, 0, 0, 1)
    for ch in w: r = mul(r, g[ch], p)
    return r
def build(a, b, c, p):
    """A = [[0, -1], [1, a]] and B in SL(2, p) with tr B = b, tr AB = c (lower-left entry cc != 0), or None."""
    sq = {}
    for r in range(p): sq.setdefault(r * r % p, r)
    for cc in range(1, p):
        bb = (b + cc * a) % p; disc = (bb * bb - 4 * (1 + cc * cc + cc * c)) % p
        if disc not in sq: continue
        u = (bb + sq[disc]) * pow(2, p - 2, p) % p; b11 = (b - u) % p
        b12 = (b11 * u - 1) * pow(cc, p - 2, p) % p
        return (0, p - 1, 1, a), (b11, b12, cc, u)
    return None
W = sys.argv[1]
for p in map(int, sys.argv[2:]):
    np_ = nm = 0; unreal = 0
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if (a*a + b*b + c*c - a*b*c - 4) % p == 0: continue
                AB = build(a, b, c, p)
                if AB is None: unreal += 1; continue
                M = ev(W, AB[0], AB[1], p)
                if M == (1, 0, 0, 1): np_ += 1
                elif M == (p - 1, 0, 0, p - 1): nm += 1
    print('p', p, 'irreducible triples with W = +I:', np_, ' W = -I:', nm, ' unrealised:', unreal, flush=True)
