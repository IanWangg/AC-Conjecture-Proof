"""Euler-characteristic bounds and exact orientable genus tests on the reduced boundary of a history."""
from pathlib import Path
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,os,subprocess,sys
from round22_ak3_shared import inverse,necklace
from round22_ak3_marking import charts
from round23_ak3_pants import table
from round23_ak3_handle_queue import boundary
from round23_ak3_six_budget import gather,decision
from round23_ak3_register import inherited,chart
def key(q):return hashlib.sha256(q.encode()).hexdigest()
def forward(mode,f,s):
    # Independent recurrence in the free abelian group on two inputs and one defect per operation.
    e=lambda j:tuple(int(j==k) for k in range(8));vs=[e(0),e(1)]
    for k,c in enumerate(mode+mode[-1]):
        r=f^(c=='B');d=1 if s[k]=='+' else -1
        vs[r]=tuple(x+d*y+z for x,y,z in zip(vs[r],vs[1-r],e(2+k)))
    a,b,*v=vs[r];return abs(a),abs(b),(1+sum(map(abs,v))-abs(a)-abs(b))//2
def existing(w):
    by=defaultdict(list)
    for p in (w/'handles').glob('*.json'):
        v=json.loads(p.read_bytes());a,b,t,n,m,g=v['query'].split();assert v['checked']==v['native'][0]
        by[a,b,t].append((int(n),int(m),int(g),v['checked'],'handles/'+p.name))
    for p in (w/'pants').glob('*.json'):
        v=json.loads(p.read_bytes());a,b,t,n,m,g=v['query'].split()
        by[a,b,t].append((int(n),int(m),int(g),v['hit'],'pants/'+p.name))
    known=gather(w)
    for k,vs in inherited().items():known[k]+=vs
    for k,vs in known.items():
        for n,m,h,f in vs:by[k].append((n,m,0,h,f))
    return by
def lookup(db,n,m,g):
    ds=[(h,ref) for i,j,k,h,ref in db if (h and i<=n and j<=m and k<=g) or (not h and n<=i and m<=j and g<=k)]
    assert len({h for h,ref in ds})<=1
    return min(ds) if ds else None
def run(w,method,workers,seconds,idx,shard=0,total=1):
    dest=w/'pants';dest.mkdir(exist_ok=True);by=existing(w);labels=table();tasks=[]
    for q,ls in labels.items():
        a,b,p,n,m,g=q.split();n,m,g=map(int,(n,m,g))
        if int(key(' '.join([a,b,p])),16)%total!=shard:continue
        if not lookup(by[a,b,p],n,m,g):tasks.append(q)
    tasks.sort(key=lambda q:(not any(row==7 and mode in ('ABABA','ABABB') for mode,row,f,s in labels[q]),-len(labels[q]),len(q.split()[2]),q))
    def solve(q):
        f=dest/(key(q)+'.json')
        if f.exists():return
        a,b,p,n,m,g=q.split();n,m,g=map(int,(n,m,g));opts=[((a,b,p),'')]+charts((a,b,p),2)
        opts.sort(key=lambda z:((n+1)*len(z[0][0])+(m+1)*len(z[0][1])+2*len(z[0][2]),len(z[1]),z[1]))
        z,op=opts[idx%len(opts)];test=' '.join([*z,str(n),str(m),str(g)]);chart(q,test,op);ws,_=boundary(test);ws=sorted(map(necklace,ws));rec=dict(query=q,test=test,chart=op)
        if method=='dual':
            from round22_ak3_curvature import check as optimize
            from round22_ak3_curvature_verify import check
            if any(necklace(inverse(t)) in ws for t in ws):return
            E=sum(map(len,ws))//2
            for k in (6,12):
                cert=optimize(ws,k,True)
                if cert is None:continue
                T=0
                j=0
                for t in sorted(set(ws),key=lambda t:(len(t),t)):
                    T+=ws.count(t)*sum(cert['turn'][j:j+len(t)]);j+=len(t)
                if T>=cert['scale']*(E+2-len(ws)-2*g):continue
                assert T==check(ws,cert)[0]
                inp=[len(ws),*ws,cert['scale'],*cert['turn'],*cert['edge']]
                assert T==int(subprocess.check_output([w/'dual'],input=' '.join(map(str,inp))+'\n',text=True))
                rec.update(method='turn',hit=0,proof=cert,total=T);break
            else:return
        elif not g:
            line=' '.join(test.split()[:-1])+'\n'
            try:
                chk={e:list(map(int,subprocess.check_output([w/e],input=line,text=True,timeout=seconds).split()[:4])) for e in ('area','disk')}
            except subprocess.TimeoutExpired:return
            assert chk['area'][0]==chk['disk'][0];rec.update(method='sphere',hit=chk['area'][0],**chk)
        else:
            if len(ws)>20:return
            try:
                cpp=list(map(int,subprocess.check_output([w/'genus',str(g)],input=' '.join(ws)+'\n',text=True,timeout=seconds).split()))
                py=int(subprocess.check_output([sys.executable,'-B','experiments/round23_ak3_genus.py',str(g),*ws],text=True,timeout=seconds))
            except subprocess.TimeoutExpired:return
            assert cpp[0]==py;rec.update(method='cut',hit=py,native=cpp,python=py)
        tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(rec,separators=(',',':')));tmp.replace(f)
    print(method,len(tasks),flush=True)
    with ThreadPoolExecutor(workers) as pool:list(pool.map(solve,tasks))
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),*map(int,sys.argv[5:]))
