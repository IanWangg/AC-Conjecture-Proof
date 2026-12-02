"""Exact zero-, one- and two-product decisions for specified ranked pairings."""
import json,sys,subprocess
from pathlib import Path
from collections import Counter
from elementary_verify import inverse,reduce
from round01_ak3_archive import cyclic_key,cyclic_word,pair_key
ref={};exec(Path('experiments/round22_ak3_search_audit.py').read_text().split('w=Path(sys.argv[1])')[0],ref)
frame,images,orbit,vec=(ref[k] for k in ('frame','images','orbit','vector'))
w=Path(sys.argv[1]).resolve()
def solve(f,r):
    ends=set(orbit(frame(r)))
    target=[(a,b) if abs(vec(a)[0]) else (b,a) for a,b in ends]
    same=tuple(sorted(map(cyclic_key,frame(f)))) in ends
    one=set();two=set();fixed=set()
    for slot in (0,1):
        p=frame((f[slot],f[1-slot]))
        for k in (-2,-1,0,1,2):
            a,b=images(p,'x'+('y' if k<0 else 'Y')*abs(k),'y')
            for u,v in target:
                if cyclic_key(b)!=v:continue
                u=u if vec(u)[0]==1 else inverse(u)
                if abs(k)==1:one.add((a,b,u))
                else:
                    d1=b if k>=0 else inverse(b)
                    d2=b if k>0 else inverse(b)
                    fixed.add((a,d1,d2,inverse(u)))
            if abs(k)!=1:continue
            for h in ('x','X'):
                c,d=images((a,b),'x','y'+h)
                for u,v in target:two.add(((c,d,u),(d,u,v)))
    def run(prog,rows):
        if not rows:return []
        raw=''.join(' '.join(p)+'\n' for p in rows)
        out=subprocess.check_output([w/prog],input=raw,text=True)
        vals=[int(l.split()[0]) for l in out.splitlines()]
        assert len(vals)==len(rows);return vals
    threes=sorted(one|{part for ps in two for part in ps})
    yes=dict(zip(threes,run('three',threes)))
    fours=sorted(fixed)
    geom=run('four',fours)
    # Counts of oriented cuffs are uniquely fixed by abelianization. The
    # first copy of the donor may be negative, including when k=-2.
    disks=run('disk',[(a,d,t,'1','2') for a,d,e,t in fours])
    assert geom==disks
    return dict(direct=same,one=sum(yes[p] for p in one),changing=sum(yes[a] and yes[b] for a,b in two),
                repeated=sum(geom),triangle_queries=len(threes),four_cuff_queries=len(fours))
def fixtures():
    root=('xxYYY','xyxYXY')
    a,b=root
    u=cyclic_word(reduce(a+'yyx'+b+inverse('yyx')))
    control={}
    for key,target in [('one',(u,b)),('repeated',(cyclic_word(reduce(u+'xy'+inverse(b)+inverse('xy'))),b)),
                       ('changing',(u,cyclic_word(reduce(b+'xy'+inverse(u)+inverse('xy')))))]:
        target=pair_key(images(target,'y','xy'))
        res=solve(root,target);assert res[key],(key,res)
        control[key]=res
    return control
import os
os.environ.setdefault('AK_DISK_CACHE','250000')
base=w/'near-decisions.json'
result=json.loads(base.read_text()) if base.exists() else dict(controls=fixtures(),pairs={})
pairs=set()
for p in [*w.glob('group-*.json'),*w.glob('descent-pass-*.json'),w/'corridor-result.json',w/'open-result.json',w/'rescue-result.json',w/'targeted-result.json',*w.glob('follow-result.json')]:
    for _,_,a,b,_ in json.load(open(p))['frame']['closest']:pairs.add((a,b))
for p in w.glob('bulk-*.json'):
    if p.stem!='bulk-control':
        for _,_,a,b,_ in json.load(open(p))['closest']:pairs.add((a,b))
for r in json.load(open('results/round22_ak3_search_batch.json'))['closest']:
    pairs.add((' '.join(r[2]),' '.join(r[3])))
if sys.argv[2:]==['top']:
    scores=[]
    for p in [*w.glob('group-*.json'),*w.glob('descent-pass-*.json'),w/'open-result.json',w/'corridor-result.json',w/'rescue-result.json',w/'targeted-result.json',*w.glob('follow-result.json'),*w.glob('bulk-*.json')]:
        if p.stem=='bulk-control':continue
        obj=json.load(open(p))
        for gap,length,a,b,u in obj.get('frame',obj)['closest']:scores.append((gap,-length,a,b,u))
    pairs={(a,b) for _,_,a,b,_ in sorted(set(scores))[:5]}
elif sys.argv[2:]==['published']:
    keys=json.load(open('results/round23_ak3_search_coverage.json'))['near']['pairs']
    pairs={tuple(k.split(' / ')) for k in keys}
for a,b in sorted(pairs):
    k=a+' / '+b
    if k in result['pairs']:continue
    res=solve(tuple(a.split()),tuple(b.split()));assert not any(res[h] for h in ('direct','one','changing','repeated')),(k,res)
    result['pairs'][k]=res
    base.with_suffix('.tmp').write_text(json.dumps(result));base.with_suffix('.tmp').rename(base)
