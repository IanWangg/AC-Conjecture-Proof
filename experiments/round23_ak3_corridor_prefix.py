"""Specialize the 24 six-product extensions to actual first rows of a prescribed axis distance."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict,Counter
import hashlib,json,gzip,os,subprocess,sys
from round23_ak3_extensions import keys
from round23_ak3_register import chart,independent
from round22_ak3_shared import inverse,necklace
from round22_ak3_marking import charts
from round22_ak3_prefix_disks import first_products
A='xxyXYY';B='xxYxYxYXyxY'
def jobs(w,R):
    specs=defaultdict(list);ds={}
    for s,donor in (('+',B),('-',inverse(B))):
        forms={(d,C) for d,C,_ in first_products(A,donor,R)}
        lines=subprocess.check_output([w/'firstclasses',str(R)],input=A+' '+donor+'\n',text=True).splitlines()
        assert forms=={(int(d),C) for d,C in (t.split() for t in lines[1:])} and len(forms)==int(lines[0])
        ds[s]=forms
    for key in keys():
        mode,_,_,s=key.split('/');original=independent((A,B),mode,0,s)
        for d,C in sorted(ds[s[0]]):
            q=independent((C,B),mode[1:],0,s[1:]);_,_,rim,n,m=q.split();assert rim==original.split()[2]
            # Separately expand signed lists of the two fixed source classes.
            rows=[[1],[2]]
            for target,eps in zip(mode[1:]+mode[-1],s[1:]):
                r=int(target=='B');v=rows[1-r]
                rows[r]=rows[r]+(v if eps=='+' else [-x for x in reversed(v)])
            assert (n,m)==tuple(str(sum(abs(i)==h for i in rows[r])) for h in (1,2))
            specs[q].append([key,d])
    return specs
def main(w,R,mode,budget,nworkers):
    todo=jobs(w,R);folder=w/'corridor-prefix';folder.mkdir(exist_ok=True)
    def path(q):return folder/(hashlib.sha256(q.encode()).hexdigest()+'.json')
    def check(q):
        file=path(q);r=json.loads(file.read_bytes()) if file.exists() else dict(query=q)
        if all(e in r for e in ('area','disk')):return
        C,V,P,n,m=q.split()
        opts=[((C,V,P),'')]+charts((C,V,P),2)
        ws,steps=min(opts,key=lambda v:int(n)*len(v[0][0])+int(m)*len(v[0][1])+len(v[0][2]))
        actual=' '.join([*ws,n,m]);chart(q,actual,steps)
        for engine in ('area','disk'):
            if engine in r:continue
            try:ans=subprocess.check_output([w/engine],input=actual+'\n',text=True,timeout=budget,env=dict(os.environ,AK_DISK_CACHE='300000'))
            except subprocess.TimeoutExpired:continue
            r[engine]=list(map(int,ans.split()[:4]));r['chart']=steps;r['test']=actual
            temp=file.with_suffix('.tmp');temp.write_text(json.dumps(r));temp.replace(file)
    if mode=='run':
        ordered=sorted(todo,key=lambda q:(min(d for k,d in todo[q]),len(q.split()[2]),q))
        with ThreadPoolExecutor(nworkers) as pool:list(pool.map(check,ordered))
    elif mode!='check':raise ValueError(mode)
    counts=defaultdict(Counter);labels=defaultdict(Counter);evidence={}
    for q,ls in todo.items():
        f=path(q);hit='open'
        if f.exists():
            v=json.loads(f.read_bytes());assert v['query']==q;chart(q,v['test'],v['chart'])
            if 'area' in v and 'disk' in v:
                assert v['area'][0]==v['disk'][0];hit=str(v['disk'][0])
        counts[min(d for k,d in ls)][hit]+=1
        for k,d in ls:labels[k+'/'+str(d)][hit]+=1
        evidence[q]=dict(signed_classes=ls,sphere=hit)
    report=dict(radius=R,queries=len(todo),by_distance=counts,by_extension=labels)
    (w/'corridor-prefix-summary.json').write_text(json.dumps(report,indent=2));print('corridor fixed prefixes',dict(counts),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),int(sys.argv[5]))
