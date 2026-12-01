"""Four-product signed cyclic beams with strict ledgers and exact two-product suffixes."""
from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
import gzip,hashlib,json,random,sys
from round22_ak3_prefix_disks import first_products
from round22_ak3_control_ledgers import check
from round22_ak3_shared import inverse,reduce
from round01_ak3_archive import cyclic_key
from free_waypoint_search import expand_edge,words_upto
from round23_ak3_endpoints import run as suffix
PARENT=Path('certificates/round20_ak3_c33_minima_routes.json.gz')
def parent():return json.loads(gzip.decompress(PARENT.read_bytes()))[6]['certificate']
def search(w):
    folder=w/'branch';folder.mkdir(exist_ok=True);entry=parent();a,b=entry['target'];rng=random.Random(230307)
    bridges=words_upto(4);hist=Counter();previous={tuple(sorted(z.split())) for z in gzip.decompress(Path('certificates/round22_ak3_search_seventh.tsv.gz').read_bytes()).decode().splitlines()}
    for s in ('+','-'):
        menus=defaultdict(list)
        for d,C,fac in first_products(a,b if s=='+' else inverse(b),5):
            if d>=4:menus[d].append((C,fac))
        for d,cls in menus.items():
            todo=rng.sample(cls,256)
            for j,(C,(u,g,v)) in enumerate(todo):
                name=f'{s}{d}-{j:03}';path=folder/(name+'.json')
                # Per-seed randomness makes shards independently resumable.
                local=random.Random('r23/'+name)
                if path.exists():continue
                start=(cyclic_key(C),cyclic_key(b));beam={start:[(0,u,v,g)]}
                for k,slot in enumerate((1,0,1)):
                    opts={}
                    for state,edges in beam.items():
                        for j0 in range(60):
                            def oriented(z):
                                if local.getrandbits(1):z=inverse(z)
                                t=local.randrange(len(z));return z[t:]+z[:t]
                            l,r=oriented(state[slot]),oriented(state[1-slot])
                            q=local.choice(bridges) if j0%6==0 else ''
                            z=cyclic_key(reduce(l+q+r+inverse(q)))
                            if not z:continue
                            cand=list(state);cand[slot]=z;cand=tuple(cand)
                            score=sum(map(len,cand))+local.random()*8
                            if cand not in opts or score<opts[cand][0]:opts[cand]=score,edges+[(slot,l,r,q)]
                    beam={c:opts[c][1] for c in sorted(opts,key=lambda c:opts[c][0])[:4]}
                out=[]
                for p,edges in beam.items():
                    if tuple(sorted(p)) in previous:continue
                    st=tuple(entry['target']);moves=[]
                    for e in edges:st,ops=expand_edge(st,e);moves+=ops
                    assert st==p
                    out.append(dict(target=st,moves=moves,edges=edges))
                tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(out,separators=(',',':')));tmp.replace(path)
def verify(w):
    e=parent();prior=check(e);pairs={};hist=Counter();seen=Counter();folder=w/'branch'
    for file in sorted(folder.glob('*.json')):
        for v in json.loads(file.read_bytes()):
            name=tuple(sorted(v['target']))
            if name in pairs:continue
            p=dict(format=e['format'],start=e['target'],target=v['target'],moves=v['moves'])
            local=check(p);assert local['product_slots']==[0,1,0,1]
            full=check(dict(e,target=v['target'],moves=e['moves']+v['moves']))
            assert full['product_slots']==prior['product_slots']+local['product_slots']
            pairs[name]=[file.name,v['target'],local['elementary_moves']];hist[sum(map(len,name))]+=1
            seen[file.name[:2]]+=1
    assert len(list(folder.glob('*.json')))==1024
    (w/'branch-seeds.json').write_text(json.dumps(sorted(pairs),separators=(',',':')))
    (w/'branch-metadata.json').write_text(json.dumps(dict(first_classes=1024,by_shell=seen,energy=hist,parent_moves=prior['elementary_moves'],ledgers=pairs and list(pairs.values())),separators=(',',':')))
    print(len(pairs),hist,flush=True)
if __name__=='__main__':
    w=Path(sys.argv[1]);stage=sys.argv[2]
    if stage=='search':search(w)
    elif stage=='verify':verify(w)
    else:suffix(w,stage,int(sys.argv[3]),True)
