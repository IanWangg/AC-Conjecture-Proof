"""Enumerate marked surface images at one rim site, including separating returns."""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import product
import argparse,json
from round22_ak3_rim_atlas import RimAtlas
from round22_ak3_atlas import extend,signature,sew,root_of,Pinch,execute
from round22_ak3_shared import necklace,conjugator,conjugate,inverse,reduce
from round22_ak3_menu import exponents
from round22_ak3_branch import forced
from round22_ak3_disks_collect import dump,digest
def parts(ws,i,p,d,mask):
    w=ws[i];r=w[p:]+w[:p];a,b=r[1:d],r[d+1:];rest=list(ws[:i])+list(ws[i+1:])
    A=[v for k,v in enumerate(rest) if mask>>k&1];B=[v for k,v in enumerate(rest) if not(mask>>k&1)]
    return tuple(sorted(A+[necklace(a)])),tuple(sorted(B+[necklace(b)])),a,b,r
def candidates(ws,i,p):
    r=ws[i][p:]+ws[i][:p];rest=list(ws[:i])+list(ws[i+1:]);groups=defaultdict(list)
    for j,s in enumerate(rest):groups[s].append(j)
    bins=defaultdict(list)
    for nums in product(*(range(len(js)+1) for js in groups.values())):
        where=[k for n,js in zip(nums,groups.values()) for k in js[:n]]
        if len(where) in (0,len(rest)):continue
        x,y=exponents(''.join(rest[k] for k in where));bins[-x,-y].append(sum(1<<k for k in where))
    for d,c in enumerate(r[1:],1):
        if c==r[0].swapcase():
            for mask in bins[exponents(r[1:d])]:yield [d,mask]
def aligned(ws,st,raw,extra):
    for j,u in enumerate(ws):
        if u!=necklace(raw):continue
        g=conjugator(st[j],raw);root,n=root_of(raw)
        for t in range(n):
            h=reduce(extra+g)
            yield [(w,conjugate(k,h)) for l,(w,k) in enumerate(zip(ws,st)) if l!=j]
            g=reduce(root+g)
def return_states(ws,i,p,cut,left,right):
    A,B,a,b,r=parts(ws,i,p,*cut)
    for v in left:
        for v1 in aligned(A,v,a,r[0]):
            for u in right:
                for u1 in aligned(B,u,b,''):
                    bins=defaultdict(list)
                    for label,t in v1+u1+[(ws[i],r)]:bins[label].append(t)
                    yield tuple(bins[x].pop() for x in ws)
class DiskAtlas(RimAtlas):
    def pivot_for(self,ws,i):
        u=ws[i];rest=set(ws[:i]+ws[i+1:]);cost=lambda q:sum(v.count(u[q].swapcase()) for v in rest)
        known=[j for j in range(len(u)) if forced(ws,i,j)]
        if known:p=min(known,key=cost);possible=[]
        else:
            picks=[(list(candidates(ws,i,j)),j) for j in range(len(u))]
            possible,p=min(picks,key=lambda a:(len(a[0])+cost(a[1]),len(a[0])))
        return p,possible
    def atlas(self,words):
        ws=tuple(words);h=digest(ws);out=self.dest/'nodes'/(h+'.json')
        if ws in self.memory:return self.memory[ws]
        if out.exists():
            v=json.loads(out.read_bytes())
            if v.get('pinch'):raise Pinch
            return v['states']
        from round22_ak3_reverse_atlas import transport
        transported=transport(self.dest,ws)
        if transported is not None:return transported
        if len(ws)<=2:return super().atlas(ws)
        other=[i for i,u in enumerate(ws) if u not in self.types];assert len(other)<=1
        i=other[0] if other else max(range(len(ws)),key=lambda j:len(ws[j]))
        p,possible=self.pivot_for(ws,i)
        self.all.stdin.write(' '.join(map(str,[i,p,*ws]))+'\n');self.all.stdin.flush()
        arr=list(map(int,self.all.stdout.readline().split()));allsteps=[arr[k:k+4] for k in range(4,len(arr),4)]
        live=[];rets=[];states={}
        try:
            for choice in allsteps:
                child,a,b,M=sew(ws,choice)
                if not self.positive(child):continue
                live.append(choice)
                if not M:
                    if self.variant=='skip':continue
                    raise Pinch
                for t in self.atlas(child):
                    for tt in extend(ws,child,choice,t):states.setdefault(signature(tt,ws),tt)
            for cut in possible:
                A,B,*_=parts(ws,i,p,*cut)
                if not all(self.positive(x) for x in sorted((A,B),key=lambda z:(len(z),sum(map(len,z))))):continue
                rets.append(cut)
                for tt in return_states(ws,i,p,cut,self.atlas(A),self.atlas(B)):states.setdefault(signature(tt,ws),tt)
        except Pinch:
            dump(out,dict(words=ws,pinch=True));raise
        vals=list(states.values());assert vals or self.variant=='skip'
        rec=dict(words=ws,pivot=[i,p],steps=live,candidates=len(allsteps),returns=rets,return_candidates=len(possible),states=vals,pair=self.pair)
        dump(out,rec);self.memory[ws]=vals;return vals
if __name__=='__main__':
    x=argparse.ArgumentParser();x.add_argument('work',type=Path);x.add_argument('folder',type=Path);x.add_argument('dest',type=Path);x.add_argument('names',nargs='+');a=x.parse_args()
    execute(a.work,a.folder,a.dest,a.names,DiskAtlas)
