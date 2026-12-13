#!/usr/bin/env python3
"""Round 33, track bridge4: independent check of a frozen path (written separately from the C++ tools).

A frozen path for the frozen relator W is a list of cyclic words s_0, ..., s_k such that each s_{i+1} is (up to
rotation and inversion) the cyclic reduction of rot(s_i)^{+-1} * rot(W)^{+-1}, i.e. s_{i+1} = s_i * (g W^{+-1} g^-1)
up to conjugation, for a suitable conjugator g.  Then s_k ~ s_0^{+-1} in G_W = <x,y | W>, so (s_0, W) ~AC (s_k, W)
(one AC move per step; Round 30 Lemma D(a)).  Usage: round33_bridge4_pathcheck.py W s_0 s_1 ... s_k
"""
import sys
def inv(w): return w[::-1].swapcase()
def cyc(w):
    o = []
    for c in w:
        if o and o[-1] == c.swapcase(): o.pop()
        else: o.append(c)
    w = ''.join(o)
    while len(w) >= 2 and w[0] == w[-1].swapcase(): w = w[1:-1]
    return w
def rots(w): return [w[i:] + w[:i] for i in range(max(1, len(w)))]
def same_cyclic(a, b):
    a, b = cyc(a), cyc(b)
    return len(a) == len(b) and (b in (a + a) or inv(b) in (a + a))
def step_ok(W, s, t):
    for sv in (s, inv(s)):
        for rs in rots(sv):
            for wv in (W, inv(W)):
                for rw in rots(wv):
                    if same_cyclic(rs + rw, t): return True
    return False
W, path = sys.argv[1], sys.argv[2:]
ok = all(step_ok(W, path[i], path[i + 1]) for i in range(len(path) - 1))
print("PATHCHECK", "valid" if ok else "INVALID", "W", W, "steps", len(path) - 1, "from", path[0], "to", path[-1])
