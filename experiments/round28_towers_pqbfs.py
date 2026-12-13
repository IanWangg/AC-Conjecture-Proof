"""Round 28 (towers): BFS over AC moves (inv, mul, conj by a letter) with a length cap, from a pair to (x, y).
Used to find the 4-move path (Y, Xy) -> (x, y) behind TowersBS34.pqBS34.  Usage: python3 -B experiments/round28_towers_pqbfs.py U0 U1"""
import sys
from collections import deque
INV = {'x':'X','X':'x','y':'Y','Y':'y'}
def fr(w):
    st=[]
    for c in w:
        if st and st[-1]==INV[c]: st.pop()
        else: st.append(c)
    return ''.join(st)
def inv(w): return ''.join(INV[c] for c in reversed(w))
def moves(pair):
    for i in (0,1):
        j=1-i
        yield ('inv',i), tuple(fr(inv(pair[i])) if k==i else pair[k] for k in (0,1))
        yield ('mul',i,j), tuple(fr(pair[i]+pair[j]) if k==i else pair[k] for k in (0,1))
        for g in 'xXyY':
            yield ('conj',i,g), tuple(fr(g+pair[i]+INV[g]) if k==i else pair[k] for k in (0,1))
def bfs(start, target, maxlen=6):
    start=tuple(start); target=tuple(target)
    prev={start:None}; dq=deque([start])
    while dq:
        p=dq.popleft()
        if p==target:
            path=[]
            while prev[p] is not None:
                q,m=prev[p]; path.append(m); p=q
            return path[::-1]
        for m,q in moves(p):
            if max(len(q[0]),len(q[1]))<=maxlen and q not in prev:
                prev[q]=(p,m); dq.append(q)
print(bfs(sys.argv[1:3], ('x','y')))
