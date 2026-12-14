#!/usr/bin/env python3
"""Round 35, track closure: classes met in more than one double coset D F mu(Stab W) (different frozen families of one
frozen relator W with incompatible frames).  Usage: python3 round35_closure_multidc.py SIGFILE [NSHOW]"""
import sys, collections
fn = sys.argv[1]
C = collections.defaultdict(list); N = {}
for line in open(fn):
    if line.startswith('C '):
        p = line.split()
        comp, W, s = int(p[1]), p[2], p[3]
        d = dict(zip(p[4::2], p[5::2]))
        C[W].append((comp, s, int(d['size']), d['coset'], d['dcoset2'], int(d['node'])))
    elif line.startswith('N '):
        p = line.split()
        N[int(p[1])] = (int(p[3]), int(p[5]), p[6], p[7], p[9], int(p[11]), int(p[13]))
multi = {W: v for W, v in C.items() if len(set(x[4] for x in v)) > 1}
print('# classes', len(C), 'multi-double-coset classes', len(multi))
wl = collections.Counter(len(W) for W in multi)
print('# WL of multi classes', sorted(wl.items()))
ncomp = collections.Counter(len(v) for v in multi.values())
print('# components per multi class', sorted(ncomp.items()))
kinds = collections.Counter()
for W, v in sorted(multi.items(), key=lambda t: (len(t[0]), t[0]))[: int(sys.argv[2]) if len(sys.argv) > 2 else 20]:
    print('W', W, len(W))
    for comp, s, size, cos, dc, node in v:
        k = N.get(node)
        print('   comp', comp, 's', s, len(s), 'size', size, 'coset', cos, 'dc', dc, 'node', node, 'kind/depth', k[0] if k else '?', k[1] if k else '?')
