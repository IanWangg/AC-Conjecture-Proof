#!/usr/bin/env python3
"""Round 36, track peak: independent Whitehead toolkit for rank 2 (written from scratch; no code shared with
round35_closure_open.cpp).  Words are strings over x, X, y, Y (capital = inverse).  Matrix convention as in Rounds 24-35:
mu(sigma) has columns ab(sigma(x)), ab(sigma(y)); mu(sigma o tau) = mu(sigma) mu(tau).

Functions
  red(w), cred(w)            free / cyclic reduction
  ccanon(w)                  least rotation of w and of w^-1 (cyclic word up to inversion)
  apply(phi, w)              phi = (img_x, img_y) strings
  WH                         the 7 generators used for cyclic words: x->xy, x->xY, y->yx, y->yX, swap, x->X, y->Y
  wmin(w)                    greedy Whitehead reduction -> (minimal word, automorphism, matrix)
  level(w)                   Whitehead level set of a minimal word, with a matrix for each member (BFS tree)
  stab(w)                    mu(Stab w) (tau(w) ~ w^{+-1}) as a set of matrices (full group, not mod +-I); None if > 200
  pairmin(r, s)              Gersten minimisation of |sigma r| + |sigma s| (greedy, exact by Gersten's peak reduction)
"""
import sys
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}

def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]: out.pop()
        else: out.append(c)
    return ''.join(out)

def cred(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == INV[w[j - 1]]: i += 1; j -= 1
    return w[i:j]

def inv(w): return ''.join(INV[c] for c in reversed(w))

def minrot(w):
    if not w: return w
    return min(w[i:] + w[:i] for i in range(len(w)))

def ccanon(w):
    w = cred(w)
    return min(minrot(w), minrot(inv(w)))

def apply(phi, w):
    ix, iy = phi
    m = {'x': ix, 'X': inv(ix), 'y': iy, 'Y': inv(iy)}
    return red(''.join(m[c] for c in w))

def compose(phi, psi):
    """phi o psi (first psi, then phi)"""
    return (apply(phi, psi[0]), apply(phi, psi[1]))

def ab(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

def mat(phi):
    a, c = ab(phi[0]); b, d = ab(phi[1])
    return (a, b, c, d)

def mmul(p, q):
    a, b, c, d = p; e, f, g, h = q
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)

def minv(m):
    a, b, c, d = m; e = a * d - b * c
    return (e * d, -e * b, -e * c, e * a)

def pnorm(m):
    for v in m:
        if v != 0:
            return m if v > 0 else tuple(-t for t in m)
    return m

ID = ('x', 'y')
WH = [('xy', 'y'), ('xY', 'y'), ('x', 'yx'), ('x', 'yX'), ('y', 'x'), ('X', 'y'), ('x', 'Y')]
WHM = [mat(g) for g in WH]

def wmin(w):
    """greedy reduction with the 4 elementary maps; returns (word, automorphism phi with phi(w) ~ word)"""
    w = cred(w); phi = ID
    while True:
        best = None
        for g in WH[:4]:
            o = cred(apply(g, w))
            if len(o) < len(w) and (best is None or len(o) < len(best[0])): best = (o, g)
        if best is None: return w, phi
        w = best[0]; phi = compose(best[1], phi)

def level(w0, cap=100000):
    """w0 Whitehead-minimal.  Returns dict canon -> (word, matrix M with M = mu(path) : w0 -> word), and the edge list"""
    n = len(cred(w0))
    start = cred(w0)
    seen = {ccanon(start): (start, (1, 0, 0, 1))}
    order = [ccanon(start)]
    edges = []
    i = 0
    while i < len(order):
        key = order[i]; i += 1
        u, M = seen[key]
        for gi, g in enumerate(WH):
            o = cred(apply(g, u))
            if len(o) != n: continue
            k = ccanon(o)
            M2 = mmul(WHM[gi], M)
            if k in seen: edges.append((key, gi, k, M2))
            else:
                seen[k] = (o, M2); order.append(k)
                if len(order) > cap: return None, None
    return seen, edges

def gen_group(gens, cap=200):
    G = {(1, 0, 0, 1)}
    frontier = [(1, 0, 0, 1)]
    while frontier:
        nf = []
        for g in frontier:
            for h in gens:
                p = mmul(h, g)
                if p not in G:
                    G.add(p); nf.append(p)
                    if len(G) > cap: return None
        frontier = nf
    return G

def stab(w0):
    """mu(Stab(w0)) for a Whitehead-minimal cyclic word w0 (tau(w0) ~ w0^{+-1}); None if larger than 200 elements"""
    seen, edges = level(w0)
    if seen is None: return None
    gens = set()
    for (ku, gi, kv, M2) in edges:
        Mv = seen[kv][1]
        gens.add(mmul(minv(Mv), M2))   # path: w0 -> u -> (g) v, then back along the tree path of v
    gens.discard((1, 0, 0, 1))
    return gen_group(list(gens))

def pairmin(r, s):
    """min over Aut F2 of |sigma r| + |sigma s| (cyclic lengths), by greedy descent (Gersten peak reduction)."""
    r = cred(r); s = cred(s)
    while True:
        best = None
        for g in WH[:4]:
            r2 = cred(apply(g, r)); s2 = cred(apply(g, s))
            if len(r2) + len(s2) < len(r) + len(s) and (best is None or len(r2) + len(s2) < best[0]):
                best = (len(r2) + len(s2), r2, s2)
        if best is None: return len(r) + len(s), r, s
        _, r, s = best

if __name__ == '__main__':
    for w in sys.argv[1:]:
        m, phi = wmin(w)
        S = stab(m)
        print(w, 'WL', len(m), 'min', m, 'phi', phi, '|Stab|', None if S is None else len(S), sorted(S) if S and len(S) <= 24 else '')
