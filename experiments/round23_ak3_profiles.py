"""Propagate multiplicities backwards through shared definitions, optionally permitting twisted pairs."""
from functools import lru_cache
from itertools import product
from collections import Counter
from round23_ak3_handles import compressed
from round23_ak3_six import universe

@lru_cache(None)
def collapse(mode,first,s,tags):
    seq=[];ids=[0,1]
    for j,t in enumerate(s):
        r=first^(mode[min(j,len(mode)-1)]=='B');a,b=ids[r],ids[1-r]
        ids[r]=j+2;seq.append((a,b,t))
    states={((ids[r],1),):{(0,False)}}
    for j in reversed(range(len(s))):
        parent=j+2;a,b,t=seq[j];nxt={}
        for key,opts in states.items():
            c=Counter(key);x=c.pop((parent,1),0);y=c.pop((parent,-1),0)
            for opp in range(min(x,y)+1):
                for pp in range((x-opp)//2+1 if tags else 1):
                    for nn in range((y-opp)//2+1 if tags else 1):
                        drops=pp+nn+opp
                        local={(g+drops,tw or (pp+nn>0)) for g,tw in opts if g+drops<=3}
                        if not local:continue
                        h=c.copy()
                        for sign,k in ((1,x-opp-2*pp),(-1,y-opp-2*nn)):
                            if k:
                                h[a,sign]+=k;h[b,sign*t]+=k
                        q=tuple(sorted(h.elements()));nxt.setdefault(q,set()).update(local)
        states=nxt
    ret=set()
    for k,opts in states.items():
        h=Counter(k)
        for g,tw in opts:
            if g:ret.add((g,tw,h[0,1],h[0,-1],h[1,1],h[1,-1]))
    return ret
def cross_profiles():
    out={}
    for q,ls in universe().items():
        a,b,p,_,_=q.split()
        for m,r,k,f,signs in ls:
            for sig in signs:
                s=tuple(1 if c=='+' else -1 for c in sig)
                z=collapse(m,f,s,True)
                assert sorted((g,x,X,y,Y) for g,t,x,X,y,Y in z if not t)==compressed(m,f,s)
                for g,t,x,X,y,Y in z:
                    if t:
                        cq=' '.join(map(str,(a,b,p,x+X,y+Y,2*g)))
                        out.setdefault(cq,set()).add((m,r,f,sig))
    return out
if __name__=='__main__':
    z=cross_profiles();print(len(z),Counter((int(q.split()[5]),sum(map(int,q.split()[3:5]))) for q in z))
