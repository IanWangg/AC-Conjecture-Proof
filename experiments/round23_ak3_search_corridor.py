"""Sign-preserving beams for the actual 24 six-product minimum-seven labels."""
from pathlib import Path
from collections import Counter
import sys,json,random,gzip
from elementary_verify import inverse,reduce
from round22_ak3_prefix_disks import first_products
from round01_ak3_archive import cyclic_word,min_rotation,pair_key
from free_waypoint_search import words_upto
w=Path(sys.argv[1])
a,b=(w/'seeds.tsv').read_text().splitlines()[6].split()
roots={s:[v for d,v,e in first_products(a,t,4) if d==4] for s,t in [('+',b),('-',inverse(b))]}
assert all(len(rows)==1782 for rows in roots.values())
labels=sorted(json.load(open('results/round23_ak3_six.json'))['actual_corridor_extensions'])
bridges=words_upto(3)
trace=sys.argv[2:] and tuple(sys.argv[2:4])
for num,label in enumerate(labels):
    out=w/f'corridor-{num}.gz'
    if trace:
        if num!=int(sys.argv[4]):continue
    elif out.exists():continue
    mode,_,_,sign=label.split('/')
    rng=random.Random(233300+num)
    saved=set()
    counts=Counter()
    for root in roots[sign[0]]:
        beam=[(root,b)];paths={(root,b):[]}
        for d,(target,eps) in enumerate(zip(mode[1:]+mode[-1],sign[1:]),2):
            i=int(target=='B')
            options={};new_paths={}
            for p in beam:
                donor=p[1-i] if eps=='+' else inverse(p[1-i])
                for k in range(24):
                    u,v=p[i],donor
                    j,h=rng.randrange(len(u)),rng.randrange(len(v))
                    q=rng.choice(bridges) if k%8==0 else ''
                    left,right=u[j:]+u[:j],v[h:]+v[:h]
                    c=min_rotation(cyclic_word(reduce(left+q+right+inverse(q))))
                    counts['proposed']+=1
                    e=len(c)+len(v)
                    if e<=120:
                        new=(p[0],c) if i else (c,p[1])
                        options[new]=e
                        if trace:new_paths[new]=paths[p]+[(i,left,right,q)]
            rank=sorted(options,key=lambda p:options[p]+rng.random()*7)
            beam=rank[:2]+rng.sample(rank[2:],min(2,len(rank[2:])))
            counts[d]+=len(beam)
            if trace:paths=new_paths
        if trace:
            for pair in beam:
                if pair_key(pair)==trace:
                    l,q,r=next(e for d,v,e in first_products(a,b if sign[0]=='+' else inverse(b),4) if d==4 and v==root)
                    print(json.dumps(dict(minimum=7,slot=0,edges=[(0,l,r,q),*paths[pair]])));raise SystemExit
        saved.update(pair_key(p) for p in beam)
    if trace:raise RuntimeError('missing trace')
    with gzip.open(out.with_suffix('.tmp'),'wt') as f:
        f.write(json.dumps(dict(label=label,counts=counts,roots=len(roots[sign[0]])))+'\n')
        for p in sorted(saved):f.write('\t'.join(p)+'\n')
    out.with_suffix('.tmp').rename(out)
