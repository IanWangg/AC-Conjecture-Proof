"""Flat forward and reverse necessities for three ordinary row products between two markings."""
import collections,gzip,itertools,json,os,subprocess,sys
from functools import lru_cache
from pathlib import Path
from round01_ak3_archive import cyclic_key,min_rotation,cyclic_word,pair_key
from elementary_verify import inverse,reduce
from free_waypoint_search import expand_edge
from round22_ak3_search_strict import control_check
ref={};exec(Path('experiments/round22_ak3_search_audit.py').read_text().split('w=Path(sys.argv[1])')[0],ref)
frame,images,orbit,vec=(ref[k] for k in ('frame','images','orbit','vector'))
w=Path(sys.argv[1]).resolve()
os.environ.setdefault('AK_DISK_CACHE','80000')
def query(orig,leaves,target):
    a,b=orig;n=sum(abs(i)==1 for i in leaves);m=len(leaves)-n
    x,y=vec(a);u,v=vec(b);i=leaves.count(1)-leaves.count(-1);j=leaves.count(2)-leaves.count(-2)
    assert vec(target)==(i*x+j*u,i*y+j*v)
    return (cyclic_key(a),cyclic_key(b),cyclic_key(target),n,m)
def leaves(moves):
    p=[[1],[2]]
    for i,s in moves:
        v=p[1-i];p[i]=p[i]+(v if s==1 else [-k for k in reversed(v)])
    return p
@lru_cache(150000)
def shorten(q):
    p=q[:3];n,m=q[3:];weights=(n,m,1)
    def length(t):return sum(k*len(s) for k,s in zip(weights,t))
    while True:
        choices=[(images(p,*chart),back) for chart,back in [
            (('xy','y'),('xY','y')),(('xY','y'),('xy','y')),
            (('x','yx'),('x','yX')),(('x','yX'),('x','yx'))]]
        new,inv=min(choices,key=lambda v:length(v[0]))
        if length(new)>=length(p):break
        assert tuple(map(min_rotation,images(new,*inv)))==tuple(map(min_rotation,p))
        p=new
    return (*map(cyclic_key,p),n,m)
from round23_ak3_search_subwords import check as discrepancy
evidence={}
@lru_cache(250000)
def fast(q):
    a,b,t,n,m=q
    if n+m==1:return int((a if n else b)==t)
    if n+m==2:
        assert n==m==1
        return int(subprocess.check_output([w/'three'],input=f'{a} {b} {t}\n',text=True).strip())
    for tag,chart in [('original',q),('shortened',shorten(q))]:
        cert=discrepancy(chart)
        if cert:
            evidence[q]=[tag,*cert]
            return 0
    return None

@lru_cache(250000)
def decide(q):
    known=fast(q)
    if known is not None:return known
    a,b,t,n,m=shorten(q);raw=f'{a} {b} {t} {n} {m}\n'
    vals=[]
    for engine in ('area','disk'):
        try:vals.append(int(subprocess.check_output([w/engine],input=raw,text=True,timeout=8).split()[0]))
        except subprocess.TimeoutExpired:return None
    assert vals[0]==vals[1];return vals[0]
def solve(f,r,fixture=None,depth=3,slow=True):
    ends=set()
    for a,b in orbit(frame(r)):
        if vec(a)[0]==0:a,b=b,a
        ends.add((a if vec(a)[0]==1 else inverse(a),b if vec(b)[1]==1 else inverse(b)))
    results=collections.Counter();details=[];reasons=[];exact_control=False
    for slot in (0,1):
        base=frame((f[slot],f[1-slot]))
        for extra in itertools.product(range(2),repeat=depth-1):
            mode=(0,*extra)
            for signs in itertools.product((1,-1),repeat=depth):
                moves=list(zip(mode,signs))
                forward=leaves(moves);reverse=leaves([(i,-s) for i,s in reversed(moves)])
                p=base
                for i,s in moves:
                    chart=('x'+('Y' if s==1 else 'y'),'y') if i==0 else ('x','y'+('X' if s==1 else 'x'))
                    p=images(p,*chart)
                for end in sorted(ends):
                    qs=[query(p,forward[i],end[i]) for i in range(2)]+[query(end,reverse[i],p[i]) for i in range(2)]
                    # Cheap necessary equations first. A timeout leaves that test open.
                    qs.sort(key=lambda t:(sum(t[3:]),len(t[0])*t[3]+len(t[1])*t[4]+len(t[2])))
                    status='all_flat_positive'
                    reason=None
                    for number,q in enumerate(qs):
                        if fast(q)==0:
                            reason=[number,*evidence.get(q,[])];status='excluded';break
                    for number,q in ([] if reason is not None else enumerate(qs)):
                        verdict=decide(q) if slow else fast(q)
                        if verdict==0:
                            status='excluded';reason=[number,*evidence.get(q,[])];break
                        if verdict is None:status='open'
                    reasons.append(reason);results[status]+=1
                    if status!='excluded':details.append([slot,mode,signs,end,status])
                    if fixture==(slot,mode,signs) and (status=='all_flat_positive' or (not slow and status=='open')):exact_control=True
    if fixture:assert exact_control,(fixture,results)
    return dict(markings=len(ends),decisions=results,survivors=details,first_negative=reasons)
base=w/'three-budget.json'
data=json.loads(base.read_text()) if base.exists() else dict(controls={},pairs={})
if not data['controls']:
    proofs={}
    for extra in itertools.product(range(2),repeat=2):
        root=('xxYYY','xyxYXY');mode=(0,*extra);sign=(1,-1,1)
        p=list(root);state=root;ops=[]
        for i,s,q in zip(mode,sign,('xyYx','Y','xy')):
            u=p[i];v=p[1-i] if s==1 else inverse(p[1-i]);q=reduce(q)
            state,add=expand_edge(state,(i,u,v,q));ops+=add;p[i]=cyclic_word(reduce(u+q+v+inverse(q)))
        proof=dict(format='ordinary-ac-elementary-v1',start=list(root),target=list(state),moves=ops)
        assert pair_key(p)==pair_key(state)
        target=pair_key(images(p,'y','xy'));key=''.join('AB'[i] for i in mode)
        val=solve(root,target,(0,mode,sign));val.pop('survivors');val.pop('first_negative')
        data['controls'][key]=dict(val,strict=control_check(w,proof));proofs[key]=proof
    with gzip.open(w/'three-controls.json.gz','wt') as f:json.dump(proofs,f)
scores=[]
for path in [*w.glob('bulk-*.json'),*w.glob('group-*.json'),*w.glob('descent-pass-*.json'),w/'open-result.json',w/'corridor-result.json',w/'rescue-result.json',w/'targeted-result.json',*w.glob('follow-result.json')]:
    if path.stem=='bulk-control':continue
    j=json.loads(path.read_text())
    for gap,length,a,b,u in j.get('frame',j)['closest']:scores.append((gap,-length,a,b,u))
todo={(a,b) for _,_,a,b,_ in sorted(set(scores))[:5]}
todo.update((' '.join(r[2]),' '.join(r[3])) for r in json.load(open('results/round22_ak3_search_batch.json'))['closest'])
if sys.argv[2:]==['published']:
    todo={tuple(k.split(' / ')) for k in json.load(open('results/round23_ak3_search_coverage.json'))['three_budget']['pairs']}
for a,b in sorted(todo):
    k=a+' / '+b
    if k in data['pairs']:continue
    data['pairs'][k]=solve(tuple(a.split()),tuple(b.split()))
    base.with_suffix('.tmp').write_text(json.dumps(data));base.with_suffix('.tmp').rename(base)
