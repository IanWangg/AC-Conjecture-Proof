"""Recover strict literal routes to both sides of the five best ranked pairings."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import gzip,json,random,sys,subprocess,os
from elementary_verify import reduce,inverse
from free_waypoint_search import variants,words_upto,expand_edge
from round07_automorphism_transport import normalize_pair
from round01_ak3_archive import certificate,entries,FILE_PATTERNS,pair_key,cyclic_key
from round22_ak3_search_strict import check,control_check
from round22_ak3_search_walk import walk
import round23_ak3_search_beam as beam
w=Path(sys.argv[1]).resolve()
def read(path):return json.loads(path.read_text())
def packed(path):return json.loads(gzip.decompress(path.read_bytes()))
def setroot(proof,root):
    st=tuple(proof['target'])
    return dict(proof,target=list(root),moves=proof['moves']+normalize_pair(st,tuple(root)))
def extend(proof,edges):
    st=tuple(proof['target']);ops=proof['moves'][:]
    for e in edges:
        st,add=expand_edge(st,e);ops+=add
    return dict(proof,target=list(st),moves=ops)
minima=[r['certificate'] for r in packed(Path('certificates/round20_ak3_c33_minima_routes.json.gz'))]
old=packed(Path('certificates/round22_ak3_search_ledgers.json.gz'))
def prefix(n):
    if n<3564:
        root=beam.roots[n];a,b=(w/'seeds.tsv').read_text().splitlines()[6].split()
        for q in words_upto(4):
            if len(q)!=4:continue
            for u in variants(a):
                for v in variants(b):
                    if cyclic_key(reduce(u+q+v+inverse(q)))==root[0]:
                        return extend(minima[6],[(0,u,v,q)])
        raise ValueError(root)
    if n<3569:return setroot(old[' '.join(beam.roots[n])]['certificate'],beam.roots[n])
    return minima[n-3569]
def recover(target,file):
    fields=file.stem.split('-')
    needle=('\n'+'\t'.join(target)+'\n').encode()
    if fields[0]=='entries':
        roots=[tuple(l.split()) for l in (w/'descent-roots.tsv').read_text().splitlines()]
        n=next(i for i,p in enumerate(roots) if pair_key(p)==target)
        return prefix(n),['entry',n]
    if fields[0]=='group':
        g=int(fields[1]);files=(p for e in range(g*8,g*8+8) for p in sorted(w.glob(f'beam-{e}-*.gz')))
    elif fields[0]=='descent':files=sorted(w.glob(f'descent-{fields[2]}-*.gz'))
    else:files=sorted(w.glob(f'{fields[0]}-*.gz'))
    shard=next(p for p in files if needle in gzip.decompress(p.read_bytes()))
    labels=shard.stem.split('-')
    if labels[0]=='beam':
        epoch,s=map(int,labels[1:])
        for n in range(s,len(beam.roots),120):
            paths={beam.roots[n]:[]}
            def visit(t,p,e):paths[t]=paths[p]+[e]
            beam.grow(beam.roots[n],n,epoch,Counter(),set(),visit)
            for p,edges in paths.items():
                if tuple(sorted(p))==target:return extend(prefix(n),edges),[shard.name,n]
    elif labels[0]=='follow':
        rep,s=map(int,labels[1:])
        trace=subprocess.run([w/'descent',w/'follow-roots.tsv',str(rep),str(s),w/'follow-trace.tmp',*target],capture_output=True,text=True)
        assert trace.returncode==43,trace.stderr
        lines=trace.stderr.splitlines();n=int(lines[0].split()[3]);edges=[]
        with gzip.open(w/'signed-six-ledgers.jsonl.gz','rt') as f:labels=sorted(json.loads(l)['label'] for l in f)
        proof=json.loads(subprocess.check_output([sys.executable,'-B','experiments/round23_ak3_search_expand_six.py',w/'follow-prefix',labels[n],w/'signed-six-ledgers.jsonl.gz']))
        for l in lines[1:]:
            i,u,v,q=l.split(' ');edges.append((int(i),u,v,q))
        return extend(proof,edges),[shard.name,n,labels[n]]
    elif labels[0]=='targeted':
        rep=int(labels[1])*4
        run=subprocess.run([w/'target',w/'targeted-roots.tsv',str(rep),'4',w/'directed-trace.tmp',*target],capture_output=True,text=True)
        assert run.returncode==43,run.stderr
        lines=run.stderr.splitlines();n,trial=map(int,lines[0].split());edges=[]
        for l in lines[1:]:
            i,u,v,q=l.split(' ');edges.append((int(i),u,v,q))
        key,_,proof,_=packed(Path('certificates/round23_ak3_search_targeted_roots.json.gz'))[n]
        return extend(setroot(proof,tuple(key.split())),edges),[shard.name,n,trial]
    elif labels[0]=='descent':
        exe=w/'descent-trace' if (w/'descent-trace').exists() else w/'descent'
        run=subprocess.run([exe,w/'descent-roots.tsv',*labels[1:],w/'trace.tmp',*target],capture_output=True,text=True)
        assert run.returncode==43,run.stderr
        lines=run.stderr.splitlines();n=int(lines[0].split()[3]);edges=[]
        for l in lines[1:]:
            i,u,v,q=l.split(' ');edges.append((int(i),u,v,q))
        return extend(prefix(n),edges),[shard.name,n]
    else:
        script='open' if labels[0]=='rescue' else labels[0]
        extra=['rescue'] if labels[0]=='rescue' else []
        rec=json.loads(subprocess.check_output([sys.executable,'-B',f'experiments/round23_ak3_search_{script}.py',w,*extra,*target,labels[1]]))
        proof=minima[rec['minimum']-1]
        if rec['slot']:proof=setroot(proof,tuple(reversed(proof['target'])))
        return extend(proof,rec['edges']),[shard.name,rec['minimum'],rec['slot']]
    raise RuntimeError(target)
def verify(proof,key,side):
    assert pair_key(proof['target'])==key
    return check(w,proof,w/'strict') if side=='f' else control_check(w,proof)
options={}
for file in [*w.glob('group-*.json'),*w.glob('descent-pass-*.json'),w/'open-result.json',w/'corridor-result.json']:
    for gap,length,a,b,u in read(file)['frame']['closest']:
        options.setdefault((gap,-length,a,b,u),file)
for tag in ('rescue','targeted','follow'):
    p=w/f'{tag}-result.json'
    if p.exists():
        for gap,length,a,b,u in read(p)['frame']['closest']:options.setdefault((gap,-length,a,b,u),p)
for receipt in w.glob('bulk-*.json'):
    if receipt.stem=='bulk-control':continue
    tag=receipt.stem[5:]
    src=w/(tag+'-result.json' if tag in ('open','corridor','rescue','targeted','follow') else tag+'.json')
    for gap,length,a,b,u in read(receipt)['closest']:
        options.setdefault((gap,-length,a,b,u),src)
best=sorted(options)[:5]
out={};cache=w/'route-cache';cache.mkdir(exist_ok=True)
def path(side,p):return cache/(side+sha256(' '.join(p).encode()).hexdigest()+'.gz')
for row in best:
    p=tuple(row[2].split());dest=path('f',p)
    if not dest.exists():
        proof,where=recover(p,options[row])
        data=dict(certificate=proof,source=where,verify=verify(proof,p,'f'))
        dest.write_bytes(gzip.compress(json.dumps(data).encode()))
    out['forward '+' '.join(p)]=packed(dest)
targets={tuple(row[3].split()) for row in best}
missing={p for p in targets if not path('r',p).exists()}
leaves=set(missing);extension={}
if (w/'counter.json').exists() and leaves:
    oldrev={tuple(l.split()) for l in (w/'rplus.tsv').read_text().splitlines()}
    counter_roots=[tuple(l.split()) for l in (w/'counter-roots.tsv').read_text().splitlines()]
    for t in sorted(leaves-oldrev):
        needle=('\n'+'\t'.join(t)+'\n').encode()
        shard=next(p for p in sorted(w.glob('counter-*-*.gz')) if needle in gzip.decompress(p.read_bytes()))
        _,rep,s=shard.stem.split('-')
        exe=w/'descent-both' if (w/'descent-both').exists() else w/'descent'
        run=subprocess.run([exe,w/'counter-roots.tsv',rep,s,w/'counter-trace.tmp',*t],capture_output=True,text=True,env=dict(os.environ,ROUND23_REVERSE_BEAM='1'))
        assert run.returncode==43,run.stderr
        lines=run.stderr.splitlines();n=int(lines[0].split()[3]);edges=[]
        for l in lines[1:]:
            i,u,v,q=l.split(' ');edges.append((int(i),u,v,q))
        root=counter_roots[n];parent=pair_key(root)
        extension[t]=(parent,root,edges,[shard.name,n])
        missing.discard(t)
        if not path('r',parent).exists():missing.add(parent)
known=[tuple(l.split()) for l in (w/'known.tsv').read_text().splitlines()]
known_set=set(known)
routes={p:(p,[],'archive root') for p in missing if p in known_set}
newset={tuple(l.split()) for l in (w/'r0.tsv').read_text().splitlines()}
for kind in ('new','old'):
    for batch in range(32 if kind=='new' else 24):
        wanted=missing-routes.keys()
        if not wanted or (kind=='new' and not wanted&newset):break
        if kind=='new':
            seeds=known if batch%2 else [('x','y')]
            rng,cap,nruns=random.Random(23000+batch),68,512
        else:
            seeds=[p for p in known if sum(map(len,p))<=40]
            rng,cap,nruns=random.Random(2*batch+1),52,820
        def visit(i,s,edges):
            key=tuple(sorted(s))
            if key in wanted:routes.setdefault(key,(seeds[i],edges[:],f'{kind} walk {batch}'))
        walk(seeds,False,rng,cap,nruns,visit)
assert routes.keys()==missing
basis=('x','y')
blank=dict(format='ordinary-ac-elementary-v1',start=list(basis),target=list(basis),moves=[])
def save(p,proof,where):
    data=dict(certificate=proof,source=where,verify=verify(proof,p,'r'))
    path('r',p).write_bytes(gzip.compress(json.dumps(data).encode()))
todo={}
for p,(root,edges,label) in routes.items():
    if pair_key(root)==pair_key(basis):save(p,extend(setroot(blank,root),edges),label)
    else:todo.setdefault(root,[]).append((p,edges,label))
if todo:
    for name,start,moves,printed in entries(w,'pure.zip',FILE_PATTERNS[1]):
        for step,state in enumerate(printed):
            root=pair_key(state)
            if root not in todo:continue
            back=certificate(printed[-1],moves[step:],undo=True)
            lead=setroot(blank,tuple(back['start']))
            proof=dict(lead,target=back['target'],moves=lead['moves']+back['moves'])
            for p,edges,label in todo.pop(root):
                save(p,extend(setroot(proof,root),edges),[name,step,label])
        if not todo:break
assert not todo
for leaf,(parent,root,edges,where) in extension.items():
    proof=packed(path('r',parent))['certificate']
    save(leaf,extend(setroot(proof,root),edges),[parent,*where])
for p in targets:out['reverse '+' '.join(p)]=packed(path('r',p))
with gzip.open(w/'closest-ledgers.json.gz','wt') as f:json.dump(out,f)
