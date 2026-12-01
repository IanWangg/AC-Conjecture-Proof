"""Cross-check the normalized six-product sign menu and compile traceable decisions."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import gzip,hashlib,json,sys
from round23_ak3_six import universe
from round23_ak3_six_budget import gather,decision
from round23_ak3_handles import profiles
from round22_ak3_menu import menu
from round22_ak3_shared import necklace,inverse

def rimword(x,y):
    # A monotone lattice path below the diagonal of the primitive rectangle.
    from math import gcd
    p,q=abs(x),abs(y);assert gcd(p,q)==1
    if not p:w='y'
    else:w=''.join('x'+'y'*((i+1)*q//p-i*q//p) for i in range(p))
    w=w.translate(str.maketrans('xy',('x' if x>=0 else 'X')+('y' if y>=0 else 'Y')))
    return min(necklace(w),necklace(inverse(w)))

def independent(pair,mode,f,sign):
    v=[(1,0,1,0),(0,1,0,1)]
    for k,c in enumerate(mode+mode[-1]):
        r=f^(c=='B');a,b=v[r],v[1-r];s=1 if sign[k]=='+' else -1
        v[r]=(a[0]+s*b[0],a[1]+s*b[1],a[2]+b[2],a[3]+b[3])
    x,y,n,m=v[r];A,B=pair
    slope=[x*(A.count(c)-A.count(c.upper()))+y*(B.count(c)-B.count(c.upper())) for c in 'xy']
    return ' '.join([*pair,rimword(*slope),str(n),str(m)])
def inverse_chart(word,steps):
    for step in steps:
        c=step.lower();d='y' if c=='x' else 'x'
        if step.isupper():d=d.upper()
        word=word.replace(c,c+d).replace(c.upper(),d.swapcase()+c.upper())
        word=necklace(word)
    return necklace(word)
def chart(q,test,steps):
    a=q.split();b=test.split();assert a[3:]==b[3:]
    for x,y in zip(a[:3],b[:3]):
        assert inverse_chart(x,steps)==necklace(y) and inverse_chart(y,steps[::-1].swapcase())==necklace(x)
def inherited():
    archive=json.loads(gzip.decompress(Path('certificates/round22_ak3_spheres.json.gz').read_bytes()))
    pairs=[l.split() for l in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
    @lru_cache(None)
    def menus(m,r):return menu(m,pairs[r-1])
    out=defaultdict(list)
    for name,item in archive['five'].items():
        m,r,i=name.split('-');r=int(r);i=int(i);e=menus(m,r)[i];a,b=pairs[r-1]
        n,N,k,K=e['multiplicities'];p=e['boundary'][-1];p=min(necklace(p),necklace(inverse(p)))
        node=archive['nodes'][item['node']]
        assert sorted(map(necklace,e['boundary']))==node['words']
        out[a,b,p].append((n+N,k+K,int(node['hit']),'round22/'+name))
    return out
def build(w):
    known=gather(w);old=inherited()
    for k in old:known[k]+=old[k]
    from round23_ak3_surface_register import flat_surface_evidence
    for key,rs in flat_surface_evidence(w).items():known[key]+=rs
    paired=0
    for folder in ('six','six-budget'):
        for p in (w/folder).glob('*.json'):
            r=json.loads(p.read_bytes());q=r['query'];assert hashlib.sha256(q.encode()).hexdigest()==p.stem
            if all(s in r for s in ('area','disk')):
                for s in ('area','disk'):chart(q,r.get(s+'_query',q),r.get(s+'_chart',''))
                paired+=1
    # A negative genus receipt is an ordinary obstruction for the listed signed histories.
    negatives={};handled=Counter();by=profiles()
    for p in sorted((w/'handles').glob('*.json')):
        v=json.loads(p.read_bytes());q=v['query'];assert v['checked']==v['native'][0]
        handled[v['checked']]+=1
        if not v['checked']:
            for m,r,f,s in by[q]:negatives.setdefault((m,r,f,s),'handles/'+p.name)
    from round23_ak3_profiles import cross_profiles
    cross={};twisted=Counter()
    cp=cross_profiles()
    for p in sorted((w/'crosscaps').glob('*.json')):
        v=json.loads(p.read_bytes());assert v['cpp'][0]==v['python'];twisted[v['python']]+=1
        if not v['python']:
            for m,r,f,s in cp[v['query']]:cross.setdefault((m,r,f,s),'crosscaps/'+p.name)
    from round23_ak3_surface_register import surfaces,atlases
    surface=surfaces(w);atlas=atlases(w)
    register={};counts=defaultdict(Counter);qs=universe()
    for query,labels in qs.items():
        a,b,p,n,m=query.split();n=int(n);m=int(m);d=decision(known[a,b,p],n,m)
        assert all((u-n)%2==(v-m)%2==0 for h,u,v,f in d)
        assert len({h for h,u,v,f in d})<=1
        sphere=None;ref=None
        if d:
            h,i,j,ref=min(d,key=lambda t:(abs(t[1]-n)+abs(t[2]-m),t[-1]));sphere=int(h)
        for mode,row,idx,first,ss in labels:
            for s in ss:
                assert independent((a,b),mode,first,s)==query
                key=f'{mode}/{row}/{first}/{s}';assert key not in register
                handle=negatives.get((mode,row,first,s))
                cc=cross.get((mode,row,first,s))
                marked=atlas.get(key)
                surf=surface(a,b,p,mode,row,first,s) if sphere!=0 and not handle and not cc else None
                ordinary='excluded' if sphere==0 or handle or cc or surf or marked is not None else 'open'
                register[key]=dict(index=idx,query=query,sphere=sphere,sphere_receipt=ref,handle=handle,crosscap=cc,surface=surf,atlas=marked,ordinary=ordinary)
                counts[mode][f'sphere_{sphere}']+=1;counts[mode][ordinary]+=1
                if marked is not None and sphere!=0 and not handle and not cc:counts[mode]['marked_after_handles']+=1
                if surf and marked is None:counts[mode]['new_surface']+=1
                if handle and sphere!=0:counts[mode]['new_handle']+=1
                if cc and not handle and sphere!=0:counts[mode]['new_crosscap']+=1
    assert len(register)==15*9*2*64
    pairs=[l.split() for l in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
    for r,pair in enumerate(pairs,1):
        for f in (0,1):
            for ss in product('+-',repeat=6):
                s=''.join(ss);q=independent(pair,'AAAAA',f,s)
                register[f'AAAAA/{r}/{f}/{s}']=dict(query=q,sphere=0,sphere_receipt='round20/fixed-donor',ordinary='excluded')
    counts['AAAAA'].update(excluded=1152,sphere_0=1152)
    return register,dict(queries=len(qs),paired_spheres=paired,dual_leaves=len(list((w/'duals').glob('*.json'))),
                         paired_handles=dict(handled),paired_crosscaps=dict(twisted),modes=counts)
if __name__=='__main__':
    w=Path(sys.argv[1]);rows,stats=build(w)
    with gzip.open(w/'six-register.json.gz','wt') as f:json.dump(rows,f,separators=(',',':'),sort_keys=True)
    (w/'six-summary.json').write_text(json.dumps(stats,indent=2));print(json.dumps(stats))
