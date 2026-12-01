"""For the single-switch six-product family, a fixed first row leaves an exact fixed-donor disk."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import argparse,hashlib,json,os,subprocess,time
from round23_ak3_six import universe
from round23_ak3_six_budget import gather,decision
from round23_ak3_register import inherited,chart
from round22_ak3_shared import inverse,necklace
from round22_ak3_marking import charts
from round22_ak3_prefix_disks import first_products
def groups(w):
    known=gather(w)
    for k,vs in inherited().items():known[k]+=vs
    out={}
    for q,ls in universe().items():
        a,b,p,n,m=q.split();ds=decision(known[a,b,p],int(n),int(m))
        for mode,row,k,f,signs in ls:
            if mode!='ABBBB':continue
            assert ds,'the flat sphere census for ABBBB is incomplete'
            if not ds[0][0]:continue
            for sig in signs:
                U,V=((a,b),(b,a))[f];key=(row,f,sig[0],U,V,p)
                out.setdefault(key,set()).add(sig)
    return out
def inputs(w,R):
    plans=groups(w);jobs={}
    @lru_cache(None)
    def variants(a,b):return list(first_products(a,b,R))
    for (row,f,s,U,V,p),sigs in plans.items():
        for d,C,(a,z,b) in variants(U,V if s=='+' else inverse(V)):
            q=' '.join([C,V,p,'5','1'])
            jobs.setdefault(q,[]).append([row,f,s,p,d,a,z,b,sorted(sigs)])
    return jobs
def main(z):
    w=z.work;folder=w/'fixed-six';folder.mkdir(exist_ok=True);jobs=inputs(w,z.radius)
    def one(item):
        q,labels=item
        if min(t[4] for t in labels)<z.minimum:return
        path=folder/(hashlib.sha256(q.encode()).hexdigest()+'.json')
        r=json.loads(path.read_bytes()) if path.exists() else dict(query=q,labels=labels)
        if all(k in r for k in ('area','disk')):return
        C,V,P,_,_=q.split();opts=[((C,V,P),'')]+charts((C,V,P),2)
        opts.sort(key=lambda o:5*len(o[0][0])+len(o[0][1])+len(o[0][2]));vals,op=opts[z.chart%len(opts)]
        actual=' '.join([*vals,'5','1']);chart(q,actual,op)
        for eng in ('area','disk'):
            if eng in r:continue
            start=time.monotonic()
            try:o=subprocess.check_output([w/eng],input=actual+'\n',text=True,timeout=z.seconds,env=dict(os.environ,AK_DISK_CACHE='250000'))
            except subprocess.TimeoutExpired:continue
            r[eng]=list(map(int,o.split()[:4]));r[eng+'_chart']=op;r[eng+'_test']=actual;r[eng+'_seconds']=round(time.monotonic()-start,3)
            tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(r,separators=(',',':')));tmp.replace(path)
        if all(k in r for k in ('area','disk')):
            assert r['area'][0]==r['disk'][0]
            if r['area'][0]:print('POSITIVE EXACT FIXED DONOR',q,labels,flush=True)
    print(len(jobs),'fixed-donor queries through radius',z.radius,flush=True)
    with ThreadPoolExecutor(z.workers) as pool:list(pool.map(one,jobs.items()))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('--workers',type=int,default=6);a.add_argument('--radius',type=int,default=3);a.add_argument('--minimum',type=int,default=0)
    a.add_argument('--seconds',type=float,default=8);a.add_argument('--chart',type=int,default=0);main(a.parse_args())
