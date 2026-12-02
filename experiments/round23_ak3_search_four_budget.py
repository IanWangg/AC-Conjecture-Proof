"""Apply the cheap, verified boundary necessities to four-product histories."""
from pathlib import Path
exec(Path('experiments/round23_ak3_search_three_budget.py').read_text().split("base=w/'three-budget.json'")[0])
base=w/'four-budget.json'
data=json.loads(base.read_text()) if base.is_file() else dict(controls={},pairs={})
if not data['controls']:
    proofs={}
    for extra in itertools.product(range(2),repeat=3):
        root=('xxYYY','xyxYXY');mode=(0,*extra);sign=(1,-1,1,-1)
        p=list(root);state=root;ops=[]
        for i,s,q in zip(mode,sign,('xx','Y','xy','XXy')):
            u=p[i];v=p[1-i] if s==1 else inverse(p[1-i])
            state,add=expand_edge(state,(i,u,v,q));ops+=add;p[i]=cyclic_word(reduce(u+q+v+inverse(q)))
        proof=dict(format='ordinary-ac-elementary-v1',start=list(root),target=list(state),moves=ops)
        assert pair_key(p)==pair_key(state)
        end=pair_key(images(p,'y','xy'))
        val=solve(root,end,(0,mode,sign),4,False)
        key=''.join('AB'[i] for i in mode)
        data['controls'][key]=dict(decisions=val['decisions'],strict=control_check(w,proof))
        proofs[key]=proof
    with gzip.open(w/'four-controls.json.gz','wt') as f:json.dump(proofs,f)
    base.write_text(json.dumps(data))
sources=json.loads((w/'three-budget.json').read_text())['pairs']
if sys.argv[2:]==['published']:
    sources=json.load(open('results/round23_ak3_search_coverage.json'))['four_budget']['pairs']
for key in sorted(sources):
    if key in data['pairs']:continue
    a,b=key.split(' / ')
    val=solve(tuple(a.split()),tuple(b.split()),depth=4,slow=False)
    markings=sorted({tuple(row[3]) for row in val['survivors']})
    val['survivor_markings']=markings
    val['survivors']=[[slot,mode,sign,markings.index(tuple(end)),status]
                      for slot,mode,sign,end,status in val['survivors']]
    data['pairs'][key]=val
    base.with_suffix('.tmp').write_text(json.dumps(data));base.with_suffix('.tmp').rename(base)
