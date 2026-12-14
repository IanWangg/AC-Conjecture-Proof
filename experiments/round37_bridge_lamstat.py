# Round 37, track bridge.  lambda statistics of an exact-slice dump (round37_bridge_open.cpp, DUMPSLICE): for every non-torus word w
# of WL <= WLMAX, lambda = minimal total length of the Aut-orbit of the pair (T, w) (round36_peak_wh.pairmin).
# Usage: python3 experiments/round37_bridge_lamstat.py SLICEDUMP T WLMAX   (T = x^7y^2 = xxxxxxxyy or x^5y^2 = xxxxxyy)
import sys, collections
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round36_peak_wh import pairmin, wmin, ccanon
fn, T, WLMAX = sys.argv[1], sys.argv[2], int(sys.argv[3])
h = collections.Counter(); hl = collections.Counter()
for line in open(fn):
    w, tag = line.split()
    if tag == 'T' or int(tag) > WLMAX: continue
    lam = pairmin(T, w)[0]; h[lam - int(tag)] += 1; hl[lam] += 1
print(fn, 'WL <=', WLMAX, 'lambda - WL:', dict(sorted(h.items())), ' lambda:', dict(sorted(hl.items())))
