"""Split a hard flat corridor query on a chosen letter of a monotone primitive rim."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import hashlib,json,os,sys,subprocess
from round23_ak3_six_budget import excess
from round23_ak3_register import chart,independent
from round23_ak3_prefix import A,B
from round22_ak3_shared import inverse,necklace
from round22_ak3_marking import charts
def root():return independent((A,B),'ABABB',0,'++++-+')
def options(query):
    a,b,r,n,m=query.split();n,m=int(n),int(m);assert not set(r)&set(inverse(r))
    from round23_ak3_handle_queue import boundary
    cuffs,_=boundary(query+' 0')
    # The documented signed boundary chooses r itself as distinguished cuff.
    assert cuffs[-1]==r
    plans=[]
    for j,c in enumerate(r):
        rw=r[j:]+r[:j];out={}
        for t in sorted(set(cuffs[:-1])):
            for k in range(len(t)):
                if t[k]!=c.swapcase():continue
                v=t[k:]+t[:k];merged=necklace(rw[1:]+v[1:]);assert merged
                z=min(merged,necklace(inverse(merged)));h=int(t in (a,inverse(a)) or necklace(t) in (necklace(a),necklace(inverse(a))))
                out[' '.join(map(str,(a,b,z,n-h,m-1+h)))]=[j,k,t]
        plans.append(out)
    return plans
def main(w,sec,workers):
    d=w/'corridor-sew';d.mkdir(exist_ok=True);q=root();p=options(q)
    def key(z):return sum(len(k.split()[2]) for k in z)/max(1,len(z))
    ix=min(range(len(p)),key=lambda i:(len(p[i]),key(p[i])));allq=p[ix]
    tasks=sorted(set.union(*(set(plan) for plan in p)),key=lambda k:(k not in allq,len(k.split()[2]),k))
    def job(line):
        f=d/(hashlib.sha256(line.encode()).hexdigest()+'.json');r=json.loads(f.read_bytes()) if f.exists() else dict(query=line)
        if all(e in r for e in ('area','disk')):return
        a,b,p,n,m=line.split();opts=[((a,b,p),'')]+charts((a,b,p),2)
        vs,op=min(opts,key=lambda v:len(v[0][0])*int(n)+len(v[0][1])*int(m)+len(v[0][2]))
        query=' '.join([*vs,n,m]);chart(line,query,op)
        for e in ('area','disk'):
            if e in r:continue
            try:s=subprocess.check_output([w/e],input=query+'\n',text=True,timeout=sec,env=dict(os.environ,AK_DISK_CACHE='500000'))
            except subprocess.TimeoutExpired:continue
            r[e]=list(map(int,s.split()[:4]));r.update(test=query,chart=op)
            tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(r));tmp.replace(f)
        if 'area' in r and 'disk' in r:assert r['area'][0]==r['disk'][0]
    print(len(tasks),'distinct joined rims. Canonical pivot:',ix,len(allq),flush=True)
    if sec>0:
        with ThreadPoolExecutor(workers) as pool:list(pool.map(job,tasks))
    vals={}
    for f in d.glob('*.json'):
        v=json.loads(f.read_bytes())
        if 'area' in v and 'disk' in v:assert v['area'][0]==v['disk'][0];vals[v['query']]=v['area'][0]
    cert=None
    for opt in p:
        if any(vals.get(k)==1 for k in opt):
            k=next(k for k in opt if vals.get(k)==1);cert=dict(hit=1,terms=[(k,opt[k])]);break
        if all(vals.get(k)==0 for k in opt):cert=dict(hit=0,terms=list(opt.items()));break
    z=dict(query=q,checked=len(vals),total=len(tasks),pivots=[len(o) for o in p],certificate=cert)
    (w/'corridor-sew-summary.json').write_text(json.dumps(z));print(z,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]))
