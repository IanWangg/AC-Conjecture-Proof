#!/usr/bin/env python3
"""round55_thick_x4cert.py -- Round 55, track thick.  Written for this round (research/round-55-thick.md, 2.3).

PSL(2,p) permutation certificates for the two m = 32 D_FAIL orbits with relator x^4YXY, built from the exact
PSL(2,C) characters found by experiments/round55_thick_x4char.g: tr x = c (c^2+c-1 = 0), tr xy = 0, tr y = t0 with
t0 a root of PSI(t) = minimal polynomial of 2cos(2 pi/47) (the gcd printed by round55_thick_x4char.g), and
z = ZWORD(x, y).  Normal form X = [[c,1],[-1,0]], Y = [[0,-s],[1/s,t0]], s^2 = -1, over F_p with p = 1 mod 4,
p = +-1 mod 5, p = +-1 mod 47 (p = 281 is the least such prime).  The script checks every relator is +-I as a
matrix over F_p, then prints the action on the p+1 points of P^1(F_p) (right action v -> vM on row vectors) in
the QUOT format of experiments/round55_thick_collect.py.

Usage: python3 -I -B round55_thick_x4cert.py [P]      (default P = 281)
"""
import math
import sys

KEYS = ["xxxxYXY,xYYxZZZZZy,xYYYxzzzzzzzzzy", "xxxxYXY,xYYxZZZZZy,xyxYYYxzzzzyxYY"]
ZWORD = "yxYYxyxYYxyxYYYx"
# PSI(t) = t^23 + t^22 - 22 t^21 - ... (coefficients from round55_thick_x4char.g, highest degree first)
PSI = [1, 1, -22, -21, 210, 190, -1140, -969, 3876, 3060, -8568, -6188, 12376, 8008, -11440, -6435, 6435, 3003,
       -2002, -715, 286, 66, -12, -1]


def peval(co, t, p=None):
    v = 0
    for a in co:
        v = v * t + a
        if p:
            v %= p
    return v


def mul(A, B, p):
    return [[(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p],
            [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p]]


def adj(A, p):
    return [[A[1][1] % p, -A[0][1] % p], [-A[1][0] % p, A[0][0] % p]]


def ev(w, M, p):
    P = [[1, 0], [0, 1]]
    for ch in w:
        P = mul(P, M[ch], p)
    return P


def cycles(perm):
    seen, out = set(), []
    for i in range(len(perm)):
        if i in seen or perm[i] == i:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j + 1)
            j = perm[j]
        out.append('(' + ','.join(map(str, c)) + ')')
    return ''.join(out) or '()'


def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 281
    # sanity: PSI is the minimal polynomial of 2cos(2 pi k/47)
    assert max(abs(peval(PSI, 2 * math.cos(2 * math.pi * k / 47))) for k in range(1, 24)) < 1e-6
    cs = [c for c in range(p) if (c * c + c - 1) % p == 0]
    ss = [s for s in range(p) if (s * s + 1) % p == 0]
    ts = [t for t in range(p) if peval(PSI, t, p) == 0]
    print('# p %d roots: c %s s %s t0 (%d) %s' % (p, cs, ss, len(ts), ts[:4]), file=sys.stderr)
    c, s = cs[0], ss[0]
    si = pow(s, p - 2, p)
    for key in KEYS:
        done = False
        for t0 in ts:
            X = [[c, 1], [p - 1, 0]]
            Y = [[0, -s % p], [si, t0]]
            M = {'x': X, 'X': adj(X, p), 'y': Y, 'Y': adj(Y, p)}
            Z = ev(ZWORD, M, p)
            M['z'], M['Z'] = Z, adj(Z, p)
            res = []
            for r in key.split(','):
                R = ev(r, M, p)
                res.append(R in ([[1, 0], [0, 1]], [[p - 1, 0], [0, p - 1]]))
            if not all(res):
                continue
            # points of P^1(F_p): (1, a) -> index a, (0, 1) -> index p
            def act(A):
                img = []
                for i in range(p + 1):
                    v = (1, i) if i < p else (0, 1)
                    w0 = (v[0] * A[0][0] + v[1] * A[1][0]) % p
                    w1 = (v[0] * A[0][1] + v[1] * A[1][1]) % p
                    img.append((w1 * pow(w0, p - 2, p)) % p if w0 else p)
                return img
            P = [act(M[g]) for g in 'xyz']
            print('%s\tQUOT PSL(2,%d) (exact PSL(2,C) character, tr x^2+tr x-1=0, tr xy=0, tr y=%d root of '
                  'PSI_47) IMG %s ; %s ; %s' % (key, p, t0, cycles(P[0]), cycles(P[1]), cycles(P[2])))
            done = True
            break
        if not done:
            print('%s\tNONE PSL(2,%d)' % (key, p))


if __name__ == '__main__':
    main()
