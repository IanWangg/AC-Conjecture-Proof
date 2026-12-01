"""Use inverse-pair insertions to share spherical certificates across six-product face budgets."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
import hashlib,json,subprocess,os,sys
from round22_ak3_marking import charts
from round22_ak3_shared import necklace
from round22_ak3_menu import exponents
from round23_ak3_six import universe

def excess(a,b,p):
    ax,ay=exponents(a);bx,by=exponents(b);x,y=exponents(p)
    d=ax*by-ay*bx;assert abs(d)==1
    return abs(d*(x*by-y*bx)),abs(d*(ax*y-ay*x))

def gather(w):
    rows=defaultdict(list)
    for folder in ('six','six-budget'):
        for f in (w/folder).glob('*.json'):
            v=json.loads(f.read_bytes());a,b,p,n,m=v['query'].split()
            if not ('area' in v and 'disk' in v):continue
            assert v['area'][0]==v['disk'][0]
            rows[a,b,p].append((int(n),int(m),v['area'][0],folder+'/'+f.name))
    for f in (w/'duals').glob('*.json'):
        v=json.loads(f.read_bytes());a,b,p,n,m=v['query'].split()
        rows[a,b,p].append((int(n),int(m),0,'duals/'+f.name))
    return rows

def decision(rows,n,m):
    return [(h,i,j,f) for i,j,h,f in rows if (h and i<=n and j<=m) or (not h and n<=i and m<=j)]

def main(w,workers,seconds,mode,chart):
    dest=w/'six-budget';dest.mkdir(exist_ok=True);active=universe();known=gather(w)
    groups={}
    for q,labels in active.items():
        a,b,p,n,m=q.split();n=int(n);m=int(m)
        if decision(known[a,b,p],n,m):continue
        x,y=excess(a,b,p)
        if mode=='exact':opts=[(n,m)]
        elif mode=='minimum':opts=[(x,y)]
        elif mode=='near':opts=[(x+2,y),(x,y+2),(x+2,y+2)]
        else:raise ValueError(mode)
        for i,j in opts:
            if i>n or j>m or decision(known[a,b,p],i,j):continue
            line=' '.join([a,b,p,str(i),str(j)])
            # Original order starts with minimum seven and both corridor extensions.
            groups[line]=None
    def run(q):
        a,b,p,n,m=q.split()
        f=dest/(hashlib.sha256(q.encode()).hexdigest()+'.json')
        v=json.loads(f.read_bytes()) if f.exists() else dict(query=q)
        ws=(a,b,p);ops=''
        if chart>=0:
            opts=[(tuple(map(necklace,ws)),'')]+charts(ws,2)
            opts.sort(key=lambda z:int(n)*len(z[0][0])+int(m)*len(z[0][1])+2*len(z[0][2]))
            ws,ops=opts[chart%len(opts)]
        tested=' '.join([*ws,n,m])
        for eng in ('area','disk'):
            if eng in v:continue
            try:o=subprocess.check_output([w/eng],input=tested+'\n',text=True,timeout=seconds,env=dict(os.environ,AK_DISK_CACHE='400000'))
            except subprocess.TimeoutExpired:continue
            v[eng]=list(map(int,o.split()[:4]));v[eng+'_chart']=ops;v[eng+'_query']=tested
            if 'area' in v and 'disk' in v:assert v['area'][0]==v['disk'][0]
            tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(v));tmp.replace(f)
    with ThreadPoolExecutor(workers) as pool:list(pool.map(run,groups))
    print(mode,len(groups),flush=True)
if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4],int(sys.argv[5]))
