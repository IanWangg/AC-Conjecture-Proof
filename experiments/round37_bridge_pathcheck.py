#!/usr/bin/env python3
"""Round 37, track bridge: independent check of explicit frozen paths (FCONNECT lines of round36_torus_open / round37_bridge_open).
A frozen step (W, s) -> (W, s') is valid iff s' (as a cyclic word up to inversion) is the cyclic reduction of a rotation of s^{+-1}
times a rotation of W^{+-1}.  Usage: python3 round37_bridge_pathcheck.py FILE_WITH_FCONNECT_LINES"""
import sys
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    o = []
    for c in w:
        if o and o[-1] == INV[c]: o.pop()
        else: o.append(c)
    return ''.join(o)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def inv(w): return ''.join(INV[c] for c in reversed(w))
def rots(w): return [w[i:] + w[:i] for i in range(len(w))] or ['']
def canon(w):
    w = cred(w); return min(rots(w) + rots(inv(w)))
def step_ok(W, a, b):
    cb = canon(b)
    for s in rots(cred(a)) + rots(inv(cred(a))):
        for r in rots(cred(W)) + rots(inv(cred(W))):
            if canon(s + r) == cb: return True
    return False
for line in open(sys.argv[1]):
    if not line.startswith('FCONNECT') or 'CONNECTED' not in line: continue
    p = line.split(); W = p[2]; a = p[4]; b = p[6]
    path = line.split(':', 2)[2].split()
    ok = canon(path[0]) == canon(a) and canon(path[-1]) == canon(b) and all(step_ok(W, path[i], path[i + 1]) for i in range(len(path) - 1))
    print('W', W, 'from', a[:20] + '...', 'to', b, 'steps', len(path) - 1, 'max partner length', max(len(cred(q)) for q in path), 'VALID' if ok else 'INVALID')
