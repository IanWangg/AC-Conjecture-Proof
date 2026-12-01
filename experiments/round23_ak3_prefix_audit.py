"""Reconstruct the two axis-distance menus, chart transports and all fixed-first proof dependencies."""
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
import gzip,hashlib,json,subprocess,sys
from round23_ak3_prefix import A,B,P
from round23_ak3_register import chart
from round23_ak3_handle_queue import boundary
from round22_ak3_shared import necklace,inverse
from round22_ak3_curvature_verify import check
from round22_ak3_prefix_disks import first_products
def sha(q):return hashlib.sha256(q.encode()).hexdigest()
def verify(w):
    menus={}
    for sg,b,maxd in [('+',B,5),('-',inverse(B),4)]:
        py={C:d for d,C,_ in first_products(A,b,maxd)}
        native=subprocess.check_output([w/'firstclasses',str(maxd)],input=A+' '+b+'\n',text=True).splitlines()
        cpp={C:int(d) for d,C in map(str.split,native[1:])}
        assert int(native[0])==len(cpp)==len(py) and cpp==py;menus[sg]=py
    rims={necklace(P),necklace(inverse(P))}
    fixed={};pwr=set();partial=Counter()
    def save(C,hit):
        if C in fixed:assert fixed[C]==hit
        fixed[C]=hit
    old=json.loads(gzip.decompress(Path('certificates/round22_ak3_first_products.json.gz').read_bytes()))
    # Check the length-one premises used by the power specialization.
    for k,v in old.items():
        C,b,p,n,m=v['query'].split()
        if b==B and necklace(p) in rims and (n,m)==('5','3') and menus['+'].get(C)==1:
            assert v['area'][0]==v['disk'][0]==0;save(C,0)
    assert all(C in fixed for C,d in menus['+'].items() if d==1)
    for f in (w/'first-products').glob('*.json'):
        r=json.loads(f.read_bytes());q=r['query'];C,b,p,n,m=q.split()
        assert sha(q)==f.stem and b==B and necklace(p) in rims and (n,m)==('5','3')
        chart(q,r.get('decision_query',q),r.get('chart',''))
        v=r['area'][0];assert v==r['disk'][0];save(C,v)
    for f in (w/'prefix23').glob('*.json'):
        r=json.loads(f.read_bytes());C=r['C'];assert sha(C)==f.stem and menus['+'][C]==r['depth']
        q=' '.join([C,B,P,'5','3'])
        for s in ('area','disk'):
            if s in r:chart(q,r[s]['query'],r[s]['chart'])
        if 'area' in r and 'disk' in r:
            v=r['area']['values'][0];assert v==r['disk']['values'][0];save(C,v)
        else:partial['area' if 'area' in r else 'disk']+=1
    records={f.name:json.loads(f.read_bytes()) for f in (w/'prefix-proofs').glob('*.json')}
    @lru_cache(None)
    def audit(f):
        r=records[f];q=r['query'];C,b,p,n,m=q.split();n,m=int(n),int(m)
        assert sha(q)+'.json'==f and b==B and p==P and n in (1,3,5) and m in (1,3)
        chart(q,r['test'],r['chart'])
        children={(i,j) for i,j in [(n-2,m),(n,m-2)] if i>=1 and j>=1}
        if r['method']=='turns':
            assert not r['hit'];expected={sha(' '.join([C,B,P,str(i),str(j)]))+'.json' for i,j in children}
            assert expected==set(r['children']) and not any(audit(t) for t in expected)
            ws,_=boundary(r['test']+' 0');ws=sorted(map(necklace,ws));proof=r['proof'];v,_=check(ws,proof)
            fields=[len(ws),*ws,proof['scale'],*proof['turn'],*proof['edge']]
            assert int(subprocess.check_output([w/'dual'],input=' '.join(map(str,fields))+'\n',text=True))==v
        elif r['method']=='insertion':
            assert r['hit'] and audit(r['child']);z=records[r['child']]['query'].split()
            assert z[:3]==[C,B,P] and tuple(map(int,z[3:])) in children
        else:assert r['method']=='disk' and r['hit']==r['area'][0]==r['disk'][0]
        return r['hit']
    for key,r in records.items():
        hit=audit(key);C,b,p,n,m=r['query'].split()
        if (n,m)==('5','3'):save(C,hit)
    counts={}
    for s,d in [('+',4),('-',4),('+',5)]:
        words={C for C,k in menus[s].items() if k==d};t=Counter(str(fixed.get(C,'open')) for C in words)
        counts[s+str(d)]=dict(total=len(words),outcomes=dict(t))
        if d==4:assert t=={'0':1782}
    powers=json.loads((w/'powers.json').read_bytes());available=Counter();open_pairs=[]
    for label,v in powers.items():
        c,i,j=label.split('/');i,j=int(i),int(j);a=A[i:]+A[:i];b=B[j:]+B[:j]
        for n in v['open']:
            C=necklace(a+c*n+b+inverse(c*n));pwr.add(C);available[n,str(fixed.get(C,'open'))]+=1
            if fixed.get(C)!=0:open_pairs.append([label,n,C])
    return dict(shell=counts,partial_engines=dict(partial),power_pairs={f'{k}/{h}':v for (k,h),v in sorted(available.items())},
                power_open=open_pairs,distinct_power_classes=len(pwr),proof_nodes=len(records),method_counts=dict(Counter(r['method'] for r in records.values())))
if __name__=='__main__':
    w=Path(sys.argv[1]);r=verify(w);(w/'prefix-summary.json').write_text(json.dumps(r,indent=2));print(r['shell'],r['power_pairs'])
