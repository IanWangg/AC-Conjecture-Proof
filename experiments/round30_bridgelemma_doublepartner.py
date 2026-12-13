#!/usr/bin/env python3
"""Round 30, track `bridgelemma`: family-length-1 bridge candidates ("double partners").

Input: seed files written by experiments/round30_bridgelemma_famenum.cpp (lines "r,s a,b,c,d": every state
(r, s) with |r| + |s| <= cap and key(r, s) = key of a torus family V of U, with the teleport frame
Phi_V mu(phi_r)).  A cyclic word w (in a fixed frame) that occurs as the partner s of two states (r, w) and
(t, w) with r, t torus relators of different classes is a DOUBLE PARTNER: the family Fam(w, .) is adjacent to
the two torus family vertices of (r, w) and (t, w).  If F_t F_r^{-1} is not in the reference group D (taken
mod +-I), then t ~ r^{+-1} in G_w = F/<<w>> would give a bridge (a frozen-w move joins the two states and the
two valid frames differ by an element outside D).  So every family-length-1 bridge between translates of the
torus families listed, through a family whose relator has length <= cap - |r|, shows up here as a candidate.

Every seed is expanded by the 8 signed letter permutations p (frame F mu(p)^-1), the partner is put in canonical
cyclic form (rotation and inversion), and the states are grouped by partner.  Non-torus partners are classified
with experiments/round28_finiteness_bridgecheck.py (classify).

Usage: python3 round30_bridgelemma_doublepartner.py --ref "a,b,c,d;..." SEEDFILE [SEEDFILE ...]
"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import classify, canon, cycred  # noqa: E402

SPS = []
for sw in (0, 1):
    for ex in (0, 1):
        for ey in (0, 1):
            ix, iy = ('y', 'x') if sw else ('x', 'y')
            if ex:
                ix = ix.upper()
            if ey:
                iy = iy.upper()
            m = {'x': ix, 'X': ix.swapcase(), 'y': iy, 'Y': iy.swapcase()}

            def ev(c):
                s = -1 if c.isupper() else 1
                return (s, 0) if c.lower() == 'x' else (0, s)
            (a, c), (b, d) = ev(ix), ev(iy)
            SPS.append((m, (a, b, c, d)))


def mmul(p, q):
    return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])


def minv(m):
    det = m[0] * m[3] - m[1] * m[2]
    return (det * m[3], -det * m[1], -det * m[2], det * m[0])


def pnorm(m):
    f = next(v for v in m if v != 0)
    return m if f > 0 else tuple(-v for v in m)


def closure(gens):
    el = {pnorm((1, 0, 0, 1))}
    todo = list(el)
    while todo:
        e = todo.pop()
        for g in gens:
            p = pnorm(mmul(e, g))
            if p not in el:
                el.add(p)
                todo.append(p)
                if len(el) > 200:
                    raise SystemExit('reference group is not finite')
    return el


def main():
    args = sys.argv[1:]
    i = args.index('--ref')
    ref = [tuple(int(v) for v in g.split(',')) for g in args[i + 1].split(';')]
    files = args[:i] + args[i + 2:]
    D = closure(ref)
    groups = defaultdict(dict)   # canonical partner -> {canonical relator: frame}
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
            for m, M in SPS:
                pr = ''.join(m[c] for c in r)
                ps = ''.join(m[c] for c in s)
                cs, cr = canon(cycred(ps)), canon(cycred(pr))
                Fp = mmul(F, minv(M))
                groups[cs].setdefault(cr, Fp)
    cache = {}

    def cl(w):
        if w not in cache:
            cache[w] = classify(w)
        return cache[w]

    ndouble = nnt = ncand = 0
    cands = []
    for w, rels in groups.items():
        if len(rels) < 2:
            continue
        ndouble += 1
        kind = cl(w)
        if not kind.startswith('other'):
            continue
        nnt += 1
        items = sorted(rels.items())
        r0, F0 = items[0]
        for t, Ft in items[1:]:
            h = pnorm(mmul(Ft, minv(F0)))
            if h not in D:
                ncand += 1
                cands.append((w, kind, r0, t, h))
    print(f'# seeds {nseeds} (x8 signed permutations); distinct partners {len(groups)}; '
          f'partners with >= 2 torus relators: {ndouble}, of which non-torus: {nnt}; |D| (mod +-I) = {len(D)}')
    print(f'BRIDGE CANDIDATES (double non-torus partner, frame ratio outside D): {ncand}')
    for c in cands[:50]:
        print('  CAND partner %s (%s) relators %s / %s ratio %s' % c)
    shown = 0
    for w, rels in sorted(groups.items(), key=lambda kv: len(kv[0])):
        if len(rels) >= 2 and cl(w).startswith('other') and shown < 20:
            shown += 1
            print(f'  DOUBLE partner {w} ({cl(w)}): relators ' + ', '.join(sorted(rels)))


if __name__ == '__main__':
    main()
