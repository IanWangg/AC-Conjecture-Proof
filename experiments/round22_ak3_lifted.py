"""Exact-cover search on literal cuff copies, using the small integral vertex-weight excess."""
from collections import Counter,defaultdict
from itertools import product
from round22_ak3_cycles import Circuits
from round22_ak3_shared import necklace,inverse
from round22_ak3_menu import exponents

def bits(items):
    if not items:return 0
    b=bytearray(items[-1]//8+1)
    for i in items:b[i//8]|=1<<(i%8)
    return int.from_bytes(b,'little')

def planar(words,mate):
    offset=0;succ=[];slot=[];p=list(range(len(words)))
    def find(i):
        while p[i]!=i:i=p[i]
        return i
    for j,w in enumerate(words):
        succ.extend(offset+(i+1)%len(w) for i in range(len(w)));slot.extend([j]*len(w));offset+=len(w)
    for i,j in enumerate(mate):p[find(slot[i])]=find(slot[j])
    c=len({find(i) for i in range(len(words))});visited=set();vertices=0
    for i in range(len(mate)):
        if i in visited:continue
        vertices+=1
        while i not in visited:visited.add(i);i=succ[mate[i]]
    return vertices+len(words)==len(mate)//2+2*c

class Lifted:
    def __init__(self,ws,cert,limit=150000):
        c=Circuits(ws,cert,9000)
        if c.slack>=c.L:raise OverflowError('vertex links can revisit a turn type')
        self.words=ws;self.threshold=c.T;self.slack=c.slack
        types=sorted(set(ws),key=lambda s:(len(s),s));self.site=[];options=defaultdict(list);prev=[]
        for k,w in enumerate(ws):
            off=len(prev)
            for p in range(len(w)):
                options[w,p].append(off+p);prev.append(off+(p-1)%len(w));self.site.append((k,p,types.index(w)))
        turns=[(w,p) for w in types for p in range(len(w))]
        # Homological necessary test for a returning arc at a literal cuff.
        sums={}
        def self_ok(i,p,q):
            w=ws[i]
            if w not in sums:
                ss={(0,0)}
                for j,u in enumerate(ws):
                    if i==j:continue
                    a,b=exponents(u);ss|={(x+a,y+b) for x,y in ss}
                sums[w]=ss
            a,b=exponents(w[min(p,q)+1:max(p,q)])
            return (-a,-b) in sums[w]
        n=len(prev);self.n=n;byturn=[[] for i in prev];byarc=defaultdict(list);bysite=[[] for i in prev]
        self.rows=rows=[];costids=defaultdict(list)
        for vs,es,z in c.cycles:
            for actual in product(*(options[turns[i]] for i in vs)):
                match={};ok=True
                for i,b in zip(actual,actual[1:]+actual[:1]):
                    j=prev[b]
                    if (i in match and match[i]!=j) or (j in match and match[j]!=i):ok=False;break
                    a,p,_=self.site[i];d,q,_=self.site[j]
                    if a==d and not self_ok(a,p,q):ok=False;break
                    match[i]=j;match[j]=i
                if not ok:continue
                k=len(rows);arcs=tuple((i,j) for i,j in match.items() if i<j)
                rows.append((actual,arcs,z));costids[z].append(k)
                if len(rows)>limit:raise OverflowError('literal circuit cap')
                for i in actual:byturn[i].append(k)
                for edge in arcs:byarc[edge].append(k)
                for i in match:bysite[i].append(k)
        self.byturn=list(map(bits,byturn));arcsets={e:bits(s) for e,s in byarc.items()};touch=list(map(bits,bysite))
        self.conflict={(i,j):(touch[i]|touch[j])&~v for (i,j),v in arcsets.items()}
        self.levels=sorted(costids);self.cost=[];acc=0
        for z in self.levels:acc|=bits(costids[z]);self.cost.append(acc)
        self.calls=0
    def solve(self,limit=200000):
        import bisect
        w=self.words;n=self.n;allmask=(1<<len(self.rows))-1;allturn=(1<<n)-1;hits=[]
        def rec(alive,remain,touched,slack):
            self.calls+=1
            if self.calls>limit:raise OverflowError('branch cap')
            if not remain:
                mate=[-1]*n
                for k in hits:
                    for i,j in self.rows[k][1]:mate[i]=j;mate[j]=i
                return mate if planar(w,mate) else None
            level=bisect.bisect_right(self.levels,slack)-1
            if level<0:return None
            alive &= self.cost[level];q=remain;best=len(self.rows)+1
            while q:
                bit=q&-q;i=bit.bit_length()-1;q-=bit
                choices=self.byturn[i]&alive;count=choices.bit_count()
                if not count:return None
                if count<best:best=count;at=i;select=choices
            seen=set();cuff=self.site[at][0]
            fixed=touched|(1<<cuff)
            while select:
                bit=select&-select;k=bit.bit_length()-1;select-=bit
                ts,arcs,z=self.rows[k];i=ts.index(at);order=ts[i:]+ts[:i]
                renamed={};sig=[];newmask=touched
                for j in order:
                    c,p,t=self.site[j];newmask|=1<<c
                    name=c if fixed&(1<<c) else renamed.setdefault(c,-1-len(renamed))
                    sig.append((t,p,name))
                sig=tuple(sig)
                if sig in seen:continue
                seen.add(sig);nexts=alive;r=remain
                for j in ts:nexts &= ~self.byturn[j];r ^= 1<<j
                for e in arcs:nexts &= ~self.conflict[e]
                hits.append(k);out=rec(nexts,r,newmask,slack-z)
                if out:return out
                hits.pop()
            return None
        return rec(allmask,allturn,0,self.slack)
if __name__=='__main__':
    import sys,time
    from round22_ak3_curvature import check
    for line in sys.stdin:
        start=time.monotonic();ws=sorted(map(necklace,line.split()));d=check(ws,6,near=True)
        try:
            p=Lifted(ws,d);print('rows',len(p.rows),round(time.monotonic()-start,2),flush=True)
            out=p.solve(100000)
            print('decision',bool(out),p.calls,round(time.monotonic()-start,2),flush=True)
        except (AssertionError,OverflowError) as ex:print(type(ex).__name__,str(ex),flush=True)
