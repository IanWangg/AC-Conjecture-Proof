#!/usr/bin/env python3
"""Round 24 (literature track): independent second check of Proposition 1
(MMS02 Theorem 1.4 is false as printed).  Standard library only; shares no code with
round24_literature_mms_check.py.  The images are hard-coded in cycle notation on {0,..,4}:
    x -> (2 3 4),  y -> (1 2 3),  z -> (0 2 1),   composition (fg)(i) = f(g(i)).
Checks that r1 = x^-1 z [[y^-1,x^-1],z],  r2 = y^-1 x [[y^-1,x^-1],z^-1][z^-1,x]
and w = x y x y^-2 map to the identity, and that the images generate a group of order 60
consisting of even permutations (= A5).  Hence <x,y,z | r1, r2, w> maps onto A5.
Usage: python3 round24_literature_a5_witness_check.py
"""


def cyc(*cs):
    p = list(range(5))
    for c in cs:
        for k in range(len(c)):
            p[c[k]] = c[(k + 1) % len(c)]
    return tuple(p)


def comp(f, g):
    return tuple(f[g[i]] for i in range(5))


def inv(f):
    r = [0] * 5
    for i, v in enumerate(f):
        r[v] = i
    return tuple(r)


IMG = {'x': cyc((2, 3, 4)), 'y': cyc((1, 2, 3)), 'z': cyc((0, 2, 1))}
IMG.update({k.upper(): inv(v) for k, v in list(IMG.items())})


def ev(word):
    r = tuple(range(5))
    for c in word:
        r = comp(r, IMG[c])
    return r


def winv(s):
    return ''.join(c.swapcase() for c in reversed(s))


def comm(a, b):
    return a + b + winv(a) + winv(b)


C = comm('Y', 'X')
R1 = 'X' + 'z' + comm(C, 'z')
R2 = 'Y' + 'x' + comm(C, 'Z') + comm('Z', 'x')
W = 'xyxYY'
E = tuple(range(5))
G, frontier = {E}, [E]
while frontier:
    nxt = []
    for g in frontier:
        for s in 'xyz':
            h = comp(g, IMG[s])
            if h not in G:
                G.add(h)
                nxt.append(h)
    frontier = nxt
even = all(sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0 for p in G)
res = {'r1': ev(R1) == E, 'r2': ev(R2) == E, 'w': ev(W) == E, 'order': len(G), 'all_even': even}
print(res)
assert res == {'r1': True, 'r2': True, 'w': True, 'order': 60, 'all_even': True}
print('OK: <x,y,z | r1, r2, xyxy^-2> maps onto A5')
