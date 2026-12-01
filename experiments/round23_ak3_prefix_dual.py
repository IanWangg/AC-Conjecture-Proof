"""Checkpoint disk and reduced-diagram proofs of the fixed-first suffix, including long powers."""
from functools import lru_cache
from pathlib import Path
from multiprocessing import Pool
import argparse,hashlib,json,os,subprocess,time
from round23_ak3_prefix import A,B,P
from round23_ak3_handle_queue import boundary
from round22_ak3_shared import inverse,necklace
from round22_ak3_prefix_disks import first_products
from round22_ak3_marking import charts
from round23_ak3_register import chart
from round23_ak3_duals import native
from round22_ak3_curvature import check as optimize
def known_raw(w,C):
    path=w/'prefix23'/(hashlib.sha256(C.encode()).hexdigest()+'.json')
    if not path.exists():return None
    v=json.loads(path.read_bytes())
    if 'area' in v and 'disk' in v:
        assert v['area']['values'][0]==v['disk']['values'][0]
        return v['area']['values'][0]
def pure_words(w):
    data=json.loads((w/'powers.json').read_bytes());words=set()
    for k,v in data.items():
        c,i,j=k.split('/');i,j=map(int,(i,j));a=A[i:]+A[:i];b=B[j:]+B[:j]
        for n in v['open']:words.add(necklace(a+c*n+b+c.swapcase()*n))
    return sorted(words,key=lambda z:(len(z),z))
def one(C):
    w,chartno,timeout=args.work,args.chart,args.seconds
    d=w/'prefix-proofs';d.mkdir(exist_ok=True);pairs=[(i,j) for i in (1,3,5) for j in (1,3)]
    if known_raw(w,C) is not None:return
    plans={}
    for n,m in pairs:
        if (n,m)==(5,3) and known_raw(w,C) is not None:break
        q=' '.join([C,B,P,str(n),str(m)]);h=hashlib.sha256(q.encode()).hexdigest();path=d/(h+'.json')
        if path.exists():
            z=json.loads(path.read_bytes());plans[n,m]=z['hit'],path.name;continue
        # A positive lower disk extends straight to larger admissible face counts.
        opts=sorted([(tuple(map(necklace,(C,B,P))), '')]+charts((C,B,P),2),key=lambda v:n*len(v[0][0])+m*len(v[0][1])+len(v[0][2]))
        Z,op=opts[chartno%len(opts)];test=' '.join([*Z,str(n),str(m)])
        record=dict(query=q,test=test,chart=op);chart(q,test,op)
        children=[plans.get((i,j)) for i,j in [(n-2,m),(n,m-2)] if i>=1 and j>=1]
        lo=next((s for s in children if s and s[0]),None)
        if lo:record.update(method='insertion',hit=1,child=lo[1])
        else:
            if all(v and not v[0] for v in children):
                ws,_=boundary(test+' 0');ws=sorted(map(necklace,ws))
                cert=optimize(ws,5)
                if cert:
                    native(w,ws,cert)
                    record.update(method='turns',proof=cert,hit=0,children=[u[1] for u in children])
            if 'method' not in record:
                outs={}
                for eng in ('area','disk'):
                    try:
                        val=subprocess.check_output([w/eng],input=test+'\n',text=True,timeout=timeout,
                                                     env=dict(os.environ,AK_DISK_CACHE='300000'))
                    except subprocess.TimeoutExpired:break
                    outs[eng]=list(map(int,val.split()[:4]))
                if len(outs)!=2:continue
                assert outs['area'][0]==outs['disk'][0];record.update(method='disk',hit=outs['area'][0],**outs)
        tmp=path.with_suffix('.'+str(os.getpid())+'.tmp');tmp.write_text(json.dumps(record,separators=(',',':')));tmp.replace(path);plans[n,m]=record['hit'],path.name
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('mode',choices=['powers','shell'])
    ap.add_argument('--workers',type=int,default=1);ap.add_argument('--radius',type=int,default=5);ap.add_argument('--reverse',action='store_true')
    ap.add_argument('--chart',type=int,default=0);ap.add_argument('--seconds',type=float,default=1.5)
    args=ap.parse_args();w=args.work
    rows=pure_words(w) if args.mode=='powers' else [C for d,C,_ in first_products(A,B,args.radius) if d==args.radius]
    if args.reverse:rows.reverse()
    with Pool(args.workers) as pool:
        for i,_ in enumerate(pool.imap_unordered(one,rows)):
            if i%150==0:print(i,len(rows),flush=True)
