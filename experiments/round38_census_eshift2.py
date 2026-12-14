#!/usr/bin/env python3
"""Round 38, track census: an explicit n-shift map for the exact open closures of E(n).

Rule sigma_n ("affine run rule"): write every maximal run length L of a word (letters x, X, y, Y)
uniquely as L = a*n + b with -n/2 < b <= n/2 (a = round(L/n)), and replace it by a*(n+1) + b.
So runs of bounded length (|L| < n/2) are unchanged, runs of length n+b gain one letter, runs of
length 2n+b gain two letters.  The round-37 rule (lengthen every run of length >= n - slack by one)
is the special case a in {0,1} with a fixed threshold; it misses runs of length n-4 and 2n-1.

Classes are compared through the Aut(F2)-canonical form of round37_census_eshift.autcanon.
Input files: the frozen-class lists "word WL depth nodes" written by the round-37 closure runs
(experiments/round37_census_open.cpp; see results/round37_census_bridges.txt for the commands).

Variant MODE = x: only runs of the letters x, X are transformed; y- and Y-runs are kept (the class
representatives in the input files are Aut(F2)-canonical words, which put the long runs on x).

Usage: python3 -B round38_census_eshift2.py DIR n0 n1 [MODE]   (MODE = all | x, default x;
       compares E(n) with E(n+1) for n0 <= n < n1)
"""
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round37_census_eshift import autcanon  # noqa: E402


def runs(w):
    out, i = [], 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        out.append((w[i], j - i))
        i = j
    return out


MODE = 'x'


def sigma(w, n):
    """Affine run rule; returns (shifted word, ambiguous flag, sum of the n-coefficients a)."""
    out, amb, asum = [], False, 0
    for ch, L in runs(w):
        if MODE == 'x' and ch in 'yY':
            out.append(ch * L)
            continue
        a, b = divmod(L, n)
        if b > n // 2:
            a, b = a + 1, b - n
        if 2 * abs(b) == n:
            amb = True
        asum += a
        out.append(ch * (a * (n + 1) + b))
    return ''.join(out), amb, asum


def load(path):
    rows = []
    for ln in open(path):
        p = ln.split()
        if len(p) >= 3:
            rows.append((p[0], int(p[1]), int(p[2])))
    return rows


def compare(d, n):
    A = load('%s/en%d_open.cls' % (d, n))
    B = load('%s/en%d_open.cls' % (d, n + 1))
    canB = {}
    for w, wl, dep in B:
        canB.setdefault(autcanon(w), []).append((w, wl, dep))
    dupB = sum(1 for v in canB.values() if len(v) > 1)
    img = Counter()
    miss, amb, dwl, ddep, acoef = [], 0, Counter(), Counter(), Counter()
    wordsB = set(w for w, wl, dep in B)
    literal = 0
    xab, ylen = Counter(), Counter()
    for w, wl, dep in A:
        for ch, L in runs(w):
            if ch in 'yY':
                ylen[L] += 1
            else:
                a = (L + n // 2) // n if 2 * (L % n) != n else L // n
                xab[(a, L - a * n)] += 1
        s, am, asum = sigma(w, n)
        literal += s in wordsB
        amb += am
        acoef[asum] += 1
        c = autcanon(s)
        if c in canB:
            img[c] += 1
            w2, wl2, dep2 = canB[c][0]
            dwl[wl2 - wl] += 1
            ddep[dep2 - dep] += 1
        else:
            miss.append((wl, dep, w))
    notimg = [v[0] for k, v in canB.items() if k not in img]
    noninj = sum(1 for k, c in img.items() if c > 1)
    print('E(%d) -> E(%d): |A| = %d, |B| = %d (classes: %d), matched %d, unmatched A %d, '
          'B not in image %d, non-injective images %d, duplicate canonical forms in B %d, ambiguous runs %d'
          % (n, n + 1, len(A), len(B), len(canB), sum(img.values()), len(miss), len(notimg), noninj, dupB, amb))
    print('   WL(image) - WL: %s;  depth(image) - depth: %s;  sum of n-coefficients a: %s'
          % (dict(dwl), dict(ddep), dict(acoef)))
    print('   images equal to the listed representative word of E(%d) (no canonicalisation needed): %d'
          % (n + 1, literal))
    print('   x-runs (a, b) with L = a*n + b: %s' % sorted(xab.items()))
    print('   y-run lengths: %s' % sorted(ylen.items()))
    for x in sorted(miss)[:20]:
        print('   unmatched in E(%d): %s' % (n, x))
    for x in sorted(notimg, key=lambda t: (t[1], t[2], t[0]))[:20]:
        print('   not in image in E(%d): %s' % (n + 1, x))
    return len(miss) == 0 and len(notimg) == 0 and noninj == 0 and amb == 0


def load_sig(path):
    """Component records 'C idx w1 w2 size S full F coset c dcoset2 d node k' of the round-37 .sig files."""
    res = {}
    for ln in open(path):
        p = ln.split()
        if p and p[0] == 'C':
            res[(p[2], p[3])] = (p[p.index('coset') + 1], int(p[p.index('size') + 1]))
    return res


def compare_sig(d, n):
    """Map every component record (relator pair, frame D-coset, component size) of E(n) by sigma_n and look it
    up literally among the records of E(n+1)."""
    import os
    fa, fb = '%s/en%d_open.sig' % (d, n), '%s/en%d_open.sig' % (d, n + 1)
    if not (os.path.exists(fa) and os.path.exists(fb)):
        return
    A, B = load_sig(fa), load_sig(fb)
    same, other, miss = 0, 0, []
    for (w1, w2), (c, sz) in A.items():
        k = (sigma(w1, n)[0], sigma(w2, n)[0])
        if k not in B:
            miss.append((w1, c))
        elif B[k] == (c, sz):
            same += 1
        else:
            other += 1
    print('   component records: %d; image record present with the same frame D-coset and size: %d, different: %d, '
          'absent: %d %s' % (len(A), same, other, len(miss), ['%s (coset %s)' % m for m in miss]))


def main():
    global MODE
    d, n0, n1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if len(sys.argv) > 4:
        MODE = sys.argv[4]
    print('mode', MODE)
    ok = {}
    for n in range(n0, n1):
        ok[n] = compare(d, n)
        compare_sig(d, n)
    print('bijective, depth- and class-preserving for n in', [n for n in ok if ok[n]],
          '; fails for', [n for n in ok if not ok[n]])


if __name__ == '__main__':
    main()
