#!/usr/bin/env python3
"""Round 40, track en: seed lines of the E(n) closures for any n >= 9 (research/round-40-en.md, section 2).

r25orb (experiments/round25_c4_orbit.cpp) has a 58-letter key limit, so the seeds of experiments/round37_census_ebridge.sh
(orbits of canonical length <= base + 12, base = 2n + 17) exist only for n <= 13.  For n = 9..13 they are 5 orbits: the base pair
(W', t_n) with W' = xxxyxxxyXYXXXYXy and t_n = x y^n x Y^(n-1) (the canonical frame of E(n), both torus) and four pairs (W', s)
with s of length 2n + 13.  This script writes the same 10 lines for any n by the affine rule on the long y-runs (y-runs of
length a*m + b, -m/2 < b <= m/2, of the n = 13 seeds become a*n + b), and CHECKS for every line that s is obtained from the base
pair by one frozen move s = cyc(rot_i(t_n) rot_j(W'^{+-1})) (an AC move with W' fixed), so every seed is a state of E(n) with the
frame of the base pair.  With --compare FILE it also compares with an r25orb seed file (validation for n <= 13).
usage: python3 -B round40_en_seeds.py n OUT [--compare FILE]
"""
import sys

SEEDS13 = """xxxyxxxyXYXXXYXy,xyyyyyyyyyyyyyxYYYYYYYYYYYY 0,1,1,0
xyyyyyyyyyyyyyxYYYYYYYYYYYY,xxxyxxxyXYXXXYXy 0,1,1,0
xxxyxxxyXYXXXYXy,xxxyxxxyXyyyyyyyyyyyyxYYYYYYYYYYYYXXYXy 0,1,1,0
xxxyxxxyXyyyyyyyyyyyyxYYYYYYYYYYYYXXYXy,xxxyxxxyXYXXXYXy 0,1,1,0
xxxyxxxyXYXXXYXy,xxxyxxxyXYXXXyyyyyyyyyyyyxYYYYYYYYYYY 0,1,1,0
xxxyxxxyXYXXXyyyyyyyyyyyyxYYYYYYYYYYY,xxxyxxxyXYXXXYXy 0,1,1,0
xxxyxxxyXYXXXYXy,xxxyxxyyyyyyyyyyyyXYYYYYYYYYYYYXYXXXYXy 0,1,1,0
xxxyxxyyyyyyyyyyyyXYYYYYYYYYYYYXYXXXYXy,xxxyxxxyXYXXXYXy 0,1,1,0
xxxyxxxyXYXXXYXy,xxxyxYXXXyyyyyyyyyyyyxYYYYYYYYYYYYXXYxy 0,1,1,0
xxxyxYXXXyyyyyyyyyyyyxYYYYYYYYYYYYXXYxy,xxxyxxxyXYXXXYXy 0,1,1,0"""
WP = 'xxxyxxxyXYXXXYXy'
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def runs(w):
    out, i = [], 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        out.append((w[i], j - i))
        i = j
    return out


def shift_y(w, m, n):
    out = []
    for ch, L in runs(w):
        if ch in 'yY':
            a, b = divmod(L, m)
            if b > m // 2:
                a, b = a + 1, b - m
            L = a * n + b
        out.append(ch * L)
    return ''.join(out)


def inverse(w):
    return ''.join(INV[c] for c in reversed(w))


def freduce(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cycred(w):
    w = freduce(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def canon(w):
    rots = [w[i:] + w[:i] for i in range(len(w))]
    wi = inverse(w)
    rots += [wi[i:] + wi[:i] for i in range(len(wi))]
    return min(rots)


def one_move(t, W, s):
    cs = canon(s)
    for V in (W, inverse(W)):
        for i in range(len(t)):
            for j in range(len(V)):
                u = cycred(t[i:] + t[:i] + V[j:] + V[:j])
                if len(u) == len(s) and canon(u) == cs:
                    return (i, j, V == W)
    return None


def main():
    n, out = int(sys.argv[1]), sys.argv[2]
    tn = 'x' + 'y' * n + 'x' + 'Y' * (n - 1)
    lines = []
    for ln in SEEDS13.split('\n'):
        pair, fr = ln.split()
        r, s = pair.split(',')
        lines.append('%s,%s %s' % (shift_y(r, 13, n), shift_y(s, 13, n), fr))
    ok = True
    for ln in lines:
        pair, fr = ln.split()
        r, s = pair.split(',')
        a, b = (r, s) if r == WP else (s, r)
        if a != WP:
            ok = False
            print('no W\' in', ln)
            continue
        if canon(b) == canon(tn):
            continue
        mv = one_move(tn, WP, b)
        print('n=%d seed %s: one frozen move from (W\', t_n): %s' % (n, b, mv))
        ok = ok and mv is not None
    open(out, 'w').write('\n'.join(lines) + '\n')
    if '--compare' in sys.argv:
        f = sys.argv[sys.argv.index('--compare') + 1]
        other = [l.strip() for l in open(f) if l.strip()]
        print('compare with %s: identical = %s' % (f, other == lines))
        ok = ok and other == lines
    print('ALL OK' if ok else 'FAIL')


if __name__ == '__main__':
    main()
