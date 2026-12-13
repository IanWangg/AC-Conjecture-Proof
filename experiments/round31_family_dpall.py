#!/usr/bin/env python3
"""Round 31, track `family`: all family-length-1 bridge candidates (Lemma D of research/round-30-bridgelemma.md).

Same logic as experiments/round30_bridgelemma_doublepartner.py (whose functions are imported unchanged), but every
candidate is printed (that script prints the first 50), together with one representative per orbit of the
8 signed letter permutations acting simultaneously on (w, r, t).  A signed permutation p maps G_w to G_{p(w)}
isomorphically, so t ~ r^{+-1} in G_w iff p(t) ~ p(r)^{+-1} in G_{p(w)}: refuting one representative refutes
its whole orbit.

Output lines:
  CAND partner W (kind) relators R / T ratio (a, b, c, d)        (all candidates)
  REP  partner W relators R / T orbit_size k                     (one per signed-permutation orbit)

Usage: python3 -B experiments/round31_family_dpall.py --ref "a,b,c,d;..." SEEDFILE [SEEDFILE ...]
"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round30_bridgelemma_doublepartner as dp  # noqa: E402
from round28_finiteness_bridgecheck import classify, canon, cycred  # noqa: E402


def main():
    args = sys.argv[1:]
    i = args.index('--ref')
    ref = [tuple(int(v) for v in g.split(',')) for g in args[i + 1].split(';')]
    files = args[:i] + args[i + 2:]
    D = dp.closure(ref)
    groups = defaultdict(dict)
    nseeds = 0
    for fn in files:
        for line in open(fn):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            pair, fr = line.split()
            r, s = pair.split(',')
            F = tuple(int(v) for v in fr.split(','))
            nseeds += 1
            for m, M in dp.SPS:
                pr = ''.join(m[c] for c in r)
                ps = ''.join(m[c] for c in s)
                cs, cr = canon(cycred(ps)), canon(cycred(pr))
                Fp = dp.mmul(F, dp.minv(M))
                groups[cs].setdefault(cr, Fp)
    cache = {}

    def cl(w):
        if w not in cache:
            cache[w] = classify(w)
        return cache[w]

    cands = []
    ndouble = nnt = 0
    for w, rels in groups.items():
        if len(rels) < 2:
            continue
        ndouble += 1
        kind = cl(w)
        if not kind.startswith('other'):
            continue
        nnt += 1
        items = sorted(rels.items())
        # all pairs (not only against the first relator), so that every frame ratio outside D is listed
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                (r0, F0), (t, Ft) = items[a], items[b]
                h = dp.pnorm(dp.mmul(Ft, dp.minv(F0)))
                if h not in D:
                    cands.append((w, kind, r0, t, h))
    print(f'# seeds {nseeds} (x8 signed permutations); distinct partners {len(groups)}; '
          f'partners with >= 2 torus relators: {ndouble}, of which non-torus: {nnt}; |D| (mod +-I) = {len(D)}')
    print(f'BRIDGE CANDIDATES (pairs of torus relators at a non-torus partner, frame ratio outside D): {len(cands)}')
    for c in cands:
        print('  CAND partner %s (%s) relators %s / %s ratio %s' % c)
    # orbits under simultaneous signed permutations
    seen = set()
    nrep = 0
    for (w, kind, r, t, h) in cands:
        key = (w, frozenset((r, t)))
        if key in seen:
            continue
        orb = set()
        for m, _ in dp.SPS:
            pw = canon(cycred(''.join(m[ch] for ch in w)))
            pr = canon(cycred(''.join(m[ch] for ch in r)))
            pt = canon(cycred(''.join(m[ch] for ch in t)))
            orb.add((pw, frozenset((pr, pt))))
        seen |= orb
        nrep += 1
        print('  REP partner %s relators %s / %s orbit_size %d' % (w, r, t, len(orb)))
    print(f'# signed-permutation orbits of candidates: {nrep}')


if __name__ == '__main__':
    main()
