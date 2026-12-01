"""Enumerate integral vertex-link cycles permitted by a certified near-Euler bound."""
from collections import Counter
from round22_ak3_shared import necklace,inverse

class Circuits:
    def __init__(self,ws,cert,limit=120000):
        mult=Counter(ws);types=sorted(mult,key=lambda s:(len(s),s))
        at=[(w,p) for w in types for p in range(len(w))]
        self.m=[mult[w] for w,p in at];self.N=sum(self.m);self.T=self.N//2-len(ws)+2
        n=len(at);nxt=[at.index((w,(p+1)%len(w))) for w,p in at]
        self.L=L=cert['scale'];theta=cert['turn'];self.total=sum(a*b for a,b in zip(theta,self.m));self.slack=self.total-L*self.T
        assert self.slack>=0
        labels=[]
        for w,p in at:
            back=necklace(inverse(w));base=min(w,back)
            labels.append((base,p if w==base else ((base+base).index(inverse(w))+len(w)-1-p)%len(w),w==base))
        self.pairs=pairs=[];es=[[] for _ in at];INF=10**20;d=[[INF]*n for _ in at]
        for i,(u,p) in enumerate(at):
            for j in range(i+1,n):
                v,q=at[j]
                if u[p]!=v[q].swapcase() or labels[i][:2]==labels[j][:2] and labels[i][2]!=labels[j][2]:continue
                k=len(pairs);pairs.append((i,j));beta=cert['edge'][k]
                for a,b,weight,sg in [(i,nxt[j],theta[i]+beta,k+1),(j,nxt[i],theta[j]-beta,-k-1)]:
                    es[a].append((b,weight,sg));d[a][b]=weight
        assert len(pairs)==len(cert['edge'])
        for k in range(n):
            for i in range(n):
                delta=d[i][k]
                if delta==INF:continue
                for j,v in enumerate(d[k]):
                    if v<INF and delta+v<d[i][j]:d[i][j]=delta+v
        assert all(d[i][i]>=L for i in range(n))
        self.cycles=out=[];cap=L+self.slack
        for root in range(n):
            def dfs(i,mask,cost,vertices,edges):
                for j,z,edge in es[i]:
                    if j<root:continue
                    new=cost+z
                    if j==root:
                        if new<=cap:
                            out.append((tuple(vertices),tuple(edges+[edge]),new-L))
                            if len(out)>limit:raise OverflowError('cycle cap')
                    elif not mask&(1<<j) and new+d[j][root]<=cap:
                        dfs(j,mask|(1<<j),new,vertices+[j],edges+[edge])
            dfs(root,1<<root,0,[root],[])
    def parity(self):
        target=sum((m%2)<<i for i,m in enumerate(self.m));n=len(self.m);end=n+len(self.pairs)
        basis={}
        for vs,es,cost in self.cycles:
            v=1<<end
            for i in vs:v^=1<<i
            for k in es:v^=1<<(n+abs(k)-1)
            while v and (j:=v.bit_length()-1) in basis:v^=basis[j]
            if v:basis[v.bit_length()-1]=v
        for count in range(self.T,self.total//self.L+1):
            v=target^((count%2)<<end)
            while v and (j:=v.bit_length()-1) in basis:v^=basis[j]
            if not v:return True
        return False
    def cnf(self):
        from pysat.card import CardEnc,EncType
        clauses=[];last=0;vars=[];at=[[] for _ in self.m];plus=[[] for _ in self.pairs];minus=[[] for _ in self.pairs]
        for vs,es,cost in self.cycles:
            cap=min(self.m[i] for i in vs)
            if cost:cap=min(cap,self.slack//cost)
            lits=[]
            for j in range(cap):
                last+=1;v=last;vars.append(v)
                if lits:clauses.append([-v,lits[-1]])
                lits.append(v)
            for i in vs:at[i]+=lits
            for e in es:(plus if e>0 else minus)[abs(e)-1]+=lits
        def card(lits,lo,hi):
            nonlocal last
            if lo>len(lits) or hi<0 or lo>hi:clauses.append([]);return
            for fn,bound in [(CardEnc.atleast,lo),(CardEnc.atmost,min(hi,len(lits)))]:
                enc=fn(lits=lits,bound=bound,top_id=last,encoding=EncType.seqcounter)
                last=max(enc.nv,last);clauses.extend(enc.clauses)
        for i,lits in enumerate(at):card(lits,self.m[i],self.m[i])
        # Unary contact counts keep equality encodings proportional to the
        # small per-turn multiplicities, even with many candidate circuits.
        for k,(i,j) in enumerate(self.pairs):
            pos=plus[k];neg=minus[k]
            same=Counter(pos)&Counter(neg)
            if same:
                pos=list((Counter(pos)-same).elements());neg=list((Counter(neg)-same).elements())
            cap=min(len(pos),len(neg),self.m[i],self.m[j]);unary=[]
            for z in range(cap):
                last+=1;unary.append(last)
                if z:clauses.append([-last,unary[-2]])
            for side in (pos,neg):card(side+[-x for x in unary],cap,cap)
        card(vars,self.T,self.total//self.L)
        return clauses
if __name__=='__main__':
    import sys,time
    from round22_ak3_curvature import check
    from pysat.solvers import Solver
    for line in sys.stdin:
        start=time.monotonic();ws=sorted(map(necklace,line.split()));c=check(ws,7,near=True)
        if not c:print('no dual',flush=True);continue
        try:s=Circuits(ws,c)
        except (AssertionError,OverflowError) as ex:print(type(ex).__name__,flush=True);continue
        print('cycles',len(s.cycles),'parity',s.parity(),'slack',s.slack,round(time.monotonic()-start,3),flush=True)
        if len(s.cycles)>3000:continue
        cnf=s.cnf();print('clauses',len(cnf),flush=True)
        with Solver(name='cadical195',bootstrap_with=cnf) as sol:print('sat',sol.solve(),round(time.monotonic()-start,3),flush=True)
