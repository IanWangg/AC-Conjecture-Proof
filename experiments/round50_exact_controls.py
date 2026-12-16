import sys, collections
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round50_exact_ring as RG
from round47_exact_wordlib import Rel
cnt = collections.Counter()
_so, _tl = RG.sectors_ok, RG.two_layer
def so(*a, **k):
    r = _so(*a, **k); cnt['sector:' + str(r)] += 1; return r
def tl(*a, **k):
    r = _tl(*a, **k); cnt['twolayer:' + str(r)] += 1; return r
RG.sectors_ok, RG.two_layer = so, tl
for ln in open('/home/user/ac-conjecture-proof/results/round46_exact_validate.txt'):
    if not ln.startswith('PAIR'): continue
    f = ln.split()
    if '2P2<n' not in f[1]: continue
    W = f[f.index('W') + 1]; u = f[f.index('u') + 1]; v = f[f.index('v') + 1]; R = Rel(W)
    if not (R.c7() and not R.p3()): continue
    before = dict(cnt)
    st, info = RG.analyse(W, u, v, sigma=2)
    print(st, W, u, v, {k: cnt[k] - before.get(k, 0) for k in cnt if cnt[k] - before.get(k, 0)}, flush=True)
print('TOTAL', dict(cnt))
