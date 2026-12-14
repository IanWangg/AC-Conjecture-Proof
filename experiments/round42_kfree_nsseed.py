#!/usr/bin/env python3
"""Choose the seed for round42_kfree_grid.py from a round42_kfree_find.py output: rank the found points by
min(separation, smallest singular value) / (1 + 0.2 |V|) and take the one of the given rank (0 = best).
Usage: round42_kfree_nsseed.py FOUND.npy qi SEEDS.json [RANK]"""
import sys, json, numpy as np
F = np.load(sys.argv[1], allow_pickle=True); qi = sys.argv[2]
rank = int(sys.argv[4]) if len(sys.argv) > 4 else 0
scored = sorted(((min(dmin, smin) / (1 + 0.2 * Vm), k) for k, (dmin, smin, Vm, th0, ph0, Y) in enumerate(F)), reverse=True)
if len(scored) <= rank:
    print('no seed of rank %d' % rank); sys.exit(1)
k = scored[rank][1]
dmin, smin, Vm, th0, ph0, Y = F[k]
Y = np.array(Y, complex)
json.dump({qi: dict(found_index=k, dmin=float(dmin), smin=float(smin), th0=[float(a) for a in th0], ph0=[float(a) for a in ph0],
                    Yre=Y.real.tolist(), Yim=Y.imag.tolist())}, open(sys.argv[3], 'w'))
print('seed index %d (rank %d) dmin %.3f smin %.3f |V| %.2f' % (k, rank, dmin, smin, Vm))
