#!/usr/bin/env python3
"""Round 45, track en: compare a raised-cap closure Cl(n, c) of E(n) with the Round 37-cap closure Cl(n, 0)
(research/round-45-en.md, section 1.4).

Input: the class dumps (cls_en{n}_und{TAG}.txt: "word WL depth nodes") and signatures (sig_en{n}_und{TAG}.txt: "C idx W minw size
... coset ...", "E W|t T(2,P) refl") of experiments/round40_en_run.sh ... und, for TAG = "" (c = 0) and TAG = d{c}.
Output: the class counts, whether Cl(n, 0) ⊆ Cl(n, c), the end states in old/new classes, and the classes of WL <= 2n + 20 (the
Round 37 spawn bound) that are in Cl(n, c) but not in Cl(n, 0): how many have a torus end state in their own component (direct
neighbours of the torus layer), split by the T(2,.) type of the least word of the component, with the pair length |W| + |t|
minus the base length 2n + 17 (an upper bound for the pair excess).
usage: python3 -B experiments/round45_en_lowcmp.py RUNDIR n c
"""
import sys
from collections import Counter


def main():
    d, n, c = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    A = {l.split()[0] for l in open('%s/cls_en%d_und.txt' % (d, n))}
    sig = '%s/sig_en%d_undd%d.txt' % (d, n, c)
    comps = [l.split() for l in open(sig) if l.startswith('C ')]
    ends = [l.split() for l in open(sig) if l.startswith('E ')]
    Ecls = Counter(e[1].split('|')[0] for e in ends)
    Etor = {}
    for e in ends:
        W, t = e[1].split('|')
        Etor.setdefault(W, []).append((t, e[2]))
    cls = {f[2] for f in comps}
    print('n=%d c=%d: classes %d (Cl(n,0): %d, contained: %s); end states %d, in Cl(n,0) classes %d, in new classes %d'
          % (n, c, len(cls), len(A), A <= cls, len(ends), sum(v for w, v in Ecls.items() if w in A),
             sum(v for w, v in Ecls.items() if w not in A)))
    low = [f for f in comps if f[2] not in A and len(f[2]) <= 2 * n + 20]
    adj = [f for f in low if f[2] in Ecls]
    side = Counter()
    exc = Counter()
    for f in adj:
        W = f[2]
        ts = sorted(set(len(t) for t, typ in Etor[W]))
        typ = sorted(set(tp for t, tp in Etor[W]))
        side[(tuple(typ), len(f[3]) == min(ts))] += 1
        exc[len(W) + min(ts) - (2 * n + 17)] += 1
    print('   new classes of WL <= 2n+20: %d; with a torus end state in their component: %d; NOT adjacent to the torus layer: %d'
          % (len(low), len(adj), len(low) - len(adj)))
    print('   by torus type of their end states (and whether the least component word is the shortest torus partner): %s'
          % sorted(side.items()))
    print('   |W| + |t| - (2n + 17) over the adjacent ones (t the shortest torus partner): %s' % sorted(exc.items()))
    print('   new classes by WL - 2n: %s' % sorted(Counter(len(f[2]) - 2 * n for f in comps if f[2] not in A).items()))


if __name__ == '__main__':
    main()
