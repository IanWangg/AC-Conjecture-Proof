#!/usr/bin/env python3
"""Round 27, track twisted: exploring Gamma = mu(Stab(pibar)) (report section 4).

Stab(pibar) = { sigma in Aut F2 : sigma(x) = x, sigma(y) = y modulo K = <<x^P, y^Q>> }, Gamma = its image in GL2(Z).
Every M in Gamma satisfies the congruences M e1 = (1,0), M e2 = (0,1) mod (P,Q) (rows mod P, Q).  For each such
M with max |entry| <= N this script decides whether M lies in Gamma:
    take any automorphism s0 with mu(s0) = M (Euclid / Nielsen construction); M in Gamma iff the pair
    (s0(x), s0(y)) is SIMULTANEOUSLY conjugate to (x, y) in Gbar = Z/P * Z/Q
(automorphisms with matrix M form s0.Inn(F2), and an automorphism of Gbar fixing x and y up to one common conjugation
is inner).  It also enumerates Gamma0 = <A, B> (A = [[1,P],[0,1]], B = [[1,0],[Q,1]]), extended by the sign changes
eps_x = diag(-1,1) (in Gamma iff P = 2) and eps_y = diag(1,-1) (iff Q = 2), inside the same ball, and compares.

usage: python3 -B experiments/round27_twisted_gamma.py P Q N
"""
import sys
from math import gcd

def egcd(a, b):
    if b == 0: return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

# ---------------------------------------------------------------- free group words
def fred(w):
    s = []
    for c in w:
        if s and s[-1] == c.swapcase(): s.pop()
        else: s.append(c)
    return ''.join(s)
def winv(w): return ''.join(c.swapcase() for c in reversed(w))
def subst(w, img):
    out = []
    for c in w:
        if c == 'x': out.append(img['x'])
        elif c == 'X': out.append(winv(img['x']))
        elif c == 'y': out.append(img['y'])
        else: out.append(winv(img['y']))
    return fred(''.join(out))
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

def basis(a, b):
    """(p, q) basis with ab(p) = (a, b), gcd(a,b) = 1 (any signs)"""
    if a < 0 or (a == 0 and b < 0):
        p, q = basis(-a, -b); return winv(p), q
    if (a, b) == (1, 0): return 'x', 'y'
    if (a, b) == (0, 1): return 'y', 'x'
    if b < 0:
        p, q = basis(a, -b); sw = {'x': 'x', 'y': 'Y'}
        return subst(p, sw), subst(q, sw)
    if a >= b: p, q = basis(a - b, b); img = {'x': 'x', 'y': 'yx'}
    else: p, q = basis(a, b - a); img = {'x': 'yx', 'y': 'y'}
    return subst(p, img), subst(q, img)

def aut_with_matrix(M):
    """words (p, q') with ab(p) = M e1, ab(q') = M e2 and (p, q') a basis"""
    (a, b), (c, d) = M
    p, q = basis(a, c)
    q1, q2 = ab(q)
    det_pq = a * q2 - c * q1                      # +-1
    # want ab(q') = (b, d) = s*u + e*ab(q) with e = det(M)/det_pq
    e = (a * d - b * c) * det_pq
    rb, rd = b - e * q1, d - e * q2               # = s * (a, c)
    s = rb // a if a != 0 else rd // c
    assert (s * a, s * c) == (rb, rd)
    qq = q if e == 1 else winv(q)
    pw = p * abs(s) if s >= 0 else winv(p) * abs(s)
    qp = fred(pw + qq)
    assert ab(p) == (a, c) and ab(qp) == (b, d)
    return p, qp

# ---------------------------------------------------------------- Gbar = Z/P * Z/Q normal forms
P = Q = 0
def md(g, e): m = P if g == 0 else Q; return e % m
def app(nf, g, e):
    e = md(g, e)
    if e == 0: return
    if nf and nf[-1][0] == g:
        e2 = md(g, nf[-1][1] + e)
        if e2 == 0: nf.pop()
        else: nf[-1] = (g, e2)
    else: nf.append((g, e))
def nf_word(w):
    nf = []
    for c in w:
        if c == 'x': app(nf, 0, 1)
        elif c == 'X': app(nf, 0, -1)
        elif c == 'y': app(nf, 1, 1)
        else: app(nf, 1, -1)
    return nf
def nf_mul(*fs):
    r = []
    for f in fs:
        for (g, e) in f: app(r, g, e)
    return r
def nf_inv(f): return [(g, md(g, -e)) for (g, e) in reversed(f)]

def simul_conj_to_xy(pw, qw):
    """is there g in Gbar with g pbar g^-1 = xbar and g qbar g^-1 = ybar ?"""
    pb, qb = nf_word(pw), nf_word(qw)
    # pbar = h x h^-1 with h reduced: pbar must be h (x,1) h^-1 as a reduced word
    n = len(pb)
    if n % 2 == 0: return False
    k = n // 2
    if pb[k] != (0, 1): return False
    h = pb[:k]
    if nf_mul(h, [(0, 1)], nf_inv(h)) != pb: return False
    for j in range(P):
        g = nf_mul([(0, j)], nf_inv(h))
        if nf_mul(g, qb, nf_inv(g)) == [(1, 1)]: return True
    return False

def mmul(A, B):
    return ((A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]),
            (A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]))

def main():
    global P, Q
    P, Q, N = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    # candidates: congruence matrices in the ball
    cands = []
    for a in range(-N, N + 1):
        if (a - 1) % P: continue
        for c in range(-N, N + 1):
            if c % Q or gcd(a, c) != 1: continue
            for det in (1, -1):
                g, s, t = egcd(a, -c)          # a*s + (-c)*t = 1  ->  a*d - c*b = 1 with d = s, b = t
                d0, b0 = s * det, t * det
                # general solution (b, d) = (b0 + k a, d0 + k c)
                for k in range(-4 * N - 4, 4 * N + 5):
                    b, d = b0 + k * a, d0 + k * c
                    if abs(b) > N or abs(d) > N: continue
                    if b % P or (d - 1) % Q: continue
                    cands.append(((a, b), (c, d)))
    cands = sorted(set(cands))
    ingam = [M for M in cands if simul_conj_to_xy(*aut_with_matrix(M))]
    # Gamma0' inside the ball (BFS with a margin)
    gens = [((1, P), (0, 1)), ((1, -P), (0, 1)), ((1, 0), (Q, 1)), ((1, 0), (-Q, 1))]
    if P == 2: gens.append(((-1, 0), (0, 1)))
    if Q == 2: gens.append(((1, 0), (0, -1)))
    Nb = 3 * N
    seen = {((1, 0), (0, 1))}; frontier = [((1, 0), (0, 1))]
    while frontier:
        nxt = []
        for M in frontier:
            for G in gens:
                R = mmul(M, G)
                if max(abs(v) for row in R for v in row) <= Nb and R not in seen:
                    seen.add(R); nxt.append(R)
        frontier = nxt
    g0 = {M for M in seen if max(abs(v) for row in M for v in row) <= N}
    sg = set(ingam)
    print(f'# P={P} Q={Q} N={N}: congruence candidates {len(cands)}, in Gamma {len(sg)}, in Gamma0-extended {len(g0)}')
    print(f'#   Gamma0-extended subset of Gamma: {g0 <= sg};  Gamma minus Gamma0-extended: {len(sg - g0)}')
    for M in sorted(sg - g0)[:20]:
        tr = M[0][0] + M[1][1]; det = M[0][0]*M[1][1] - M[0][1]*M[1][0]
        print(f'  EXTRA {M} det {det} trace {tr}')

if __name__ == '__main__':
    main()
