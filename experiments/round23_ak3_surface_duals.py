"""Orientable Euler-genus obstructions after all feasible inverse-cuff deletions."""
import hashlib,json,sys,subprocess
from pathlib import Path
from collections import defaultdict
from round23_ak3_envelope_queue import tasks
from round23_ak3_pants_queue import existing,lookup
from round23_ak3_handle_queue import boundary
from round23_ak3_six_budget import excess
from round23_ak3_register import chart
from round22_ak3_shared import necklace
from round22_ak3_curvature import check as fit
from round22_ak3_curvature_verify import check
from round22_ak3_marking import charts
def run(w,h,i=0,nshards=1):
    known=existing(w);todo=tasks(w,True);pending=set();dest=w/'pants';dest.mkdir(exist_ok=True);cache=defaultdict(list);written=0
    def solve(a,b,p,i,j,g):
        nonlocal written
        ans=lookup(known[a,b,p],i,j,g)
        if ans:return ans
        q=' '.join(map(str,(a,b,p,i,j,g)))
        if q in pending:return None
        pending.add(q);A,B=excess(a,b,p);deps=[]
        for n,m in ((i-2,j),(i,j-2)):
            if n<A or m<B:continue
            v=solve(a,b,p,n,m,g)
            if not v or v[0]:return None
            deps.append([n,m,v[1]])
        options=[((a,b,p),'')]+charts((a,b,p),3);options.sort(key=lambda z:i*len(z[0][0])+j*len(z[0][1])+len(z[0][2]))
        z,ops=options[h%len(options)];test=' '.join(map(str,(*z,i,j,g)));chart(q,test,ops);ws,_=boundary(test);ws=sorted(map(necklace,ws));typ=tuple(sorted(set(ws)))
        limit=sum(map(len,ws))//2+2-len(ws)-2*g
        def good(c):
            try:t=check(ws,c)[0]
            except AssertionError:return False
            return t<c['scale']*limit
        corr=next((c for c in cache[typ] if good(c)),None)
        if corr is None:
            for k in (6,12):
                c=fit(ws,k,True)
                if c and good(c):corr=c;cache[typ].append(c);break
        if corr is None:return None
        val=check(ws,corr)[0];inp=[len(ws),*ws,corr['scale'],*corr['turn'],*corr['edge']]
        assert int(subprocess.check_output([w/'dual'],input=' '.join(map(str,inp))+'\n',text=True))==val
        file=dest/(hashlib.sha256(q.encode()).hexdigest()+'.json')
        if file.exists():return None
        obj=dict(query=q,test=test,chart=ops,method='dipole-turn',hit=0,total=val,proof=corr,children=deps)
        tmp=file.with_suffix('.dual-tmp');tmp.write_text(json.dumps(obj,separators=(',',':')));tmp.replace(file)
        ref='pants/'+file.name;known[a,b,p].append((i,j,g,0,ref));written+=1;return 0,ref
    todo=sorted(todo,key=lambda q:(not any(m in ('ABABA','ABABB') and r==7 for m,r,f,s in todo[q]),-len(todo[q]),q))
    for k,q in enumerate(todo):
        a,b,p,x,y,g=q.split()
        if int(hashlib.sha256(' '.join((a,b,p)).encode()).hexdigest(),16)%nshards!=i:continue
        solve(a,b,p,int(x),int(y),int(g))
        if k%100==0:print(k,written,len(pending),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
