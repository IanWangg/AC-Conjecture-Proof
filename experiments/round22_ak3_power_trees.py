"""Necessary spherical consequences allowing degree-two covers of an operation pair of pants.

Signed index 2*j-1 is wire j and 2*j is its square.  A trivial gluing of a
boundary to the consecutive powers of one element also gives (U,U,-U^2).
"""
from itertools import product
from functools import lru_cache
from collections import defaultdict,Counter
import argparse,json
from pathlib import Path
from round22_ak3_menu import menu,census,signed_expansion
from round22_ak3_shared import necklace,inverse,receivers
def powered(v):
    return (abs(v)+1)*(1 if v>0 else -1)
def faces(mode,first,signs):
    slots=[1,3];base=[]
    for j,(i,s) in enumerate(zip(receivers(mode,first),signs),3):
        wire=2*j-1;f=(slots[i],s*slots[1-i],-wire);slots[i]=wire;base.append(f)
    all_=list(base)
    for f in base:
        for i in range(3):
            u,v,w=f[i:]+f[:i];all_.append((u,u,powered(v),powered(w)))
    # Algebraic multiplication within the cyclic subgroup of a single wire.
    for u in range(5,2*(len(signs)+2)-1,2):all_.append((u,u,-powered(u)))
    return [f for face in all_ for f in (face,tuple(-t for t in face))]
def valid_tree(tree,available,term):
    if isinstance(tree,int):
        assert abs(tree) in term;return tree,[tree]
    root,parts=tree;children=[];labels=[]
    for sub in parts:
        c,ls=valid_tree(sub,available,term);children.append(c);labels+=ls
    assert tuple(sorted([-root,*children])) in available
    return root,labels
@lru_cache(maxsize=300)
def trees(mode,first,signs,limit,Pcap):
    F=faces(mode,first,signs);last=2*(len(signs)+2)-1;term={1,2,3,4,last,last+1}
    rules=defaultdict(set)
    for f in F:
        for i,t in enumerate(f):rules[-t].add(tuple(sorted(f[:i]+f[i+1:])))
    # A terminal may be used as a leaf, never expanded in the interior.
    levels={}
    for u in rules:
        levels[u]=[{} for _ in range(limit+1)]
        if abs(u) in term:levels[u][1][(u,)]=u
    basekeys=sorted(rules)
    def pieces(n,k):
        if k==1:return [(n,)] if n else []
        return [(j,)+v for j in range(1,n-k+2) for v in pieces(n-j,k-1)]
    for n in range(2,limit):
        for v in basekeys:
            if abs(v) in term:continue
            for ch in rules[v]:
                for sizes in pieces(n,len(ch)):
                    if any(j>1 and abs(x) in term for x,j in zip(ch,sizes)):continue
                    if any(not levels[x][j] for x,j in zip(ch,sizes)):continue
                    for tup in product(*(levels[x][j].items() for x,j in zip(ch,sizes))):
                        labels=tuple(sorted(k for ls,_ in tup for k in ls))
                        if sum(abs(t)>=last for t in labels)>Pcap:continue
                        if labels in levels[v][n]:continue
                        # Any opposite pair in a terminal-only subvector may
                        # be retained; dominance is only used on complete trees.
                        levels[v][n][labels]=(v,tuple(z for _,z in tup))
    out={}
    for f in F:
        if not any(t in (-last,-last-1) for t in f):continue
        for n in range(len(f),limit+1):
            for sizes in pieces(n,len(f)):
                if any(j>1 and abs(t) in term for j,t in zip(sizes,f)):continue
                if any(not levels[t][j] for t,j in zip(f,sizes)):continue
                for combo in product(*(levels[t][j].items() for t,j in zip(f,sizes))):
                    ls=tuple(sorted(k for a,_ in combo for k in a))
                    if ls in out or sum(abs(t)>=last for t in ls)>Pcap:continue
                    if not any(abs(t)%2==0 for t in ls):continue
                    out[ls]=[z for _,z in combo]
    return out
def select(pair,mode,first,signs,P,limit,Pcap,keep):
    last=2*(len(signs)+2)-1;words={1:pair[0],3:pair[1],last:P};words.update({a+1:s+s for a,s in list(words.items())})
    words.update({-a:inverse(w) for a,w in list(words.items())})
    out=[];seen=set()
    for labels,tree in trees(mode,first,tuple(signs),limit,Pcap).items():
        ls=Counter(labels)
        if sum((1 if t<0 else -1)*(1 if abs(t)==last else 2)*n for t,n in ls.items() if abs(t)>=last)<=0:continue
        # Remove only from the *selection score*. All boundary labels, including
        # inverse pairs, are passed literally to the decision.
        cancellation=sum(min(n,ls[-t]) for t,n in ls.items() if t>0)
        ws=tuple(sorted(necklace(words[t]) for t in labels))
        if ws in seen:continue
        seen.add(ws);out.append(((len(ws),cancellation,sum(map(len,ws))),ws,tree))
    return sorted(out,key=lambda x:x[0])[:keep]
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mode');ap.add_argument('signs');ap.add_argument('cap',type=int);a=ap.parse_args()
    z=trees(a.mode,0,tuple(1 if s=='+' else -1 for s in a.signs),a.cap,2);print(len(z))
