"""Branch on integer contact counts in a reduced diagram, certifying all LP bounds."""
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import shortest_path
from round22_ak3_shared import necklace,inverse

class Diagram:
    def __init__(self,words):
        counts=Counter(map(necklace,words));ordered=sorted(counts,key=lambda w:(len(w),w))
        self.turns=[(w,i) for w in ordered for i in range(len(w))]
        self.m=[counts[w] for w,i in self.turns];self.t=len(self.m)
        self.next=[self.turns.index((w,(i+1)%len(w))) for w,i in self.turns]
        self.target=sum(self.m)//2-len(words)+2
        keys=[]
        for w,i in self.turns:
            iw=necklace(inverse(w));base=min(w,iw)
            keys.append((base,i if base==w else ((base+base).index(inverse(w))+len(w)-1-i)%len(w),base==w))
        self.pairs=[]
        for a,(u,i) in enumerate(self.turns):
            for b in range(a+1,self.t):
                v,j=self.turns[b]
                if u[i]!=v[j].swapcase():continue
                if keys[a][:2]==keys[b][:2] and keys[a][2]!=keys[b][2]:continue
                self.pairs.append((a,b))
        self.cap=[min(self.m[i],self.m[j]) for i,j in self.pairs]
        self.inc=[[k for k,e in enumerate(self.pairs) if i in e] for i in range(self.t)]

    def propagate(self,lo,hi):
        while True:
            prev=(tuple(lo),tuple(hi))
            for m,edges in zip(self.m,self.inc):
                s=sum(lo[e] for e in edges);t=sum(hi[e] for e in edges)
                if s>m or t<m:return False
                for e in edges:
                    a=max(lo[e],m-t+hi[e]);b=min(hi[e],m-s+lo[e])
                    if a>b:return False
                    lo[e],hi[e]=a,b
            if prev==(tuple(lo),tuple(hi)):return True

    def weights(self,lo,hi,K=6):
        t=self.t;n=len(self.pairs);base=2*t;var=base+n
        pos={};neg={};active={}
        for k,(a,b) in enumerate(self.pairs):
            if not hi[k]:continue
            active[a,self.next[b]]=(k,1);active[b,self.next[a]]=(k,-1)
            if hi[k]<self.cap[k]:pos[k]=var;var+=1
            if lo[k]:neg[k]=var;var+=1
        obj=np.zeros(var);obj[:t]=self.m
        for k,j in pos.items():obj[j]=hi[k]
        for k,j in neg.items():obj[j]=-lo[k]
        def terms(i,j):
            k,sg=active[i,j];v=[(i,1),(base+k,sg)]
            if sg==1:
                if k in pos:v.append((pos[k],1))
                if k in neg:v.append((neg[k],-1))
            return v
        cols=[];rows=[];vals=[];rhs=[];prim=[];used=set()
        def add(v,b,edges):
            for j,x in v:cols.append(j);rows.append(len(rhs));vals.append(-x)
            prim.append([active[e][0] for e in edges if active[e][1]==1]);rhs.append(-b)
        for i,j in active:add(terms(i,j)+[(t+i,1),(t+j,-1)],1/K,[(i,j)])
        def cyc(v):
            k=v.index(min(v));v=tuple(v[k:]+v[:k])
            if v in used:return False
            used.add(v);edges=list(zip(v,v[1:]+v[:1]))
            add([term for e in edges for term in terms(*e)],1,edges);return True
        for i,j in active:
            if i<j and (j,i) in active:cyc([i,j])
        bounds=[(-12,12)]*(base+n)+[(0,24)]*(var-base-n)
        for it in range(45):
            A=coo_matrix((vals,(rows,cols)),shape=(len(rhs),var)).tocsr()
            opt=linprog(obj,A_ub=A,b_ub=rhs,bounds=bounds,method='highs',options={'threads':1,'time_limit':2.0})
            if not opt.success:return None,None
            adj=np.full((t,t),np.inf)
            for i,j in active:adj[i,j]=max(1e-8,sum(opt.x[col]*v for col,v in terms(i,j))+opt.x[t+i]-opt.x[t+j])
            dist,pred=shortest_path(adj,directed=True,return_predecessors=True)
            added=False
            for i,j in active:
                if dist[j,i]+adj[i,j]>=1-1e-7:continue
                path=[i]
                while path[-1]!=j:path.append(int(pred[j,path[-1]]))
                added=cyc(path[::-1]) or added
            if added:continue
            scale=100000;x=np.rint(scale*opt.x).astype(int);x[:t]+=3
            penalty={k:int(x[j]) for k,j in pos.items()}
            for k,j in neg.items():penalty[k]=penalty.get(k,0)-int(x[j])
            cert=dict(scale=scale,turn=x[:t].tolist(),edge=x[base:base+n].tolist(),penalty=[[k,v] for k,v in penalty.items() if v])
            flow=[0.0]*n
            for mass,which in zip(opt.ineqlin.marginals,prim):
                for k in which:flow[k]-=mass
            return cert,flow
        return None,None

    def tighten(self,cert,lo,hi):
        # Exact all-pairs distances. Vectorized integer arithmetic, with an
        # absorbing infinity so unreachable negative edges cannot create paths.
        t=self.t;inf=10**14;scale=cert['scale'];th=cert['turn'];edge=cert['edge'];p=dict(cert['penalty'])
        value=sum(x*y for x,y in zip(th,self.m))+sum(v*(hi[k] if v>0 else lo[k]) for k,v in p.items())
        adj=np.full((t,t),inf,dtype=np.int64)
        for k,(a,b) in enumerate(self.pairs):
            if hi[k]:
                adj[a,self.next[b]]=th[a]+edge[k]+p.get(k,0)
                adj[b,self.next[a]]=th[b]-edge[k]
        d=adj.copy()
        for k in range(t):
            u=d[:,k,None];v=d[None,k,:]
            d=np.minimum(d,np.where((u==inf)|(v==inf),inf,u+v))
            if d.diagonal().min()<scale:raise ValueError('invalid cycle bound')
        slack=value-scale*self.target
        if slack<0:return False
        for k,(a,b) in enumerate(self.pairs):
            if not hi[k]:continue
            for i,j in [(a,self.next[b]),(b,self.next[a])]:
                if d[j,i]==inf:hi[k]=0;break
                extra=int(adj[i,j]+d[j,i])-scale
                if extra>0:hi[k]=min(hi[k],slack//extra)
            if hi[k]<lo[k]:return False
        return True

    def prove(self,depth,budget,K=6):
        state=[0]
        def node(lo,hi,left):
            if not self.propagate(lo,hi):return {'sum':True}
            if state[0]>=budget:return None
            state[0]+=1;cert,flow=self.weights(lo,hi,K)
            if not cert:return None
            old=list(hi)
            if not self.tighten(cert,lo,hi) or not self.propagate(lo,hi):return {'dual':cert}
            if left==0:return None
            # If the relaxation already removes many contacts, solve the
            # tightened instance first, without splitting its feasible domain.
            if sum(a!=b and b==0 for a,b in zip(old,hi))>=3:
                child=node(lo,hi,left-1)
                return {'dual':cert,'then':child} if child else None
            options=[k for k in range(len(hi)) if lo[k]<hi[k]]
            if not options:return None
            k=max(options,key=lambda e:(min(abs(flow[e]-round(flow[e])),0.5),-hi[e]))
            cut=max(lo[k],min(hi[k]-1,int(np.floor(flow[k]))))
            ahi=hi[:];ahi[k]=cut;one=node(lo[:],ahi,left-1)
            if not one:return None
            blo=lo[:];blo[k]=cut+1;two=node(blo,hi[:],left-1)
            return {'dual':cert,'cut':[k,cut],'le':one,'gt':two} if two else None
        return node([0]*len(self.cap),self.cap[:],depth)
