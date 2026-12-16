#!/usr/bin/env python3
"""Round 51 (track thick): non-triviality certificates through triangle groups for four D_FAIL orbits that resisted
the PSL(2, p <= 211) search (research/round-51-thick.md section 2.4).  Written for this round.

For each orbit the presentation was reduced by hand (Tietze moves; derivation in the report) to a torus-knot group
<w, a | w^2 = a^n> (the group of one of the knots K_k of the diagram) plus one more relator, whose image in
Z/2 * Z/n is a power (P C)^k of the product of the two cone generators.  So the group maps onto the triangle group
(2, n, k), which maps onto PSL(2, q) whenever F_q contains the eigenvalues needed (2n | q - 1 or q + 1, 2k | q - 1 or
q + 1).  The script searches C = companion matrix of a trace t with C of order n in PSL(2,q) and P = [[a, b], [c, -a]]
(trace 0, det 1: order 2 in PSL) with P C of order k (eigenvalues in F_q or F_q^2), writes the images of x, y, z given below as words in P, C,
checks in SL(2, q) that every relator maps to +-I and that the images are not all +-I, and prints the permutation
action on the projective line in the format of round48_thick_pslq (right action [u:v] -> [u:v] M, point i <-> [i-1:1],
point q+1 <-> [1:0]): "key<TAB>QUOT PSL(2,q) IMG P_x ; P_y ; P_z".  These are re-checked by round48_thick_permcheck.py.

  t13 (xYYZyZ, x^6 y, y z^4 y Z y z^5 y Z): (2, 11, 19), q = 419: z -> C, y -> P C, x -> (P C)^3
  t1  (xY^6, xxZZXZZy, xzzxZ^9):            (2, 11, 19), q = 419: x -> P C, y -> (C^-1 P)^3, z -> C^5
  t14 (xYYZyZ, y z^6 y Z, x^6 Y x^5 Y):      (2, 7, 31),  q = 433: z -> C, y -> P C, x -> (P C)^3
  t12 (xYYZZxz, x^6 ZXZ, y^11 z):            (2, 31, 7),  q = 433: x -> P C, y -> C^17, z -> C^-1
Usage: python3 -I -B round51_thick_triangle.py > OUT.txt
"""
import sys

CASES = [
    ('xYYZyZ,xxxxxxy,yzzzzyZyzzzzzyZ', 419, 11, 19, {'z': 'C', 'y': 'PC', 'x': 'PCPCPC'}),
    ('xYYYYYY,xxZZXZZy,xzzxZZZZZZZZZ', 419, 11, 19, {'x': 'PC', 'y': 'cPcPcP', 'z': 'CCCCC'}),
    ('xYYZyZ,yzzzzzzyZ,xxxxxxYxxxxxY', 433, 7, 31, {'z': 'C', 'y': 'PC', 'x': 'PCPCPC'}),
    ('xYYZZxz,xxxxxxZXZ,yyyyyyyyyyyz', 433, 31, 7, {'x': 'PC', 'y': 'C' * 17, 'z': 'c'}),
]


def mul(a, b, q):
    return ((a[0] * b[0] + a[1] * b[2]) % q, (a[0] * b[1] + a[1] * b[3]) % q,
            (a[2] * b[0] + a[3] * b[2]) % q, (a[2] * b[1] + a[3] * b[3]) % q)


def inv(a, q):
    return (a[3], (-a[1]) % q, (-a[2]) % q, a[0])


def pm_i(a, q):
    return a[1] == 0 and a[2] == 0 and a[0] == a[3] and a[0] in (1, q - 1)


def order_pm(a, q, cap):
    m = a
    for k in range(1, cap + 1):
        if pm_i(m, q):
            return k
        m = mul(m, a, q)
    return None


def elem_of_order(q, n):
    """an element of F_q^* of multiplicative order n (n | q - 1), else None"""
    for g in range(2, q):
        if pow(g, n, q) == 1 and all(pow(g, n // r, q) != 1 for r in range(2, n + 1) if n % r == 0 and all(r % s for s in range(2, r))):
            return g
    return None


def word(w, P, C, q):
    Ci, Pi = inv(C, q), inv(P, q)
    m = (1, 0, 0, 1)
    for ch in w:
        m = mul(m, {'P': P, 'C': C, 'c': Ci, 'p': Pi}[ch], q)
    return m


def perm(m, q):
    n = q + 1
    img = []
    for i in range(1, n + 1):
        u, v = (i - 1, 1) if i <= q else (1, 0)
        nu, nv = (u * m[0] + v * m[2]) % q, (u * m[1] + v * m[3]) % q
        img.append(nu * pow(nv, q - 2, q) % q + 1 if nv else q + 1)
    seen, cyc = [False] * (n + 1), []
    for i in range(1, n + 1):
        if not seen[i] and img[i - 1] != i:
            c, j = [], i
            while not seen[j]:
                seen[j] = True
                c.append(j)
                j = img[j - 1]
            cyc.append('(' + ','.join(map(str, c)) + ')')
    return ''.join(cyc) if cyc else '()'


def search(key, q, n, k, img):
    """C = companion matrix of trace t with order n in PSL(2,q); P = [[a, b], [c, -a]] (trace 0, det 1, order 2 in
    PSL) with tr(P C) in the set of traces of elements of order k; works whether the eigenvalues lie in F_q or F_q^2."""
    comp = lambda t: (0, q - 1, 1, t)
    tr_n = [t for t in range(q) if order_pm(comp(t), q, n) == n]
    tr_k = set(t for t in range(q) if order_pm(comp(t), q, k) == k)
    for t in tr_n:
        C = comp(t)
        for a in range(q):
            for b in range(1, q):
                c = ((-1 - a * a) * pow(b, q - 2, q)) % q
                if (b - c - a * t) % q not in tr_k:
                    continue
                P = (a, b, c, (-a) % q)
                ims = {g: word(img[g], P, C, q) for g in 'xyz'}
                ok = True
                for r in key.split(','):
                    m = (1, 0, 0, 1)
                    for ch in r:
                        m = mul(m, ims[ch] if ch.islower() else inv(ims[ch.lower()], q), q)
                    ok &= pm_i(m, q)
                if ok and not all(pm_i(ims[g], q) for g in 'xyz'):
                    return P, C, ims, order_pm(P, q, 4), order_pm(C, q, 4 * n), order_pm(mul(P, C, q), q, 4 * k)
    return None


def main():
    for key, q, n, k, img in CASES:
        found = search(key, q, n, k, img)
        if not found:
            print(key + '\tNONE')
            print('# %s: no triangle-group image found in PSL(2,%d)' % (key, q), file=sys.stderr)
            continue
        P, C, ims, oP, oC, oPC = found
        print('# %s: PSL(2,%d), orders in PSL: P %s, C %s, P*C %s' % (key, q, oP, oC, oPC), file=sys.stderr)
        print(key + '\tQUOT PSL(2,%d) IMG ' % q + ' ; '.join(perm(ims[g], q) for g in 'xyz'))


if __name__ == '__main__':
    main()
