# Round 37, track bridge.  Families at distance >= 2 from the torus skeleton in a Round 35 closure sig file (family graph with
# all torus components collapsed to one vertex T; a family with a partner of WL <= 9 counts as adjacent to T).
# Usage: python3 experiments/round37_bridge_far.py SIGFILE > far_b30.txt   (SIGFILE = Round 35 sig_e562_b30_L32.txt)
import sys, collections
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round36_peak_bott as B
from round36_peak_wh import wmin
C, N = B.load(sys.argv[1])
coset = {}
for line in open(sys.argv[1]):
    if line.startswith('C '):
        p = line.split(); coset[int(p[1])] = p[p.index('coset') + 1]
def vert(k): return 'T' if B.torus_P(C[k]['W']) else k
adj = collections.defaultdict(set)
for n, d in N.items():
    if d['comp'] < 0 or d['parent'] < 0: continue
    a = vert(N[d['parent']]['comp']); b = vert(d['comp'])
    if a != b: adj[a].add(b); adj[b].add(a)
nadj = 0
for k, d in C.items():
    if vert(k) == 'T': continue
    if len(wmin(d['minw'])[0]) <= 9: adj[k].add('T'); adj['T'].add(k); nadj += 1
dist = {'T': 0}; fr = ['T']
while fr:
    nf = []
    for u in fr:
        for w in adj[u]:
            if w not in dist: dist[w] = dist[u] + 1; nf.append(w)
    fr = nf
far = [k for k in C if vert(k) != 'T' and dist.get(k, 99) >= 2]
print('# non-torus', sum(1 for k in C if vert(k) != 'T'), 'adjacent', nadj, 'far', len(far), file=sys.stderr)
for k in sorted(far):
    print(k, C[k]['W'], C[k]['minw'], coset[k], dist.get(k, 99), len(wmin(C[k]['W'])[0]))
