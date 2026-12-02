"""Calibrate and checkpoint the longer Whitehead-scored product search."""
import gzip,json,sys,subprocess
from pathlib import Path
from collections import Counter
from euclidean_primitive_audit import primitive_cyclic_word
from free_waypoint_search import expand_edge
from round01_ak3_archive import cyclic_key,expand
from round13_ak3_primitive_third import primitive_to_basis
from round22_ak3_search_strict import control_check
w=Path(sys.argv[1]).resolve()
def calibrate(name):
    start=json.load(open(f'certificates/{name}.json'))['start']
    file=w/'descent-control.tsv'
    file.write_text('\t'.join(map(cyclic_key,start))+'\n')
    for rep in range(1024):
        run=subprocess.run([w/'descent',file,str(rep),'0',w/'descent-dummy'],capture_output=True,text=True)
        if run.returncode==0:continue
        assert run.returncode==42,run.stderr
        state=tuple(start);ops=[]
        for l in run.stderr.splitlines()[1:]:
            i,u,v,q=l.split(' ')
            state,add=expand_edge(state,(int(i),u,v,q));ops+=add
        if not primitive_cyclic_word(cyclic_key(state[0])):
            assert primitive_cyclic_word(cyclic_key(state[1]))
            ops+=expand(state,('swap',));state=state[::-1]
        ops+=primitive_to_basis(state)
        proof=dict(format='ordinary-ac-elementary-v1',start=start,target=['x','y'],moves=ops)
        result=control_check(w,proof)
        return dict(pass_number=rep,strict=result),proof
    raise RuntimeError(name)
checks={};proofs={}
for name in ('n_ak2_cyclic13','round01_ak3_archive_control'):
    checks[name],proofs[name]=calibrate(name)
(w/'descent-controls.json').write_text(json.dumps(checks))
with gzip.open(w/'descent-controls.json.gz','wt') as f:json.dump(proofs,f)
roots=[tuple(l.split()) for l in (w/'roots.tsv').read_text().splitlines()]
roots.extend(tuple(r[2]) for r in json.load(open('results/round22_ak3_search_batch.json'))['closest'])
roots.extend(tuple(map(cyclic_key,l.split())) for l in (w/'seeds.tsv').read_text().splitlines()[:9])
src=w/'descent-roots.tsv';src.write_text(''.join('\t'.join(p)+'\n' for p in roots))
def check(name,*args,source=None):
    with (source.open('rb') if source else open('/dev/null','rb')) as f:
        return json.loads(subprocess.check_output([w/name,*args],stdin=f))
for rep in range(int(sys.argv[2])):
    receipt=w/f'descent-pass-{rep}.json'
    if receipt.exists():continue
    rows=set();counts=Counter()
    for s in range(128):
        dest=w/f'descent-{rep}-{s}.gz'
        if not dest.exists():
            tmp=w/'descent-part.tsv'
            subprocess.run([w/'descent',src,str(rep),str(s),tmp],check=True)
            with gzip.open(dest.with_suffix('.tmp'),'wb') as f:f.write(tmp.read_bytes())
            dest.with_suffix('.tmp').rename(dest)
        with gzip.open(dest,'rb') as f:counts.update(json.loads(next(f)));rows.update(f)
    p=w/f'descent-pass-{rep}.tsv';p.write_bytes(b''.join(sorted(rows)))
    r=w/'rplus.tsv';cand=w/'descent-candidates.tsv'
    a=check('frame',r,source=p)
    b=check('runs',r,cand,source=p)
    c=check('ambient',cand,r) if b['survivors'] else None
    assert a['ambient']==(c['matching_forward_rows'] if c else 0)==0
    prim=check('primitive',source=p);assert '1' not in prim
    data=dict(counts=counts,frame=a,filter=b,whitehead=c,primitive_length=prim)
    receipt.with_suffix('.tmp').write_text(json.dumps(data))
    receipt.with_suffix('.tmp').rename(receipt)
