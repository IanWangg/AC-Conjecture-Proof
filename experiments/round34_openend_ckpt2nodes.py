#!/usr/bin/env python3
"""Round 34, track openend: export the stored orbits of an r25orb checkpoint (experiments/round25_c4_orbit.cpp --save)
as start states for experiments/round34_openend_open.cpp.  For every orbit (w1, w2) with frame F (canonical length
<= LMAX) two lines are written, one per choice of the frozen relator:  "--node" arguments "W,s,a,b,c,d" with
(W, s) = (w1, w2) and (w2, w1).  The orbit frame F is the r25orb frame (gamma(state) ~AC U, mu(gamma) = F), the same
convention as the seed files of round30_bridgelemma_famenum.cpp.
Usage: python3 round34_openend_ckpt2nodes.py CKPT LMAX > nodes.txt     (then: open34 $(sed 's/^/--node /' nodes.txt) ...)"""
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round33_e977_hubtest import read_ckpt
from round29_bridges_ckptlist import unpack
fn, lmax = sys.argv[1], int(sys.argv[2])
n, keys, frames, lens = read_ckpt(fn, lmax)
cnt = 0
for i in sorted(keys):
    w = unpack(*keys[i]); F = frames[i]
    for j in (0, 1):
        print('%s,%s,%d,%d,%d,%d' % (w[j], w[1 - j], F[0], F[1], F[2], F[3]))
        cnt += 1
print('# %d orbits of canonical length <= %d, %d node lines' % (len(keys), lmax, cnt), file=sys.stderr)
