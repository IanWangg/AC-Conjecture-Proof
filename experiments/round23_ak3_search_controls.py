"""Use the production novelty beam at both ends, compile meets and replay twice."""
import gzip,json,shutil,sys
from collections import Counter
from pathlib import Path
import round23_ak3_search_beam as beam
from round22_ak3_search_strict import control_check
from round01_ak3_archive import expand,cyclic_key
from free_waypoint_search import expand_edge
w=Path(sys.argv[1]).resolve()
# Reproduce one complete production shard to check that recording parents
# and moving the kernel into a callable left its random draws unchanged.
scratch=w/'calibration-replay';scratch.mkdir(exist_ok=True)
beam.w=scratch
(scratch/'beam-0-0.gz').unlink(missing_ok=True)
beam.batch((0,0))
assert gzip.decompress((scratch/'beam-0-0.gz').read_bytes())==gzip.decompress((w/'beam-0-0.gz').read_bytes())
basis=('x','y')
def states(root,epoch):
    start=tuple(map(cyclic_key,root));routes={start:[]}
    def visit(t,p,e):routes[t]=routes[p]+[e]
    beam.grow(start,3564,epoch,Counter(),set(),visit)
    return routes
def compile(root,path):
    ops=[];state=tuple(root)
    for e in path:
        state,new=expand_edge(state,e)
        ops+=new
    return state,ops
def undo(m):
    if m['op']=='conjugate':return [dict(m,g=m['g'].swapcase())]
    if m['op']=='invert':return [m]
    rev=dict(op='invert',i=m['j'])
    return [rev,m,rev]
back={}
for epoch in range(120):
    for p,path in states(basis,epoch).items():
        if path:back.setdefault(tuple(sorted(p)),path)
proofs={};receipts={}
for name in ('n_ak2_cyclic13','round01_ak3_archive_control'):
    start=json.load(open(f'certificates/{name}.json'))['start']
    for epoch in range(4000):
        found=False
        for p,path in states(start,epoch).items():
            if not path or tuple(sorted(p)) not in back:continue
            a,ops=compile(start,path);b,reverse=compile(basis,back[tuple(sorted(p))])
            if a!=b:
                ops+=expand(a,('swap',));a=a[::-1]
            assert a==b
            ops+= [q for m in reversed(reverse) for q in undo(m)]
            cert=dict(format='ordinary-ac-elementary-v1',start=start,target=list(basis),moves=ops)
            proofs[name]=cert
            receipts[name]=dict(epoch=epoch,strict=control_check(w,cert))
            found=True;break
        if found:break
    else:raise ValueError(name)
(w/'beam-controls.json').write_text(json.dumps(receipts))
with gzip.open(w/'beam-controls.json.gz','wt') as f:json.dump(proofs,f)
