"""Unoriented multiplication pants, gluing duplicated intermediate cuffs before further expansion."""
from concurrent.futures import ThreadPoolExecutor
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
import hashlib,json,subprocess,sys
from round23_ak3_six import universe
from round22_ak3_marking import charts
from round23_ak3_register import chart
from round22_ak3_shared import inverse
@lru_cache(None)
def profiles(mode,f):
    # Work backwards, cancelling all pairs at each intermediate row. At the source
    # every number of gluings is allowed, since the partial surface stays connected.
    ids=[0,1];prev=[]
    for j,c in enumerate(mode+mode[-1]):
        r=f^(c=='B');prev.append((ids[r],ids[1-r]));ids[r]=j+2
    todo=Counter({ids[r]:1});pants=0
    for i in reversed(range(6)):
        if todo[i+2]%2:
            a,b=prev[i];todo[a]+=1;todo[b]+=1;pants+=1
    return tuple((a,b,1+pants-a-b) for a in range(todo[0]%2,todo[0]+1,2) for b in range(todo[1]%2,todo[1]+1,2))
def checked(mode,f):
    # Forward recurrence on symbolic boundary chains over F2, keeping one formal defect per pant.
    rows=[1,2];definitions=[]
    for j,c in enumerate(mode+mode[-1]):
        r=f^(c=='B');rows[r]^=rows[1-r]^(1<<(j+2));definitions.append(r)
    mask=rows[r];pants=(mask>>2).bit_count()
    src=[0,0];last=[0,1]
    for j,r in enumerate(definitions):
        if mask&(1<<(j+2)):
            for child in last:
                if child<2:src[child]+=1
        last[r]=j+2
    assert not any((v%2)^((mask>>i)&1) for i,v in enumerate(src))
    return sorted((a,b,1+pants-a-b) for a in range(src[0],-1,-2) for b in range(src[1],-1,-2))
def table():
    out=defaultdict(set)
    for q,ls in universe().items():
        a,b,p,*_=q.split()
        for mode,row,i,f,ss in ls:
            z=profiles(mode,f);assert sorted(z)==checked(mode,f)
            for n,m,k in z:
                assert k>=0
                out[' '.join(map(str,(a,b,p,n,m,k)))].update((mode,row,f,s) for s in ss)
    return out
def by_budget(w):
    known=defaultdict(list)
    for d in ('crosscaps','parity'):
        for p in (w/d).glob('*.json'):
            v=json.loads(p.read_bytes());a,b,t,n,m,k=v['query'].split();assert v['cpp'][0]==v['python']
            known[a,b,t].append((int(n),int(m),int(k),v['python'],d+'/'+p.name))
    return known
def run(w,workers,secs,idx):
    from round23_ak3_pants_queue import lookup
    qs=table();db=by_budget(w);dest=w/'parity';dest.mkdir(exist_ok=True);todo=[]
    for q,ls in qs.items():
        a,b,p,n,m,k=q.split();n,m,k=map(int,(n,m,k))
        if not lookup(db[a,b,p],n,m,k):todo.append(q)
    todo.sort(key=lambda q:(not any(m in ('ABABA','ABABB') and row==7 for m,row,f,s in qs[q]),-len(qs[q]),sum(map(int,q.split()[3:5])),q))
    print(len(qs),len(todo),flush=True)
    def test(q):
        path=dest/(hashlib.sha256(q.encode()).hexdigest()+'.json')
        if path.is_file():return
        a,b,p,n,m,k=q.split();n,m,k=map(int,(n,m,k))
        opts=[((a,b,p),'')]+charts((a,b,p),3);opts.sort(key=lambda z:(n*len(z[0][0])+m*len(z[0][1])+len(z[0][2]),len(z[1]),z[1]))
        (a,b,p),ops=opts[idx%len(opts)];actual=' '.join(map(str,(a,b,p,n,m,k)));chart(q,actual,ops)
        ws=[a]*n+[b]*m+[p]
        if len(ws)>20:return
        try:
            out=list(map(int,subprocess.check_output([w/'unoriented',str(k)],input=' '.join(ws)+'\n',text=True,timeout=secs).split()))
            hit=int(subprocess.check_output([sys.executable,'-B','experiments/round23_ak3_unoriented.py',str(k),*ws],text=True,timeout=secs))
        except subprocess.TimeoutExpired:return
        assert out[0]==hit;tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(dict(query=q,test=actual,chart=ops,cpp=out,python=hit)));tmp.replace(path)
    with ThreadPoolExecutor(workers) as pool:list(pool.map(test,todo))
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]))
