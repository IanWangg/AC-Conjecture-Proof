"""Prove six-product disk negatives by dipole deletion and checked turn duals."""
import json,gzip,os,subprocess,sys,hashlib
from pathlib import Path
from collections import defaultdict
from round23_ak3_six import universe
from round23_ak3_six_budget import gather,decision,excess
from round23_ak3_handle_queue import boundary
from round23_ak3_register import inherited,chart
from round22_ak3_shared import inverse,necklace
from round22_ak3_curvature import check as optimize
from round22_ak3_curvature_verify import check
from round22_ak3_marking import charts

def native(w,ws,p):
    fields=[len(ws),*ws,p['scale'],*p['turn'],*p['edge']]
    out=subprocess.check_output([w/'dual'],input=' '.join(map(str,fields))+'\n',text=True)
    assert int(out)==check(ws,p)[0]

def main(w,which,off,shard=0,total=1):
    folder=w/'duals';folder.mkdir(exist_ok=True);known=gather(w)
    for key,rows in inherited().items():known[key]+=rows
    unknown=set();duals=defaultdict(list);count=0
    def solve(a,b,p,n,m):
        nonlocal count
        q=' '.join(map(str,(a,b,p,n,m)))
        ds=decision(known[a,b,p],n,m)
        if ds:return min(ds)[0],min(ds)[-1]
        if q in unknown:return None,None
        unknown.add(q)
        lo,hi=excess(a,b,p);children=[]
        for i,j in [(n-2,m),(n,m-2)]:
            if i<lo or j<hi:continue
            h,ref=solve(a,b,p,i,j)
            if h!=0:return h,ref
            children.append(ref)
        opts=[((a,b,p),'')]+charts((a,b,p),2)
        opts.sort(key=lambda item:n*len(item[0][0])+m*len(item[0][1])+len(item[0][2]))
        for z,ops in opts[which:which+1]:
            query=' '.join([*z,str(n),str(m)]);ws,_=boundary(query+' 0')
            ws=sorted(map(necklace,ws));typ=tuple(sorted(set(ws)))
            cert=None
            for test in duals[typ]:
                try:check(ws,test)
                except AssertionError:continue
                cert=test;break
            if cert is None:
                for k in (5,9):
                    cert=optimize(ws,k)
                    if cert:break
                if cert is None:continue
                duals[typ].append(cert)
            native(w,ws,cert);chart(q,query,ops)
            data=dict(query=q,chart=ops,test=query,children=children,proof=cert)
            pth=folder/(hashlib.sha256(q.encode()).hexdigest()+'.json');tmp=pth.with_suffix('.tmp')
            tmp.write_text(json.dumps(data,separators=(',',':')));tmp.replace(pth)
            ref='duals/'+pth.name;known[a,b,p].append((n,m,0,ref));count+=1
            return 0,ref
        return None,None
    todo=list(universe());todo=todo[off:]+todo[:off]
    todo=[q for q in todo if int(hashlib.sha256(" ".join(q.split()[:3]).encode()).hexdigest(),16)%total==shard]
    for k,q in enumerate(todo):
        a,b,p,n,m=q.split();solve(a,b,p,int(n),int(m))
        if k%100==0:print(k,count,len(unknown),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),*map(int,sys.argv[4:]))
