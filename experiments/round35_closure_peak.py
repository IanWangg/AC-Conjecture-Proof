#!/usr/bin/env python3
"""Round 35, track closure: WL peaks.  For two --sig files of round35_closure_open.cpp (bwl b and a larger bwl) list the
classes of WL <= b present only in the larger run and, for each, the smallest (over its nodes) maximum WL of a frozen relator
on its BFS-tree chain.  Usage: python3 round35_closure_peak.py SIG_SMALL SIG_BIG b"""
import sys, collections
def load(fn):
    N = {}; cls = set()
    for line in open(fn):
        if line.startswith('N '):
            p = line.split()
            N[int(p[1])] = dict(kind=int(p[3]), depth=int(p[5]), W=p[6], s=p[7], comp=int(p[11]), parent=int(p[13]))
            cls.add(p[6])
    return N, cls
small, big, bw = sys.argv[1], sys.argv[2], int(sys.argv[3])
Ns, cs = load(small); Nb, cb = load(big)
new = [n for n, d in Nb.items() if len(d['W']) <= bw and d['W'] not in cs]
newcls = sorted(set(Nb[n]['W'] for n in new), key=len)
print('new classes of WL <=', bw, ':', len(newcls))
# for each new class: the minimum over its nodes of the max WL along the parent chain
for W in newcls:
    best = None
    for n in new:
        if Nb[n]['W'] != W: continue
        chain = []; m = n
        while m >= 0:
            chain.append(Nb[m]); m = Nb[m]['parent']
        mx = max(len(c['W']) for c in chain)
        if best is None or mx < best[0]: best = (mx, [ (len(c['W']), c['kind'], c['depth']) for c in chain[::-1]])
    print(len(W), W, 'min over nodes of max WL along chain', best[0], 'chain (WL,kind,depth):', best[1])
