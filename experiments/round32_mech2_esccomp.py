#!/usr/bin/env python3
"""Round 32, track mech2: torus families in a closed r25orb component (for the escapes found in scan_nc).

Reads an r25orb checkpoint (layout as in experiments/round32_mech2_fakeadj.py) and reports, for orbits of
canonical length <= LMAX:
  * the least canonical length and the orbits there;
  * every torus type that occurs (with the least canonical length at which it occurs), flagging consecutive
    types T(p, p+1);
  * the torus-torus orbits (both relators torus relators).
Usage: python3 round32_mech2_esccomp.py CKPT LMAX [label]
"""
import os, re, struct, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import classify, canon, cycred
from round29_bridges_ckptlist import unpack, is_tor


def pq(c):
    m = re.match(r'T\((\d+),(\d+)\)', c)
    return (int(m.group(1)), int(m.group(2))) if m else None


def main():
    fn, lmax = sys.argv[1], int(sys.argv[2])
    label = sys.argv[3] if len(sys.argv) > 3 else os.path.basename(fn)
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
            cache[k] = classify(w)
        return cache[k]
    base = min(lens[i] for i in range(n))
    first = {}                      # torus type -> least canonical length
    tt = defaultdict(list)          # torus-torus orbits by length
    baseorbits = []
    cnt = defaultdict(int)
    for i in range(n):
        L = lens[i]
        if L > lmax:
            continue
        a, b = unpack(*keys[i])
        ca, cb = cl(a), cl(b)
        if L == base:
            baseorbits.append((a, b, ca, cb))
        for c in (ca, cb):
            if is_tor(c):
                cnt[c] += 1
                if c not in first or L < first[c]:
                    first[c] = L
        if is_tor(ca) and is_tor(cb):
            tt[L].append((a, b, ca, cb))
    print(f'# {label}: {fn}; {n} orbits stored; orbits of canonical length <= {lmax} analysed')
    print(f'least canonical length {base}; orbits there:')
    for a, b, ca, cb in baseorbits:
        print(f'   ({a}, {b})   classes {ca} | {cb}')
    print('torus types (least canonical length, number of orbit-relators):')
    cons = []
    for c in sorted(first, key=lambda c: (first[c], c)):
        p = pq(c)
        flag = ''
        if p and abs(p[1] - p[0]) == 1:
            flag = '  CONSECUTIVE'
            cons.append(c)
        print(f'   {c:10s} first at {first[c]:3d}  count {cnt[c]}{flag}')
    print(f'consecutive types present: {cons if cons else "none"}')
    print('torus-torus orbits:')
    for L in sorted(tt):
        for a, b, ca, cb in tt[L][:6]:
            print(f'   L {L}: ({a}, {b})  {ca}+{cb}')
        if len(tt[L]) > 6:
            print(f'   L {L}: ... {len(tt[L])} in all')


if __name__ == '__main__':
    main()
