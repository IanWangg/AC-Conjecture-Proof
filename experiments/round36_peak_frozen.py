#!/usr/bin/env python3
"""Round 36, track peak: independent frozen-family search (own implementation).  States: cyclic words s (up to
rotation and inversion); moves s -> cred(rot_i(s) rot_j(W^e)), |s'| <= L (the elementary AC moves keeping W).
connect(W, a, b, L, budget): bidirectional BFS; returns distance or -1 (not found within the bounds: proves nothing)."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from round36_peak_wh import cred, ccanon, inv

def rots(w): return [w[i:] + w[:i] for i in range(len(w))] or ['']

def nbrs(W, s, L):
    out = set()
    Ws = rots(W) + rots(inv(W))
    for si in rots(s):
        for wj in Ws:
            o = cred(si + wj)
            if len(o) <= L: out.add(ccanon(o))
    return out

def connect(W, a, b, L, budget=200000):
    a = ccanon(a); b = ccanon(b)
    if a == b: return 0
    da = {a: 0}; db = {b: 0}; fa = [a]; fb = [b]
    while fa and fb and len(da) + len(db) < budget:
        if len(fa) <= len(fb):
            nf = []
            for s in fa:
                for t in nbrs(W, s, L):
                    if t in db: return da[s] + 1 + db[t]
                    if t not in da: da[t] = da[s] + 1; nf.append(t)
            fa = nf
        else:
            nf = []
            for s in fb:
                for t in nbrs(W, s, L):
                    if t in da: return db[s] + 1 + da[t]
                    if t not in db: db[t] = db[s] + 1; nf.append(t)
            fb = nf
    return -1

def ball(W, a, L, budget=100000):
    a = ccanon(a); seen = {a}; fr = [a]
    while fr and len(seen) < budget:
        nf = []
        for s in fr:
            for t in nbrs(W, s, L):
                if t not in seen: seen.add(t); nf.append(t)
        fr = nf
    return seen
