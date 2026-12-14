#!/usr/bin/env python3
"""Round 39, track census: shortest word g with g u g^-1 = b^2 in the image of L = <a,b | a^2, u^5, v^2> in
Sym(12) x Sym(12) (the PSL(2,11) action of round39_census_bderiv.py and the C2 x A6 action of
round39_census_ord10.g), by breadth-first search over the image.  Output: conjugator aBabaBBa, which
experiments/round39_census_rsproof.py then certifies in L itself.
Usage: python3 -I experiments/round39_census_ub2search.py
"""
from collections import deque
def perm_from(lst): return tuple(x-1 for x in lst)
A1 = perm_from([2,1,5,7,3,9,4,11,6,12,8,10]); B1 = perm_from([1,3,6,2,5,8,10,4,7,11,12,9])
A2 = (1,0,4,6,2,7,3,5,10,11,8,9); B2 = (1,3,0,7,8,2,5,10,4,6,11,9)
def inv(p):
    q=[0]*len(p)
    for i,x in enumerate(p): q[x]=i
    return tuple(q)
def mul(p, q):  # first p then q (right action)
    return tuple(q[x] for x in p)
# combined permutation on 24 points
A = A1 + tuple(12 + x for x in A2); B = B1 + tuple(12 + x for x in B2)
Bi = inv(B); E = tuple(range(24))
gen = {'a': A, 'b': B, 'B': Bi}
def wordperm(w):
    r = E
    for c in w: r = mul(r, gen[c])
    return r
U = wordperm('Bababa'); B2p = wordperm('bb')
# want g with g u g^-1 = b^2 as words acting on the right: perm(g u g^-1) = perm(g)^... ; just test via words
# BFS over elements h = perm(g); condition: perm(g) * U * perm(g)^-1 == B2p  (right action composition)
seen = {E: ''}
dq = deque([E])
res = None
while dq:
    h = dq.popleft()
    w = seen[h]
    if mul(mul(h, U), inv(h)) == B2p:
        res = w; break
    for c in 'abB':
        nh = mul(h, gen[c])
        if nh not in seen:
            seen[nh] = w + c
            dq.append(nh)
print("image order explored:", len(seen), "conjugator:", res)
