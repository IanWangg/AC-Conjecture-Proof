#!/usr/bin/env python3
"""Round 46, track en: (1) the classes of the two base torus balls (frozen W_E from R_n, frozen R_n from W_E, cap C) computed with an
independent canonicaliser (experiments/round44_en_spawnconc.py: greedy Whitehead reduction of the pair, level BFS, least level word
in the order x < X < y < Y, torus test), compared with the closure class dump of a torus-ball closure (second check of the
engine's class canonical forms); (2) with --vs, the classification of the ball classes against Cl(n, 0), Cl(n, 2), Cl(n, 4) of
Round 45 (E45DIR), with the length of the torus partner in the canonical frame (research/round-46-en.md, sections 2.1-2.2).
usage: python3 -B round46_en_tballcls.py n C BBALL CLSDUMP [--vs E45DIR]
"""
import subprocess
import sys
from collections import Counter

sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_spawnconc as S


def main():
    n, C, bball, dump = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    vs = sys.argv[sys.argv.index('--vs') + 1] if '--vs' in sys.argv else None
    BWL = 2 * n + 20
    WE = 'xyXYYYXYYYXyxyyy'
    Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    key = lambda z: z.translate(S.CODE)
    found = {}
    tor = big = 0
    for F, s in [(WE, Rn), (Rn, WE)]:
        ws = subprocess.run([bball, '--words'], input='%s %s %d\n' % (F, s, C), capture_output=True, text=True).stdout.split()[4:]
        for w in ws:
            wr, Fr = S.reduce_pair(w, F)
            st, t = S.level(wr, Fr)
            if t:
                tor += 1
                continue
            if len(wr) > BWL:
                big += 1
                continue
            K = min((u for u, _ in st), key=key)
            tl = min(len(U) for u, U in st if u == K)
            if K not in found or found[K] > tl:
                found[K] = tl
    eng = set(l.split()[0] for l in open(dump))
    cls = set(found)
    print('n=%d C=%d: independent canonicaliser: %d classes of WL <= %d (torus words %d, WL > bwl %d); all in the closure dump: %s; '
          'closure classes not from the balls: %d; torus partner length in the canonical frame <= 2n+22 for all: %s'
          % (n, C, len(cls), BWL, tor, big, cls <= eng, len(eng - cls), all(v <= 2 * n + 22 for v in found.values())))
    if vs:
        def load(tag):
            for d in (vs + '/capr/runs', vs + '/runs', vs + '/c2sym/runs'):
                try:
                    return {l.split()[0] for l in open('%s/cls_en%d_und%s.txt' % (d, n, tag))}
                except FileNotFoundError:
                    pass
            return None
        A, C2, C4 = load(''), load('d2'), load('d4')
        res = Counter()
        for K in cls:
            st = ('0' if K in A else '-') + ('2' if C2 and K in C2 else '-') + \
                 ('4' if C4 and K in C4 else ('?' if C4 is None else '-'))
            res[(len(K) - 2 * n, st)] += 1
        print('  (WL - 2n, membership in Cl(n,0) Cl(n,2) Cl(n,4)) -> number of ball classes:')
        for k in sorted(res):
            print('   ', k, res[k])


if __name__ == '__main__':
    main()
