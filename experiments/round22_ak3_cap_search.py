"""Refine integral type-contact capacities by transport flow and reweighted vertex bounds."""
from collections import deque
import subprocess
from round22_ak3_integral import Diagram
from round22_ak3_arc_search import search as bands
def transport(d,lo,hi):
    n=d.t;s=n;t=n+1;size=n+2;res=[[0]*size for _ in range(size)]
    rem=d.m[:];orientation=[]
    for j,(a,b) in enumerate(d.pairs):
        if d.turns[a][0][d.turns[a][1]].isupper():a,b=b,a
        orientation.append((a,b));res[a][b]=hi[j]-lo[j];rem[a]-=lo[j];rem[b]-=lo[j]
    if min(rem)<0:return False
    for i,(w,p) in enumerate(d.turns):
        if w[p].islower():res[s][i]=rem[i]
        else:res[i][t]=rem[i]
    while True:
        q=deque([s]);prev={s:None}
        while q and t not in prev:
            u=q.popleft()
            for v,k in enumerate(res[u]):
                if k and v not in prev:prev[v]=u;q.append(v)
        if t not in prev:break
        u=t;flow=10**8
        while u!=s:v=prev[u];flow=min(flow,res[v][u]);u=v
        u=t
        while u!=s:v=prev[u];res[v][u]-=flow;res[u][v]+=flow;u=v
    if any(res[s]) or any(r[t] for r in res):return False
    reach=[]
    for i in range(n):
        todo=[i];seen={i}
        for a in todo:
            for b in range(n):
                if res[a][b] and b not in seen:seen.add(b);todo.append(b)
        reach.append(seen)
    for j,(a,b) in enumerate(orientation):
        if a not in reach[b] or b not in reach[a]:
            lo[j]=hi[j]=lo[j]+res[b][a]
    return True
def run_steps(d,steps):
    lo=[0]*len(d.pairs);hi=d.cap[:]
    for cert in steps:
        assert transport(d,lo,hi)
        if not d.tighten(cert,lo,hi):return False,lo,hi
    return transport(d,lo,hi),lo,hi
def encode(ws,steps):
    fields=[len(ws),*ws,len(steps)]
    for v in steps:fields += [v['scale'],*v['turn'],*v['edge'],len(v['penalty']),*(x for q in v['penalty'] for x in q)]
    return ' '.join(map(str,fields))
def native(ws,steps,lo,hi,feasible,prog):
    result=list(map(int,subprocess.check_output([prog],input=encode(ws,steps)+'\n',text=True).split()))
    assert result==([1,*lo,*hi] if feasible else [0]),(result,feasible,lo,hi)
def search(ws,prog,arcs,seconds,limit,rounds=6):
    d=Diagram(ws);lo=[0]*len(d.pairs);hi=d.cap[:];steps=[]
    for k in range(rounds):
        ok=transport(d,lo,hi)
        if not ok:break
        before=(tuple(lo),tuple(hi));c,_=d.weights(lo,hi,6 if k%2==0 else 9)
        if not c:break
        steps.append(c);ok=d.tighten(c,lo,hi)
        if not ok:break
        if before==(tuple(lo),tuple(hi)) and k>=1:break
    else:ok=transport(d,lo,hi)
    if ok:ok=transport(d,lo,hi)
    if not ok:
        native(ws,steps,lo,hi,False,prog)
        return dict(hit=False,capacity=steps)
    banned=[list(p) for p,h in zip(d.pairs,hi) if not h]
    if not banned:return
    out=bands(ws,arcs,seconds,limit,banned)
    if out:
        native(ws,steps,lo,hi,True,prog)
        return dict(capacity=steps,forbidden=banned,**out)
