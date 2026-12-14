#!/usr/bin/env python3
"""Round 37, track census: match the frozen classes of two E(n) closures by the n-shift.

Input: the --dumpclasses files of experiments/round37_census_open.cpp (lines "W WL depth nodes") for E(n) and E(n+1).
For every class W of E(n) the shifted word s(W) lengthens every maximal run of length >= n - SLACK by one letter
(the runs that come from the x^n / y^n blocks of E(n)); s(W) and the classes of E(n+1) are compared by an Aut(F2)-
canonical form (Whitehead minimisation, then the minimum over the whole minimal level set under the rank-2
Whitehead automorphisms and the signed letter permutations, of the cyclic word up to rotation and inversion).
Prints how many classes correspond, and the depth agreement.

usage: python3 -B experiments/round37_census_eshift.py CLS_n n CLS_n1 [SLACK]
"""
import sys
from collections import Counter, deque

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round37_census_eclass import WH, PERMS, apply, cyccanon, minimise  # noqa: E402


def autcanon(w, cap=20000):
    m = minimise(w)
    best = None
    seen = {cyccanon(m)}
    dq = deque([m])
    while dq:
        u = dq.popleft()
        for img in PERMS:
            c = cyccanon(apply(u, img))
            if best is None or c < best:
                best = c
        if len(seen) > cap:
            return ('CAP', best)
        for img in WH:
            v = apply(u, img)
            if len(v) != len(m):
                continue
            c = cyccanon(v)
            if c not in seen:
                seen.add(c)
                dq.append(v)
    return best


def shift(w, n, slack):
    out = []
    i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        L = j - i
        out.append(w[i] * (L + 1 if L >= n - slack else L))
        i = j
    return ''.join(out)


def main():
    f0, n, f1 = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    slack = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    A = [ln.split() for ln in open(f0) if ln.strip()]
    B = [ln.split() for ln in open(f1) if ln.strip()]
    canB = {}
    for w, wl, dep, nodes in B:
        canB[autcanon(w)] = (w, int(wl), int(dep))
    hit = 0
    dd = Counter()
    wlshift = Counter()
    matchedB = set()
    miss = []
    for w, wl, dep, nodes in A:
        c = autcanon(shift(w, n, slack))
        if c in canB:
            hit += 1
            matchedB.add(c)
            dd[(int(dep), canB[c][2])] += 1
            wlshift[canB[c][1] - int(wl)] += 1
        else:
            miss.append((int(wl), int(dep), w))
    print('E(%d): %d classes, E(%d): %d classes; n-shift matches: %d (E(%d) classes hit: %d)'
          % (n, len(A), n + 1, len(B), hit, n + 1, len(matchedB)))
    print('  WL change under the shift:', dict(sorted(wlshift.items())))
    print('  depth pairs:', dict(sorted(dd.items())))
    print('  unmatched E(%d) classes by (WL - 2n, depth):' % n, dict(sorted(Counter((x[0] - 2 * n, x[1]) for x in miss).items())))
    unB = [(v[1], v[2], v[0]) for k, v in canB.items() if k not in matchedB]
    print('  unmatched E(%d) classes by (WL - 2(n+1), depth):' % (n + 1), dict(sorted(Counter((x[0] - 2 * (n + 1), x[1]) for x in unB).items())))
    for x in sorted(unB)[:8]:
        print('    E(%d) only: WL %d depth %d %s' % (n + 1, x[0], x[1], x[2]))


if __name__ == '__main__':
    main()
