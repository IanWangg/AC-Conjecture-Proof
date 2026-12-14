#!/usr/bin/env python3
"""Round 40, track en: record-by-record sigma_n check of two E(n) closure signatures (research/round-40-en.md, section 2).

sigma_n (Round 38 census, experiments/round38_census_eshift2.py): every maximal x-run (x or X) of length L = a*n + b,
-n/2 < b <= n/2, becomes a run of length a*(n+1) + b; y-runs are unchanged.  The two torus classes are mapped by their
type: T(2,5) = x^5 y^2 is fixed (its run x^5 is bounded, but 5 >= n - 4 for n = 9, so the affine rule would lengthen it),
and T(2,2n-1) = x^(2n-1) y^2 goes to x^(2n+1) y^2.  Matrices: the frame cosets of the T(2,2n-1) components are affine in n
((1,-n,0,-1)); every other matrix must be equal.

The signature file of a closure (experiments/round40_en_open.cpp --sig) lists every node (N: index, kind, depth, class word,
start partner, frame coset, component, parent), every component (C) and every T(2,.) end state (E: class|partner, type,
reflection).  The check: line i of E(n+1) equals sigma_n(line i of E(n)) for every N line (same index, kind, depth, parent,
component), every C line and every E line (as sets), with the exceptions stated above; it also records the run statistics
(a, b) of all x-runs (safety: |b| <= 4 and 2|b| != n for every run of every non-torus word).
usage: python3 -B round40_en_shift.py SIG_n SIG_n+1 n
"""
import sys
from collections import Counter


def runs(w):
    out, i = [], 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        out.append((w[i], j - i))
        i = j
    return out


STAT = Counter()
UNSAFE = []


def ab(L, n):
    a, b = divmod(L, n)
    if b > n // 2:
        a, b = a + 1, b - n
    return a, b


def sigma(w, n, torus_ok=True):
    if torus_ok:
        if w == 'x' * 5 + 'yy':
            return w
        if w == 'x' * (2 * n - 1) + 'yy':
            return 'x' * (2 * n + 1) + 'yy'
    out = []
    for ch, L in runs(w):
        if ch in 'yY':
            out.append(ch * L)
            continue
        a, b = ab(L, n)
        STAT[(a, b)] += 1
        if abs(b) > 4 or 2 * abs(b) == n:
            UNSAFE.append((w, L))
        out.append(ch * (a * (n + 1) + b))
    return ''.join(out)


def load(path):
    N, C, E = [], [], []
    for ln in open(path):
        p = ln.split()
        if not p or p[0] == '#':
            continue
        if p[0] == 'N':
            N.append(p)
        elif p[0] == 'C':
            C.append(p)
        elif p[0] == 'E':
            E.append(p)
    return N, C, E


def main():
    fa, fb, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    NA, CA, EA = load(fa)
    NB, CB, EB = load(fb)
    tor = 'x' * (2 * n - 1) + 'yy'
    torB = 'x' * (2 * n + 1) + 'yy'
    affine = ('1,%d,0,-1' % (-n), '1,%d,0,-1' % (-n - 1))
    rep = Counter()
    # nodes: N idx kind K depth D W s coset c comp k parent q
    if len(NA) != len(NB):
        rep['node count differs'] += 1
    for a, b in zip(NA, NB):
        a2 = list(a)
        a2[6] = sigma(a[6], n)
        a2[7] = sigma(a[7], n, torus_ok=False) if a[6] != tor else a[7]
        if a[6] == tor and b[6] == torB:
            # T(2,2n-1) re-entry node: start partner = the other relator in the torus frame; compare after sigma
            a2[7] = sigma(a[7], n, torus_ok=False)
        same = a2 == b
        if not same and a2[:9] == b[:9] and a2[10:] == b[10:] and (a2[9], b[9]) == affine:
            rep['nodes equal up to the affine T(2,2n-1) frame'] += 1
        elif same:
            rep['nodes equal'] += 1
        else:
            rep['nodes DIFFERENT'] += 1
            if rep['nodes DIFFERENT'] <= 5:
                print('  node differs:', ' '.join(a2), '|', ' '.join(b))
    # components: C idx W s size S full f coset c dcoset2 d node k  (compared as multisets of (W, s, size, coset, dcoset2))
    def ckey(p, f):
        return (f(p[2]), f(p[3]) if p[2] not in (tor,) else p[3], p[5], p[9], p[11])
    SA = Counter()
    for p in CA:
        k = (sigma(p[2], n), sigma(p[3], n, torus_ok=False), p[5], p[9], p[11])
        if p[2] == tor:
            k = (torB, sigma(p[3], n, torus_ok=False), p[5], '*', '*')
        SA[k] += 1
    SB = Counter()
    for p in CB:
        k = (p[2], p[3], p[5], p[9], p[11])
        if p[2] == torB:
            k = (p[2], p[3], p[5], '*', '*')
        SB[k] += 1
    rep['components: |A| %d |B| %d, sigma(A) == B as multisets: %s' % (len(CA), len(CB), SA == SB)] += 1
    # torus-class components: frames
    fa_ = sorted(p[9] for p in CA if p[2] == tor)
    fb_ = sorted(p[9] for p in CB if p[2] == torB)
    rep['T(2,2n-1) components: frames %s -> %s' % (sorted(set(fa_)), sorted(set(fb_)))] += 1
    # end states: E W|t type R
    def emap(p):
        W, t = p[1].split('|')
        typ = p[2]
        if typ == 'T(2,%d)' % (2 * n - 1):
            typ = 'T(2,%d)' % (2 * n + 1)
        return (sigma(W, n) + '|' + sigma(t, n, torus_ok=False), typ, p[3])
    EA2 = Counter(emap(p) for p in EA)
    EB2 = Counter((p[1], p[2], p[3]) for p in EB)
    rep['end states: |A| %d |B| %d, sigma(A) == B as multisets: %s' % (len(EA), len(EB), EA2 == EB2)] += 1
    rep['reflections (all end states): %s' % sorted(set(p[3] for p in EA))] += 1
    for k, v in sorted(rep.items()):
        print('%s: %d' % (k, v) if not k.startswith(('components', 'end states', 'reflections', 'T(2,2n-1)')) else k)
    print('x-run statistics (a, b) over all mapped words: %s' % sorted(STAT.items()))
    print('unsafe runs (|b| > 4 or ambiguous): %d %s' % (len(UNSAFE), sorted(set(UNSAFE))[:10]))
    ok = (rep.get('nodes DIFFERENT', 0) == 0 and SA == SB and EA2 == EB2 and not UNSAFE and len(NA) == len(NB))
    print('SIGMA-ISOMORPHIC' if ok else 'NOT SIGMA-ISOMORPHIC')


if __name__ == '__main__':
    main()
