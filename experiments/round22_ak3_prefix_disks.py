"""Fix the first product at specified axis distance. Decide the unrestricted spherical suffix."""
import argparse
import gzip
import hashlib
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from round21_ak3_four_products_verify import receivers
from round22_ak3_component_rules import signed
from round22_ak3_menu import menu
from round22_ak3_shared import inverse, necklace
from round22_ak3_disks_collect import dump
from round22_ak3_bundle import gzip_json

ARCHIVE = Path('certificates/round22_ak3_first_products.json.gz')

def first_products(a, b, radius):
    rotations = lambda w: {w[i:]+w[:i] for i in range(len(w))}
    prior = set()
    for depth in range(radius+1):
        words = {}
        for chars in product('xyXY', repeat=depth):
            g = ''.join(chars)
            if any(c == d.swapcase() for c,d in zip(g,g[1:])): continue
            for l in rotations(a):
                for r in rotations(b):
                    u = l+g+r+inverse(g)
                    if depth and any(x == y.swapcase() for x,y in zip(u,u[1:]+u[:1])):continue
                    w = necklace(u)
                    if w not in prior: words[w] = (l,g,r)
        prior.update(words)
        for w in sorted(words):yield depth,w,words[w]

def tasks(names,radius):
    pairs = [l.split() for l in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    jobs = {}
    for name in names:
        m,r,i = name.split('-');pair = pairs[int(r)-1];e = menu(m,pair)[int(i)]
        f = e['first_receiver'];slots=receivers(m,f)
        for s in signed(m,e):
            counts=[[1,0],[0,1]]
            for slot in slots[1:]:
                counts[slot]=[a+b for a,b in zip(counts[slot],counts[1-slot])]
            donor=pair[1-f] if s[0]>0 else inverse(pair[1-f])
            for d,u,_ in first_products(pair[f],donor,radius):
                rows=pair.copy();rows[f]=u
                line=' '.join([*rows,e['boundary'][-1],*map(str,counts[slots[-1]])])
                jobs.setdefault(line,set()).add((name,''.join('+' if a>0 else '-' for a in s),d))
    return {k:sorted(v) for k,v in jobs.items()}

def read_case(p):
    return json.loads(p.read_bytes())

def main(args):
    folder=args.work/'first-products';folder.mkdir(exist_ok=True)
    if args.restore:
        for k,v in json.loads(gzip.decompress(ARCHIVE.read_bytes())).items():dump(folder/(k+'.json'),v)
        return
    if args.pack:
        gzip_json(ARCHIVE,{p.stem:read_case(p) for p in sorted(folder.glob('*.json'))});return
    jobs=tasks(args.names,args.radius)
    if args.check_archive:
        archive=json.loads(gzip.decompress(ARCHIVE.read_bytes()))
        todo={}
        for k,v in archive.items():
            q=v['query'];assert k==hashlib.sha256(q.encode()).hexdigest()
            assert v['area'][0]==v['disk'][0] and {tuple(x) for x in v['labels']}==set(jobs[q])
            todo[q]=jobs[q]
        jobs=todo
        args.recheck=True
    if args.verify_menu:
        pairs=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')]
        signed_pairs=set()
        for n in args.names:
            m,r,i=n.split('-');pair=pairs[int(r)-1];e=menu(m,pair)[int(i)];f=e['first_receiver']
            for signs in signed(m,e):signed_pairs.add((pair[f],pair[1-f] if signs[0]>0 else inverse(pair[1-f])))
        for a,b in signed_pairs:
            out=subprocess.check_output([args.work/'firstclasses',str(args.radius)],input=a+' '+b+'\n',text=True).splitlines()
            got={s:int(k) for k,s in (line.split() for line in out[1:])}
            assert len(got)==int(out[0]) and got=={u:d for d,u,v in first_products(a,b,args.radius)}
        print(len(signed_pairs),'signed source pairs agree on every rotated-product class');return
    if args.dedup_inverses:
        groups={}
        for line in jobs:
            a,b,p,n,m=line.split();key=(a,b,min(necklace(p),necklace(inverse(p))),n,m)
            groups.setdefault(key,[]).append(line)
        active=set()
        for group in groups.values():
            existing=[]
            for line in group:
                path=folder/(hashlib.sha256(line.encode()).hexdigest()+'.json')
                if path.exists():existing.append(read_case(path)['area'][0])
            if not existing:active.add(min(group))
            elif any(existing):active.update(group)
        jobs={q:labels for q,labels in jobs.items() if q in active}
    def one(item):
        line,labels=item
        if all(t[2]<args.min_depth for t in labels):return
        k=hashlib.sha256(line.encode()).hexdigest();p=folder/(k+'.json')
        if p.exists() and not args.recheck:
            obj=read_case(p);v={tuple(x) for x in obj['labels']}
            if not set(labels).issubset(v):
                obj['labels']=sorted(v|set(labels));dump(p,obj)
            return
        tested=line;steps=''
        if args.charts:
            from round22_ak3_marking import charts
            a,b,rim,n,m=line.split();(A,B,R),steps=min(charts([a,b,rim],2),key=lambda v:5*len(v[0][0])+3*len(v[0][1])+2*len(v[0][2]))
            tested=' '.join([A,B,R,n,m])
        if args.check_archive:
            rec=archive[k];tested=rec.get('decision_query',line);steps=rec.get('chart','')
        vals={}
        for binary in ('area','disk'):
            try:
                out=subprocess.check_output([args.work/binary],input=tested+'\n',text=True,timeout=args.seconds,
                    env=dict(os.environ,AK_DISK_CACHE='400000')).split(maxsplit=4)
            except subprocess.TimeoutExpired:return
            vals[binary]=list(map(int,out[:4]))
        assert vals['area'][0]==vals['disk'][0]
        if p.exists():
            old=read_case(p);assert old['query']==line and old['area'][0]==vals['area'][0]
            labels=sorted(set(labels)|{tuple(x) for x in old['labels']})
        meta=dict(chart=steps,decision_query=tested) if steps else {}
        dump(p,dict(query=line,labels=labels,**vals,**meta))
    order=sorted(jobs.items(),key=lambda x:(min(t[2] for t in x[1]),len(x[0]),x[0]),reverse=args.reverse)
    order=order[args.offset:]+order[:args.offset]
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(one,order))
    print('queries',len(jobs),'receipts',len(list(folder.glob('*.json'))))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('names',nargs='*')
    ap.add_argument('--radius',type=int,default=1);ap.add_argument('--min-depth',type=int,default=0);ap.add_argument('--seconds',type=float)
    ap.add_argument('--workers',type=int,default=1);ap.add_argument('--restore',action='store_true')
    ap.add_argument('--charts',action='store_true');ap.add_argument('--check-archive',action='store_true');ap.add_argument('--offset',type=int,default=0);ap.add_argument('--reverse',action='store_true');ap.add_argument('--dedup-inverses',action='store_true');ap.add_argument('--verify-menu',action='store_true');ap.add_argument('--pack',action='store_true');ap.add_argument('--recheck',action='store_true');main(ap.parse_args())
