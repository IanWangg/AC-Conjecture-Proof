#!/usr/bin/env python3
"""Round 36, track peak: test candidate complexities c for the peak-reduction property on the explored family graph
of a --sig file of round35_closure_open.cpp.

Graph (incidence graph Gamma+ restricted to the explored data): vertices = components (frozen families, 'C' lines) and
nodes (switch states, 'N' lines); node n is adjacent to its own component comp(n) and to comp(parent(n)).  Torus
re-entry nodes (kind 1) are states whose torus relator is frozen; they are treated like the others.  Seeds: nodes with
parent -1.

For a complexity c (on components and nodes) the bottleneck b(v) = min over explored paths from a seed of the max of c
along the path is computed (Dijkstra with max).  PR(c, c0) implies b(v) <= max(c(v), c0, c(seeds)) for every vertex v
(the Lean theorem peak_reduction); here b is computed in a subgraph, so b_explored >= b_true: a vertex with
b_explored(v) <= max(c(v), c0) is consistent; a violation is a real refutation only if every path inside the region
c <= max(c(v), c0) lies in the explored region (true for c = WL of the frozen relator, relative to the frozen length cap L).

Complexities (all Aut-invariant):
  wl      c(comp) = WL(W);                 c(node) = min(WL(W), WL(s))           [R35's WL-led complexity]
  wl2     c(comp) = 2 WL(W) + 1;           c(node) = 2 min(WL(W), WL(s))         [tie-broken version]
  lam     c(comp) = min lambda over the known states of the component; c(node) = lambda(W, s)  (lambda = Gersten
          minimal total length of the pair)
  lamw    c(comp) = WL(W) + min WL(partner) over known states;  c(node) = WL(W) + WL(s)
Usage: python3 round36_peak_bott.py SIGFILE [complexity ...]"""
import sys, heapq, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import wmin, pairmin

def load(fn):
    C = {}; N = {}
    for line in open(fn):
        if line.startswith('C '):
            p = line.split(); C[int(p[1])] = dict(W=p[2], minw=p[3], node=int(p[p.index('node') + 1]))
        elif line.startswith('N '):
            p = line.split()
            N[int(p[1])] = dict(kind=int(p[3]), depth=int(p[5]), W=p[6], s=p[7], comp=int(p[11]), parent=int(p[13]))
    return C, N

_wl = {}
def WL(w):
    if w not in _wl: _wl[w] = len(wmin(w)[0])
    return _wl[w]
_lam = {}
def LAM(W, s):
    k = (W, s)
    if k not in _lam: _lam[k] = pairmin(W, s)[0]
    return _lam[k]

def graph(C, N):
    adj = collections.defaultdict(set)
    for n, d in N.items():
        if d['comp'] < 0: continue
        adj[('N', n)].add(('C', d['comp'])); adj[('C', d['comp'])].add(('N', n))
        if d['parent'] >= 0:
            pc = N[d['parent']]['comp']
            adj[('N', n)].add(('C', pc)); adj[('C', pc)].add(('N', n))
    return adj

def complexity(name, C, N):
    c = {}
    # states known in each component: entry nodes (comp = X) and exit nodes (comp(parent) = X): as pairs in X's frame
    # we only know exact pairs for entries (W_X, s) and the minw state (W_X, minw); exits are pairs in the child's frame,
    # which are Aut-images of states of X: lambda and WL are Aut-invariant, so they can be used.
    states = collections.defaultdict(list)
    for n, d in N.items():
        if d['comp'] < 0: continue
        states[d['comp']].append((d['W'], d['s']))
        if d['parent'] >= 0: states[N[d['parent']]['comp']].append((d['W'], d['s']))
    for k, d in C.items(): states[k].append((d['W'], d['minw']))
    for n, d in N.items():
        W, s = d['W'], d['s']
        if name == 'wl': c[('N', n)] = min(WL(W), WL(s))
        elif name == 'wl2': c[('N', n)] = 2 * min(WL(W), WL(s))
        elif name == 'lam': c[('N', n)] = LAM(W, s)
        elif name == 'lamw': c[('N', n)] = WL(W) + WL(s)
    for k, d in C.items():
        W = d['W']
        if name == 'wl': c[('C', k)] = WL(W)
        elif name == 'wl2': c[('C', k)] = 2 * WL(W) + 1
        elif name == 'lam': c[('C', k)] = min(LAM(a, b) for a, b in states[k])
        elif name == 'lamw': c[('C', k)] = WL(W) + min(WL(b) if a == W else WL(a) for a, b in states[k])
    return c

