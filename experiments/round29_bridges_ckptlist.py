#!/usr/bin/env python3
"""Round 29, track `bridges`: read a checkpoint of experiments/round25_c4_orbit.cpp (--save FILE) and census the
stored Aut-orbits of states of canonical length <= LMAX by relator kind, using the exact Whitehead classifier
of experiments/round28_finiteness_bridgecheck.py:
  torus-state  : some relator is primitive, a proper power, or a torus word T(p,q);
  NON-TORUS    : neither relator is (these are the states a bridge must cross).
For the non-torus orbits it prints the canonical pair, the frame, and the Whitehead type / minimal length of
each relator; a summary table gives counts by canonical length.

Checkpoint layout (round25_c4_orbit.cpp, save/load): u64 n; Stats (10 x u64 + double = 88 bytes);
Key[n] (u64 hi, u64 lo); int32[4][n] frames; u32 par[n]; u32 edge[n]; u8 len[n]; u8 flag[n]; ...
Key packing (pack2): n1 = hi >> 58, n2 = (hi >> 52) & 63, letter i (x=0, X=1, y=2, Y=3) at hi bits 50-2i
(i < 26), else at lo bits 62 - 2(i-26).

Usage: python3 round29_bridges_ckptlist.py CKPT LMAX [--list N]
"""
import os
import struct
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_bridgecheck import classify, canon, cycred  # noqa: E402

LC = 'xXyY'


def unpack(hi, lo):
    n1, n2 = hi >> 58, (hi >> 52) & 63
    ls = []
    for i in range(n1 + n2):
        if i < 26:
            ls.append((hi >> (50 - 2 * i)) & 3)
        else:
            ls.append((lo >> (62 - 2 * (i - 26))) & 3)
    w = ''.join(LC[x] for x in ls)
    return w[:n1], w[n1:]


def is_tor(c):
    return c == 'prim' or c.startswith('pow') or c.startswith('T(')


def main():
    fn, lmax = sys.argv[1], int(sys.argv[2])
    listn = int(sys.argv[sys.argv.index('--list') + 1]) if '--list' in sys.argv else 50
    data = open(fn, 'rb').read()
    n = struct.unpack_from('<Q', data, 0)[0]
    off = 8 + 88
    keys = [struct.unpack_from('<QQ', data, off + 16 * i) for i in range(n)]
    off += 16 * n
    frames = [struct.unpack_from('<4i', data, off + 16 * i) for i in range(n)]
    off += 16 * n
    off += 8 * n          # par, edge
    lens = data[off:off + n]
    cache = {}

    def cl(w):
        k = canon(cycred(w))
        if k not in cache:
            cache[k] = classify(w)
        return cache[k]

    by_len = Counter()
    nt_by_len = Counter()
    nt = []
    for i in range(n):
        L = lens[i]
        if L > lmax:
            continue
        a, b = unpack(*keys[i])
        assert len(a) + len(b) == L, (a, b, L)
        ca, cb = cl(a), cl(b)
        by_len[L] += 1
        if not (is_tor(ca) or is_tor(cb)):
            nt_by_len[L] += 1
            nt.append((L, a, b, ca, cb, frames[i]))
    print(f'# {fn}: {n} stored orbits; census of canonical length <= {lmax}')
    print('# length: orbits / NON-TORUS orbits')
    for L in sorted(by_len):
        print(f'  {L}: {by_len[L]} / {nt_by_len[L]}')
    print(f'TOTAL orbits {sum(by_len.values())}, NON-TORUS {len(nt)}')
    types = Counter((min(x[3], x[4]), max(x[3], x[4])) for x in nt)
    print('NON-TORUS relator-type pairs:', dict(types.most_common(15)))
    for x in sorted(nt)[:listn]:
        print(f'  NT len {x[0]} {x[1]},{x[2]}  types {x[3]} / {x[4]}  frame {x[5]}')


if __name__ == '__main__':
    main()
