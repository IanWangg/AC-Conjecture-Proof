#!/usr/bin/env python3
"""Round 30, track `bridgelemma`: which non-torus relators sit next to the torus families of a closed component?

Reads a checkpoint of experiments/round25_c4_orbit.cpp (layout as in experiments/round29_bridges_ckptlist.py) and,
for every stored orbit of canonical length <= LMAX with exactly one torus relator (T(p,q), p,q >= 2; the other
relator neither torus, primitive nor a proper power), records the torus type and the Aut-class of the other
relator: its Whitehead-minimal length and the least word of its minimal level set (exact, via
experiments/round28_finiteness_bridgecheck.py: minimal_set and classify).

Output: for each torus type, the number of adjacent orbits by Whitehead length of the non-torus partner and the
number of distinct Aut-classes of non-torus partners by Whitehead length; then the lowest classes with an example.

Usage: python3 round30_bridgelemma_adjacency.py CKPT LMAX [--list N]
"""
import os
import struct
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import classify, canon, cycred, minimal_set  # noqa: E402
from round29_bridges_ckptlist import unpack, is_tor  # noqa: E402


def main():
    fn, lmax = sys.argv[1], int(sys.argv[2])
    listn = int(sys.argv[sys.argv.index('--list') + 1]) if '--list' in sys.argv else 12
    data = open(fn, 'rb').read()
    n = struct.unpack_from('<Q', data, 0)[0]
    off = 8 + 88
    keys = [struct.unpack_from('<QQ', data, off + 16 * i) for i in range(n)]
    off += 16 * n
    off += 16 * n         # frames
    off += 8 * n          # par, edge
    lens = data[off:off + n]
    cache = {}

    def cl(w):
        k = canon(cycred(w))
        if k not in cache:
            c = classify(w)
            L, S, _ = minimal_set(w)
            cache[k] = (c, L, min(S) if S else '')
        return cache[k]

    hist = defaultdict(Counter)       # torus type -> Counter(WL of partner)
    classes = defaultdict(dict)       # torus type -> {class rep: (WL, example, canonical length)}
    tot = Counter()
    for i in range(n):
        L = lens[i]
        if L > lmax:
            continue
        a, b = unpack(*keys[i])
        (ca, la, ra), (cb, lb, rb) = cl(a), cl(b)
        ta, tb = is_tor(ca), is_tor(cb)
        if ta and tb:
            tot['torus-torus'] += 1
            continue
        if not ta and not tb:
            tot['non-torus'] += 1
            continue
        tot['torus-other'] += 1
        if ta:
            T, lo, ro, ex = ca, lb, rb, (a, b)
        else:
            T, lo, ro, ex = cb, la, ra, (b, a)
        hist[T][lo] += 1
        if ro not in classes[T] or L < classes[T][ro][2]:
            classes[T][ro] = (lo, ex, L)
    print(f'# {fn}: {n} stored orbits; orbits of canonical length <= {lmax}: {dict(tot)}')
    for T in sorted(hist):
        h = hist[T]
        byl = Counter(v[0] for v in classes[T].values())
        print(f'TORUS {T}: adjacent orbits {sum(h.values())}; by Whitehead length of the non-torus partner:')
        print('   orbits : ' + ' '.join(f'{k}:{h[k]}' for k in sorted(h)))
        print('   classes: ' + ' '.join(f'{k}:{byl[k]}' for k in sorted(byl)))
        for rep, (lo, ex, L) in sorted(classes[T].items(), key=lambda kv: (kv[1][0], kv[1][2], kv[0]))[:listn]:
            print(f'   WL {lo} class {rep}  first seen at canonical length {L} in {ex[0]},{ex[1]}')


if __name__ == '__main__':
    main()
