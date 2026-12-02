"""Directional search from five old and five enlarged-frontier near matches."""
import random,json,gzip,hashlib,subprocess,sys
from pathlib import Path
from collections import Counter
from round01_ak3_archive import pair_key
from free_waypoint_search import expand_edge
from euclidean_primitive_audit import primitive_cyclic_word
from round07_automorphism_transport import normalize_pair
from round13_ak3_primitive_third import primitive_to_basis
from round22_ak3_search_strict import control_check
w=Path(sys.argv[1]).resolve()
pin=Path('certificates/round23_ak3_search_targeted_roots.json.gz')
def load(p):return json.loads(gzip.decompress(p.read_bytes()))
if not pin.exists():
    seeds=[]
    def old(which):return load(Path('certificates')/f'round22_ak3_search_{which}.json.gz')
    f,r=old('ledgers'),old('reverse')
    for row in json.load(open('results/round22_ak3_search_batch.json'))['closest']:
        a,b=' '.join(row[2]),' '.join(row[3]);seeds.append([a,b,f[a]['certificate'],r[b]['certificate']])
    cache=w/'route-cache'
    scores=set()
    for p in w.glob('bulk-*.json'):
        if p.stem!='bulk-control':scores.update((gap,-length,a,b,u) for gap,length,a,b,u in json.load(open(p))['closest'])
    for _,_,a,b,_ in sorted(scores):
        fpath=cache/('f'+hashlib.sha256(a.encode()).hexdigest()+'.gz')
        rpath=cache/('r'+hashlib.sha256(b.encode()).hexdigest()+'.gz')
        if fpath.exists() and rpath.exists() and all(t[:2]!=[a,b] for t in seeds):
            seeds.append([a,b,load(fpath)['certificate'],load(rpath)['certificate']])
        if len(seeds)>=10:break
    assert len(seeds)==10,len(seeds)
    with gzip.open(pin,'wt') as f:json.dump(seeds,f)
seeds=load(pin);src=w/'targeted-roots.tsv';src.write_text(''.join(a+' '+b+'\n' for a,b,_,_ in seeds))
cal=w/'target-cal';cal.mkdir(exist_ok=True)
def trace(file,first,runs,p):
    v=subprocess.run([w/'target',file,str(first),str(runs),w/'target-dummy',*p],capture_output=True,text=True)
    assert v.returncode==43,v.stderr;lines=v.stderr.splitlines();source,rep=map(int,lines[0].split());edges=[]
    for l in lines[1:]:
        i,u,b,q=l.split(' ');edges.append((int(i),u,b,q))
    return source,rep,edges
checks={};proofs={}
for name in ('n_ak2_cyclic13','round01_ak3_archive_control'):
    root=tuple(json.load(open(f'certificates/{name}.json'))['start'])
    file=cal/'input';file.write_text(' '.join(root)+' x y\n');out=cal/'out'
    for rep in range(500):
        subprocess.run([w/'target',file,str(rep),'1',out],check=True)
        states=[tuple(l.split()) for l in out.read_text().splitlines()[1:]]
        hit=next((p for p in states if any(map(primitive_cyclic_word,p))),None)
        if hit:break
    else:raise ValueError(name)
    source,_,edges=trace(file,rep,1,hit);assert source==0
    p=root;ops=[]
    for e in edges:p,add=expand_edge(p,e);ops+=add
    if not primitive_cyclic_word(p[0]):ops+=normalize_pair(p,p[::-1]);p=p[::-1]
    ops+=primitive_to_basis(p)
    proof=dict(format='ordinary-ac-elementary-v1',start=list(root),target=['x','y'],moves=ops)
    checks[name]=control_check(cal,proof);proofs[name]=proof
with gzip.open(w/'targeted-controls.json.gz','wt') as f:json.dump(proofs,f)
counts=Counter();pairs=set();best=None
for batch in range(int(sys.argv[2])):
    dest=w/f'targeted-{batch}.gz'
    if not dest.exists():
        tmp=w/'targeted.tmp';subprocess.run([w/'target',src,str(4*batch),'4',tmp],check=True)
        dest.with_suffix('.tmp.gz').write_bytes(gzip.compress(tmp.read_bytes()));dest.with_suffix('.tmp.gz').rename(dest)
    with gzip.open(dest,'rb') as f:
        data=json.loads(next(f));x=data.pop('minimum_trigram_discrepancy');best=x if best is None else min(x,best)
        counts.update(data);pairs.update(f)
p=w/'targeted.tsv';p.write_bytes(b''.join(sorted(pairs)));r=w/'rplus.tsv'
def run(name,*args,source=None):
    with (source.open('rb') if source else open('/dev/null','rb')) as f:return json.loads(subprocess.check_output([w/name,*args],stdin=f))
a=run('frame',r,source=p);b=run('ambient',p,r);bulk=run('bulk','scan',w/'counter-index',p)
assert a['ambient']==b['matching_forward_rows']==bulk['subtractive']==bulk['euclidean']==0
(w/'bulk-targeted.json').write_text(json.dumps(bulk))
(w/'targeted-result.json').write_text(json.dumps(dict(batches=int(sys.argv[2]),counts=counts,frame=a,whitehead=b,control=checks,best=best)))
