#!/usr/bin/env python3
"""Round 30, track bridgelemma: four-syllable (Baumslag-Solitar / hub type) relators in closed components.

For every stored orbit of canonical length <= LMAX of an r25orb checkpoint, and for each of its non-torus
relators, compute the minimal cyclic syllable number over the Whitehead-minimal level set of the relator
(experiments/round28_finiteness_bridgecheck.py: minimal_set).  A relator is called
  * 4-syllable   if some Whitehead-minimal representative is a cyclic word x^p1 y^q1 x^p2 y^q2;
  * BS type      if moreover p1 = -p2 or q1 = -q2 (then G_w is an amalgam BS(.,.) *_Z Z);
  * hub type     if moreover {|p1|,|p2|} = {a, a-1} and {|q1|,|q2|} = {b, 1}-like: exponents x^-a y^-b x^(a-1) y
                 up to the symmetries (Round 29 hubs X^a Y^b x^(a-1) y).
Prints, per orbit kind (torus-other: the non-torus partner; non-torus: both relators), the number of distinct
relator classes by minimal syllable number, and lists the 4-syllable classes.

Usage: python3 round30_bridgelemma_shapes.py CKPT LMAX [--list N]
"""
import os
import struct
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import classify, canon, cycred, minimal_set  # noqa: E402
from round29_bridges_ckptlist import unpack, is_tor  # noqa: E402


def cyc_syllables(w):
    """list of (generator, exponent) of the cyclic word w (cyclically reduced)"""
    if not w:
        return []
    syl = []
    for c in w:
        g = c.lower(); s = 1 if c.islower() else -1
        if syl and syl[-1][0] == g:
            syl[-1][1] += s
        else:
            syl.append([g, s])
    if len(syl) > 1 and syl[0][0] == syl[-1][0]:
        syl[0][1] += syl[-1][1]
        syl.pop()
    return [(g, e) for g, e in syl]


def shape(S):
    """minimal syllable number over the level set S, and the type of the best 4-syllable word"""
    best = None
    kind = ''
    for u in S:
        syl = cyc_syllables(u)
        n = len(syl)
        if best is None or n < best:
            best = n
            kind = ''
        if n == 4 and n == best:
            # rotate so that the first syllable is an x-syllable
            if syl[0][0] != 'x':
                syl = syl[1:] + syl[:1]
            p1, q1, p2, q2 = syl[0][1], syl[1][1], syl[2][1], syl[3][1]
            k = '4syl'
            if p1 == -p2 or q1 == -q2:
                k = 'BS'
            elif {abs(p1), abs(p2)} in ({a, a - 1} for a in range(2, 40)) and 1 in (abs(q1), abs(q2)) \
                    or {abs(q1), abs(q2)} in ({a, a - 1} for a in range(2, 40)) and 1 in (abs(p1), abs(p2)):
                k = 'hub'
            if kind != 'BS':
                kind = k if kind in ('', '4syl') else kind
    return best, kind


def main():
    fn, lmax = sys.argv[1], int(sys.argv[2])
    listn = int(sys.argv[sys.argv.index('--list') + 1]) if '--list' in sys.argv else 10
    data = open(fn, 'rb').read()
    n = struct.unpack_from('<Q', data, 0)[0]
    off = 8 + 88
    keys = [struct.unpack_from('<QQ', data, off + 16 * i) for i in range(n)]
    off += 16 * n
    off += 16 * n
    off += 8 * n
    lens = data[off:off + n]
    cache = {}

    def cl(w):
        k = canon(cycred(w))
        if k not in cache:
            c = classify(w)
            L, S, _ = minimal_set(w)
            ns, kind = shape(S)
            cache[k] = (c, L, min(S) if S else '', ns, kind)
        return cache[k]

    stats = defaultdict(dict)   # kind -> {class rep: (WL, nsyl, shape, canonical length, example)}
    for i in range(n):
        L = lens[i]
        if L > lmax:
            continue
        a, b = unpack(*keys[i])
        A, B = cl(a), cl(b)
        ta, tb = is_tor(A[0]), is_tor(B[0])
        if ta and tb:
            continue
        kind = 'torus-other' if (ta or tb) else 'non-torus'
        for R, other, w in ((A, ta, a), (B, tb, b)):
            if is_tor(R[0]):
                continue
            rep = R[2]
            if rep not in stats[kind] or L < stats[kind][rep][3]:
                stats[kind][rep] = (R[1], R[3], R[4], L, (a, b))
    print(f'# {fn}: LMAX {lmax}')
    for kind in ('torus-other', 'non-torus'):
        d = stats.get(kind, {})
        h = Counter(v[1] for v in d.values())
        sh = Counter(v[2] for v in d.values() if v[2])
        print(f'{kind}: {len(d)} non-torus relator classes; by minimal cyclic syllable number: '
              + ' '.join(f'{k}:{h[k]}' for k in sorted(h)) + f'; 4-syllable shapes: {dict(sh)}')
        four = sorted(((v[0], v[3], rep, v) for rep, v in d.items() if v[1] <= 4))
        for wl, L, rep, v in four[:listn]:
            print(f'   {v[2] or "<=3syl"} WL {wl} class {rep} first at canonical length {L} in {v[4][0]},{v[4][1]}')


if __name__ == '__main__':
    main()
