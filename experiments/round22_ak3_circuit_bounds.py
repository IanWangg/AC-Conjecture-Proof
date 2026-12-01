"""Exact integer refutations of the integral vertex-circuit feasibility relaxation."""
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,eye,hstack
from round22_ak3_cycles import Circuits

class IntegerCycles:
    def __init__(self,c):
        self.c=c;n=len(c.m);end=n+len(c.pairs)
        self.columns=[];self.hi=[]
        rows=[];cols=[];vals=[]
        for j,(vs,es,extra) in enumerate(c.cycles):
            col=Counter(vs);col[end]=1
            for k in es:col[n+abs(k)-1]+=1 if k>0 else -1
            val={k:v for k,v in col.items() if v}
            self.columns.append(val)
            self.hi.append(min([c.m[k] for k in vs]+([c.slack//extra] if extra else [])))
            for k,v in val.items():rows.append(k);cols.append(j);vals.append(v)
        self.A=coo_matrix((vals,(rows,cols)),shape=(end+1,len(self.columns))).tocsr()
        self.dim=end+1;unit=eye(self.dim,format='csr')
        self.elastic=hstack((self.A,unit,-unit),format='csr')
        self.cost=np.r_[np.zeros(len(self.columns)),np.ones(2*self.dim)]
    def prove(self,limit=100,depth=20):
        calls=0;proofs={}
        def node(lo,hi,target,left):
            nonlocal calls
            if calls>=limit:return None
            calls+=1;n=len(lo)
            bounds=list(zip(lo,hi))+[(0,None)]*(2*self.dim)
            res=linprog(self.cost,A_eq=self.elastic,b_eq=target,bounds=bounds,method='highs',options={'threads':1,'time_limit':8.0})
            if not res.success:return None
            if res.fun>1e-7:
                for scale in (1,10,1000,1000000):
                    y=[round(v*scale) for v in res.eqlin.marginals]
                    rhs=sum(a*b for a,b in zip(y,target));mx=0
                    for j,col in enumerate(self.columns):
                        z=sum(y[k]*v for k,v in col.items());mx+=z*(hi[j] if z>0 else lo[j])
                    if rhs>mx:return {'dual':[[i,v] for i,v in enumerate(y) if v]}
                return None
            if left<=0:return None
            frac=[(min(v%1,1-v%1),j) for j,v in enumerate(res.x[:n]) if abs(v-round(v))>1e-6]
            if not frac:return None
            _,j=max(frac);cut=int(np.floor(res.x[j]))
            high=hi[:];high[j]=cut
            a=node(lo,high,target,left-1)
            if not a:return None
            low=lo[:];low[j]=cut+1;b=node(low,hi,target,left-1)
            if not b:return None
            return {'cut':[j,cut],'le':a,'gt':b}
        for num in range(self.c.T,self.c.total//self.c.L+1):
            target=self.c.m+[0]*len(self.c.pairs)+[num]
            p=node([0]*len(self.hi),self.hi,target,depth)
            if not p:return None
            proofs[str(num)]=p
        return proofs

if __name__=='__main__':
    import sys,time
    from round22_ak3_curvature import check
    from round22_ak3_shared import necklace
    for line in sys.stdin:
        start=time.monotonic();words=sorted(map(necklace,line.split()));d=check(words,7,near=True)
        if not d:print('no dual',flush=True);continue
        try:c=Circuits(words,d,5000)
        except (AssertionError,OverflowError):print('skipped',flush=True);continue
        k=IntegerCycles(c);proof=k.prove(150)
        print(len(c.cycles),bool(proof),len(str(proof)),round(time.monotonic()-start,3),flush=True)
