"""Marked complementary surfaces and balanced off-rim components for the AAABBB six-product roots."""
from pathlib import Path
from collections import Counter,defaultdict
import hashlib,json,subprocess,sys
from round23_ak3_six import universe
from round23_ak3_six_budget import excess,gather,decision
from round23_ak3_register import inherited,chart
from round23_ak3_handle_queue import boundary
from round23_ak3_prefix_atlas import common,prefix
from round22_ak3_shared import inverse,necklace
from round22_ak3_disks_collect import digest
from round22_ak3_disk_atlas import DiskAtlas
from round22_ak3_marking import charts
def roots(w):
    db=gather(w)
    for k,vs in inherited().items():db[k]+=vs
    ret=[]
    for q,labels in universe().items():
        ls=[z for z in labels if z[0]=='AAABB']
        if not ls:continue
        a,b,p,n,m=q.split();ds=decision(db[a,b,p],int(n),int(m));assert ds
        if ds[0][0]:ret.append((q,ls))
    return sorted(ret)
def prepare(w,index):
    if index==4:
        q='xxyXYY xxYxYxYXyxY XXyXyXyXy 3 11';labels=[v for v in universe()[q] if v[0]=='AAABA']
        assert sum(len(v[-1]) for v in labels)==16
    else:q,labels=roots(w)[index]
    a,b,p,n,m=q.split();n,m=int(n),int(m);opts=[((a,b,p),'')]+charts((a,b,p),3)
    opts.sort(key=lambda z:(n*len(z[0][0])+m*len(z[0][1])+len(z[0][2]),len(z[1]),z[1]))
    (a,b,p),op=opts[0];a,b,p=map(necklace,(a,b,p));actual=' '.join(map(str,(a,b,p,n,m)));chart(q,actual,op)
    folder=w/'switch-atlas'/str(index);(folder/'nodes').mkdir(exist_ok=True,parents=True)
    lo,hi=excess(a,b,p);lines=[' '.join(map(str,(a,b,p,x,y))) for x in range(lo,n+1,2) for y in range(hi,m+1,2)]
    cell=folder/'menu.json'
    if cell.exists():return json.loads(cell.read_bytes())
    vals={}
    for eng in ('area','disk'):
        rows=subprocess.check_output([w/eng],input='\n'.join(lines)+'\n',text=True).splitlines()
        assert len(rows)==len(lines);vals[eng]=[list(map(int,t.split()[:4])) for t in rows]
    pieces={};balance=set()
    for j,line in enumerate(lines):
        hit=vals['area'][j][0];assert hit==vals['disk'][j][0]
        if not hit:continue
        x,y=map(int,line.split()[3:]);ws,_=boundary(line+' 0')
        pieces['r-'+str(x)+'-'+str(y)]=sorted(map(necklace,ws))
        for i in range((n-x)//2+1):
            for k in range((m-y)//2+1):
                if i+k:balance.add((i,k))
    for i,k in balance:pieces['b-'+str(i)+'-'+str(k)]=sorted(map(necklace,[a,inverse(a)]*i+[b,inverse(b)]*k))
    r=dict(query=q,chart=op,actual=actual,labels=labels,queries=lines,values=vals,pieces=pieces)
    cell.write_text(json.dumps(r));print(index,actual,sorted(pieces),flush=True)
    return r
def run(w,index):
    r=prepare(w,index);d=w/'switch-atlas'/str(index);a,b,p,n,m=r['actual'].split();atlas=DiskAtlas(w,d,'skip');atlas.folder=d/'oracle';atlas.folder.mkdir(exist_ok=True);atlas.set_pair([a,b]);out={}
    try:
        for tag,ws in sorted(r['pieces'].items(),key=lambda v:(len(v[1]),sum(map(len,v[1])))):
            states=atlas.atlas(tuple(ws));out[tag]=dict(node=digest(ws),states=len(states))
            if tag=='r-'+n+'-'+m:
                hits=Counter()
                for st in states:
                    for mode,row,i,f,ss in r['labels']:
                        yes=common(st,ws,[a,b],f,{prefix(mode,s) for s in ss})
                        hits.update(s for s in ss if yes[prefix(mode,s)])
                out[tag]['counts']=hits
            tmp=d/'summary.tmp';tmp.write_text(json.dumps(out));tmp.replace(d/'summary.json');print(index,tag,len(states),flush=True)
    finally:atlas.close()
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
