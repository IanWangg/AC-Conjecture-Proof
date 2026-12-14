#!/usr/bin/env python3
"""Round 34, track e562: turn the orbits of an r25orb checkpoint (experiments/round25_c4_orbit.cpp --save) into seed
lines "r,s a,b,c,d" (the format of experiments/round30_bridgelemma_famenum.cpp, read by r25orb --seeds,
round33_bridge4_open.cpp and round33_bridge4_fl2.cpp).  Each stored orbit of canonical length in [LMIN, LMAX] gives
the two lines "a,b F" and "b,a F" (the consumers skip lines whose second relator is torus).  The frame F is the
stored frame of the canonical pair (a, b), in the convention of the engine's seed reader; the consumers' own
convention check (the hidden reflection of every T(2,P) seed relator must lie in D) validates this.

Checkpoint layout (as in experiments/round29_bridges_ckptlist.py): u64 n; 88-byte stats; Key[n] (u64 hi, u64 lo);
int32[4][n] frames; u32 par[n]; u32 edge[n]; u8 len[n]; ...

Usage: python3 round34_e562_ckptseeds.py CKPT LMIN LMAX OUT
"""
import struct
import sys

import numpy as np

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


def main():
    fn, lmin, lmax, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    with open(fn, 'rb') as f:
        n = struct.unpack('<Q', f.read(8))[0]
        f.read(88)
        keys = np.frombuffer(f.read(16 * n), dtype='<u8').reshape(n, 2)
        frames = np.frombuffer(f.read(16 * n), dtype='<i4').reshape(n, 4)
        f.read(8 * n)
        lens = np.frombuffer(f.read(n), dtype='u1')
    sel = np.nonzero((lens >= lmin) & (lens <= lmax))[0]
    cnt = 0
    with open(out, 'w') as g:
        for i in sel:
            a, b = unpack(int(keys[i, 0]), int(keys[i, 1]))
            assert len(a) + len(b) == lens[i]
            F = ','.join(str(int(v)) for v in frames[i])
            g.write('%s,%s %s\n%s,%s %s\n' % (a, b, F, b, a, F))
            cnt += 1
    print('# %s: %d stored orbits, %d with canonical length in [%d,%d] -> %d seed lines in %s'
          % (fn, n, cnt, lmin, lmax, 2 * cnt, out))


if __name__ == '__main__':
    main()
