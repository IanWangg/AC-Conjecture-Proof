#!/usr/bin/env python3
"""Round 32, track mech2: fake-torus neighbours of torus families (the first step of E72's import).

Reads an r25orb checkpoint (layout as in experiments/round30_bridgelemma_adjacency.py) and, for every stored orbit
of canonical length <= LMAX with exactly one torus relator, takes the Aut-class of the non-torus partner and
computes the Alexander polynomial of its one-relator group (Fox calculus, experiments/round32_mech2_anatomy.py).
A partner whose Alexander polynomial equals that of a torus knot T(p,q) is reported as "torus-like" (a fake-torus
candidate, like E72's o11 and o9 = x(x^2y^2)^2, whose groups are the T(2,5) knot group).
Usage: python3 round32_mech2_fakeadj.py CKPT LMAX [label] [--all FILE]  (FILE: every torus-like partner, one per line)
"""
import os, struct, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import classify, canon, cycred, minimal_set
from round29_bridges_ckptlist import unpack, is_tor
from round32_mech2_anatomy import alexander, TOR

def main():
    fn, lmax = sys.argv[1], int(sys.argv[2])
    label = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else os.path.basename(fn)
    allf = open(sys.argv[sys.argv.index('--all') + 1], 'a') if '--all' in sys.argv else None
    data = open(fn, 'rb').read()
    n = struct.unpack_from('<Q', data, 0)[0]
    off = 8 + 88
    keys = [struct.unpack_from('<QQ', data, off + 16 * i) for i in range(n)]
    off += 16 * n; off += 16 * n; off += 8 * n
    lens = data[off:off + n]
    cache = {}
    def cl(w):
        k = canon(cycred(w))
        if k not in cache:
            c = classify(w)
            if is_tor(c):
                cache[k] = (c, None)
            else:
                L, S, _ = minimal_set(w)
                cache[k] = (c, min(S) if S else '')
        return cache[k]
    partners = defaultdict(dict)   # torus type -> {class rep: first canonical length}
    tot = Counter()
    for i in range(n):
        L = lens[i]
        if L > lmax: continue
        a, b = unpack(*keys[i])
        (ca, ra), (cb, rb) = cl(a), cl(b)
        ta, tb = is_tor(ca), is_tor(cb)
        if ta == tb: continue
        T, rep = (ca, rb) if ta else (cb, ra)
        tot[T] += 1
        if rep not in partners[T] or L < partners[T][rep]: partners[T][rep] = L
    alex = {}
    print(f'# {label}: {fn}, orbits of canonical length <= {lmax}; torus-other orbits by torus type {dict(tot)}')
    for T in sorted(partners):
        reps = partners[T]
        fake = []
        for rep, L in reps.items():
            if rep not in alex:
                try: alex[rep] = alexander(rep)
                except Exception: alex[rep] = None
            if alex[rep] in TOR: fake.append((L, len(rep), rep, TOR[alex[rep]]))
        fake.sort()
        if allf:
            for (L, wl, rep, pq) in fake: allf.write(f'{label} {T} {rep} {pq[0]} {pq[1]} {L}\n')
        print(f'TORUS {T}: {len(reps)} non-torus partner classes; torus-like Alexander polynomial: {len(fake)}')
        for (L, wl, rep, pq) in fake[:12]:
            print(f'   WL {wl} class {rep}  Alexander = T{pq}  first at canonical length {L}')

if __name__ == '__main__':
    main()
