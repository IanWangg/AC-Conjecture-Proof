#!/usr/bin/env python3
# Round 36, track peak (see research/round-36-peak.md).
import sys, collections, heapq
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import round36_peak_bott as B
from round36_peak_wh import wmin
fn = sys.argv[1]
C, N = B.load(fn)
def is_tor(w):
    m = wmin(w)[0]
    return len(m) in (7, 9) and len(set(m.lower())) == 2 and B.torus_P(m) is not None or len(m) in (7, 9)
# vertices: 'T' (torus skeleton: all torus components) and non-torus components
def vert(k): return 'T' if B.torus_P(C[k]['W']) else k
adj = collections.defaultdict(set)
for n, d in N.items():
    if d['comp'] < 0 or d['parent'] < 0: continue
    a = vert(N[d['parent']]['comp']); b = vert(d['comp'])
    if a != b: adj[a].add(b); adj[b].add(a)
ntorp = 0
for k, d in C.items():
    if vert(k) == 'T': continue
    if len(wmin(d['minw'])[0]) <= 9: adj[k].add('T'); adj['T'].add(k); ntorp += 1
seedcomps = set(vert(N[n]['comp']) for n, d in N.items() if d['parent'] < 0)
print('non-torus components', sum(1 for k in C if vert(k) != 'T'), 'adjacent to the skeleton (torus partner in the ball):', ntorp, 'seed components:', len(seedcomps))
def run(name, kap, Tlev):
    kap = dict(kap); kap['T'] = Tlev
    import itertools; cnt = itertools.count()
    b = {}; pq = []
    for s in seedcomps | {'T'}:
        b[s] = max(kap[s], Tlev); heapq.heappush(pq, (b[s], next(cnt), s))
    while pq:
        v, _, u = heapq.heappop(pq)
        if v > b.get(u, 1 << 30): continue
        for w in adj[u]:
            nv = max(v, kap[w])
            if nv < b.get(w, 1 << 30): b[w] = nv; heapq.heappush(pq, (nv, next(cnt), w))
    unreached = [k for k in kap if k not in b]
    viol = sorted([(b[v] - max(kap[v], Tlev), kap[v], b[v], v) for v in b if b[v] > max(kap[v], Tlev)], reverse=True)
    c0 = max([Tlev] + [t[2] for t in viol])
    hist = collections.Counter(t[0] for t in viol)
    print('%-6s skeleton level %d: families %d, violations %d, excess histogram %s, minimal consistent c0 = %d' % (name, Tlev, len(b), len(viol), dict(sorted(hist.items())), c0))
    return viol
kw = {k: len(d['W']) for k, d in C.items() if vert(k) != 'T'}
kk = {k: len(d['W']) + len(d['minw']) for k, d in C.items() if vert(k) != 'T'}
kmax = {k: max(len(d['W']), len(d['minw'])) for k, d in C.items() if vert(k) != 'T'}
v1 = run('WL', kw, 9)
v2 = run('kappa', kk, 41)
v3 = run('max', kmax, 9)
for t in v2[:12]:
    k = t[3]; print('   kappa violation: excess %d, kappa %d, bottleneck %d, comp %s W %s minw %s' % (t[0], t[1], t[2], k, C[k]['W'], C[k]['minw']))
for t in v1[:10]:
    k = t[3]; print('   WL violation: excess %d, WL %d, bottleneck %d, comp %s W %s minw %s' % (t[0], t[1], t[2], k, C[k]['W'], C[k]['minw']))
# distance from the skeleton in the family graph
dist = {'T': 0}; fr = ['T']
while fr:
    nf = []
    for u in fr:
        for w in adj[u]:
            if w not in dist: dist[w] = dist[u] + 1; nf.append(w)
    fr = nf
print('distance from the torus skeleton (families):', dict(sorted(collections.Counter(dist.values()).items())), 'unreached:', sum(1 for k in C if vert(k) != 'T' and k not in dist))
far = [k for k in dist if k != 'T' and dist[k] >= 2]
byWL = collections.Counter((len(C[k]['W']), dist[k]) for k in far)
print('families at distance >= 2 by (WL, distance):', sorted(byWL.items()))
for k in far[:8]: print('   far family', k, C[k]['W'], C[k]['minw'], 'dist', dist[k])
