"""Bound the Euler genus allowing either orientability and independent cuff orientations."""
from functools import lru_cache
from itertools import product
from round23_ak3_genus import solve as orient
from round22_ak3_shared import necklace,inverse
import sys
def solve(ws,k):
    if k<0:return False
    return calc(tuple(sorted(min(w,necklace(inverse(w))) for w in filter(None,map(necklace,ws)))),k)
@lru_cache(None)
def calc(ws,k):
    if not ws:return True
    txt=''.join(ws).lower()
    if txt.count('x')%2 or txt.count('y')%2:return False
    if not k:
        return any(orient((ws[0],)+tuple(inverse(w) if b else w for b,w in zip(s,ws[1:])),0)
                   for s in product((0,1),repeat=len(ws)-1))
    _,i,j=min((txt.count(c.lower()),i,j) for i,w in enumerate(ws) for j,c in enumerate(w))
    w=ws[i][j:]+ws[i][:j];c=w[0];other=ws[:i]+ws[i+1:]
    for h,u in enumerate(other):
        for z in (u,inverse(u)):
            for t,d in enumerate(z):
                if d==c.swapcase() and solve(other[:h]+other[h+1:]+(w[1:]+z[t+1:]+z[:t],),k):return True
    for t,d in enumerate(w[1:],1):
        a,b=w[1:t],w[t+1:]
        if d==c and solve((*other,a+inverse(b)),k-1):return True
        if d!=c.swapcase():continue
        if solve((*other,a,b),k-2):return True
        for v in range(1<<len(other)):
            u=[s for j,s in enumerate(other) if v>>j&1]+[a];z=[s for j,s in enumerate(other) if not (v>>j&1)]+[b]
            for l in range(k+1):
                if solve(u,l) and solve(z,k-l):return True
    return False
if __name__=='__main__':print(int(solve(sys.argv[2:],int(sys.argv[1]))))