def bottleneck(adj, c, seeds):
    b = {}; pq = []
    for s in seeds: b[s] = c[s]; heapq.heappush(pq, (c[s], s))
    while pq:
        v, u = heapq.heappop(pq)
        if v > b.get(u, 1 << 30): continue
        for w in adj[u]:
            nv = max(v, c[w])
            if nv < b.get(w, 1 << 30): b[w] = nv; heapq.heappush(pq, (nv, w))
    return b

if __name__ == '__main__':
    fn = sys.argv[1]; names = sys.argv[2:] or ['wl', 'wl2', 'lamw', 'lam']
    C, N = load(fn); adj = graph(C, N)
    seeds = [('N', n) for n, d in N.items() if d['parent'] < 0 and d['comp'] >= 0]
    print('file', fn, 'components', len(C), 'nodes', len(N), 'seeds', len(seeds))
    for name in names:
        c = complexity(name, C, N)
        b = bottleneck(adj, c, seeds)
        cseed = max(c[s] for s in seeds)
        exc = collections.Counter(); worst = []
        for v in b:
            e = b[v] - max(c[v], cseed)
            if e > 0: exc[e] += 1; worst.append((e, c[v], v))
        # smallest c0 >= cseed with b(v) <= max(c(v), c0) for all v
        c0 = max([cseed] + [b[v] for v in b if b[v] > max(c[v], cseed)])
        print('complexity %-5s seeds max %d | vertices with b(v) > max(c(v), c_seed): %d, excess histogram %s | minimal consistent c0 = %d'
              % (name, cseed, sum(exc.values()), dict(sorted(exc.items())), c0))
        # violations above various levels
        for lev in sorted(set([cseed] + list(range(cseed, c0 + 1, max(1, (c0 - cseed) // 6 or 1))))):
            nv = sum(1 for v in b if b[v] > max(c[v], lev))
            print('    c0 = %d: vertices violating b(v) <= max(c(v), c0): %d' % (lev, nv))
        worst.sort(reverse=True)
        for e, cv, v in worst[:5]:
            d = C[v[1]] if v[0] == 'C' else N[v[1]]
            print('    worst: excess %d, c(v) %d, b(v) %d, %s %s' % (e, cv, b[v], v, d['W']))

# ---------------------------------------------------------------- family-normal-form complexity (kappa)
def gbar_len(P, s):
    """cyclically reduced syllable length of the image of the cyclic word s in Gbar = <a,b | a^P, b^2> (x->a, y->b)"""
    syl = []
    for ch in s:
        g = 0 if ch in 'xX' else 1; e = 1 if ch in 'xy' else -1
        if syl and syl[-1][0] == g: syl[-1][1] += e
        else: syl.append([g, e])
    # reduce exponents and merge cyclically
    def norm(sy):
        out = []
        for g, e in sy:
            m = P if g == 0 else 2
            e %= m
            if e == 0: continue
            if out and out[-1][0] == g:
                out[-1][1] = (out[-1][1] + e) % m
                if out[-1][1] == 0: out.pop()
            else: out.append([g, e])
        return out
    sy = norm(syl)
    changed = True
    while changed and len(sy) >= 2:
        changed = False
        if sy[0][0] == sy[-1][0]:
            g = sy[0][0]; m = P if g == 0 else 2
            e = (sy[0][1] + sy[-1][1]) % m
            sy = sy[1:-1] + ([[g, e]] if e else [])
            sy = norm(sy); changed = True
    return len(sy)

def torus_P(W):
    # W canonical torus word x^P y^2 as printed by open35 (xxxxxyy, xxxxxxxyy)
    if set(W) <= set('xy') and W.count('y') == 2 and W.endswith('yy') and W.startswith('x'): return W.count('x')
    return None

def kappa(C, N):
    fam = {}
    for k, d in C.items():
        W = d['W']; P = torus_P(W)
        if P: fam[k] = P + 2 + gbar_len(P, d['minw'])
        else: fam[k] = len(W) + len(d['minw'])
    c = {}
    for k in C: c[('C', k)] = 2 * fam[k] + 1
    for n, d in N.items():
        if d['comp'] < 0: continue
        a = fam[d['comp']]
        b = fam[N[d['parent']]['comp']] if d['parent'] >= 0 else a
        c[('N', n)] = 2 * min(a, b)
    return c, fam

def report(name, c, adj, seeds, C, N):
    b = bottleneck(adj, c, seeds)
    cseed = max(c[s] for s in seeds)
    viol = [(b[v] - max(c[v], cseed), c[v], v) for v in b if b[v] > max(c[v], cseed)]
    c0 = max([cseed] + [b[v] for v in b if b[v] > max(c[v], cseed)])
    print('complexity %s: seeds max %d, violations %d, minimal consistent c0 %d' % (name, cseed, len(viol), c0))
    return b

if __name__ == '__main__' and 'kappa' in sys.argv[2:]:
    pass
