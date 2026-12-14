#!/usr/bin/env python3
"""Round 39, track undirected: small-cancellation census of frozen classes (research/round-39-undirected.md §4).

For every class word W (cyclically reduced, over x, X, y, Y) of the input: R = the distinct rotations of W and W^-1; the longest
piece m (longest common prefix of two distinct elements of R); C'(1/6) (6m < |W|), C'(1/4) (4m < |W|); proper power; and T(4),
computed twice:
  * brute force: T(4) fails iff there are R1, R2, R3 in R with R1 != R2^-1, R2 != R3^-1, R3 != R1^-1 such that each of R1R2, R2R3,
    R3R1 has cancellation (last letter of R_i = inverse of the first letter of R_{i+1}); the search runs over the (first, last)
    letter classes of R and then over members;
  * criterion (Lemma T4, proved in the report): T(4) fails iff there are pairwise distinct letters a, b, c with the cyclic two-letter
    subwords a c^-1, b a^-1, c b^-1 all occurring in W or W^-1.
The two answers must agree on every class (the script stops otherwise).
Input: closure signature files (lines "C idx W minword ...", one per component; the count is per component line) or class dumps
(lines "W WL depth nodes"; one line per class).  Usage: python3 round39_undirected_t4.py FILE... [--list K]"""
import sys
from collections import Counter
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def winv(w): return ''.join(INV[c] for c in reversed(w))
def rots(w): return [w[i:] + w[:i] for i in range(len(w))]
def proper_power(w):
    n = len(w)
    return any(n % d == 0 and w == w[d:] + w[:d] for d in range(1, n))
def piece(w):
    R = sorted(set(rots(w) + rots(winv(w))))
    m = 0
    for a, b in zip(R, R[1:]):
        k = 0
        while k < len(a) and a[k] == b[k]: k += 1
        m = max(m, k)
    return m
def t4_fails_brute(w):
    R = sorted(set(rots(w) + rots(winv(w))))
    byfl = {}
    for r in R: byfl.setdefault((r[0], r[-1]), []).append(r)
    keys = list(byfl)
    for k1 in keys:
        for k2 in keys:
            if k2[0] != INV[k1[1]]: continue
            for k3 in keys:
                if k3[0] != INV[k2[1]] or k1[0] != INV[k3[1]]: continue
                for r1 in byfl[k1]:
                    for r2 in byfl[k2]:
                        if r1 == winv(r2): continue
                        for r3 in byfl[k3]:
                            if r2 != winv(r3) and r3 != winv(r1): return True
    return False
def t4_fails_criterion(w):
    P = set()
    for v in (w, winv(w)):
        for i in range(len(v)): P.add(v[i] + v[(i + 1) % len(v)])
    L = 'xXyY'
    return any(a + INV[c] in P and b + INV[a] in P and c + INV[b] in P for a in L for b in L for c in L if len({a, b, c}) == 3)
def main():
    files = [a for a in sys.argv[1:] if not a.startswith('--')]
    for fn in files:
        lines = Counter(); cache = {}
        for ln in open(fn):
            f = ln.split()
            if not f or ln.startswith('#'): continue
            if f[0] == 'C' and len(f) > 3: W = f[2]
            elif f[0] in ('N', 'E'): continue
            else: W = f[0]
            if W not in cache:
                m = piece(W); n = len(W)
                b, c = t4_fails_brute(W), t4_fails_criterion(W)
                if b != c: print('MISMATCH', W, b, c); sys.exit(1)
                cache[W] = (m, n, proper_power(W), not b)
            m, n, pp, t4 = cache[W]
            lines['all'] += 1
            if pp: lines['proper power'] += 1
            if 6 * m < n and not pp: lines["C'(1/6)"] += 1
            if 4 * m < n: lines["C'(1/4)"] += 1
            if t4: lines['T(4)'] += 1
            if 4 * m < n and t4: lines["C'(1/4)-T(4)"] += 1
            if 4 * m < n and 6 * m >= n: lines["C'(1/4), not C'(1/6)"] += 1
        cls = Counter()
        for W, (m, n, pp, t4) in cache.items():
            cls['classes'] += 1; cls['T(4)'] += t4; cls["C'(1/6)"] += (6 * m < n and not pp); cls["C'(1/4)"] += (4 * m < n)
            cls["C'(1/4)-T(4)"] += (4 * m < n and t4)
        print(f'{fn}: lines {dict(lines)}')
        print(f'{fn}: classes {dict(cls)}; brute force = criterion on all {len(cache)} classes')
        t4cls = [W for W, v in cache.items() if v[3]]
        print(f'{fn}: T(4) classes (first 20): {t4cls[:20]}')
if __name__ == '__main__': main()
