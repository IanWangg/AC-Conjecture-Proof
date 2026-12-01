"""Cross-check generalized six-product marked lists and every prefix-transport frequency."""
from collections import Counter
from pathlib import Path
import json,subprocess,sys
from round23_ak3_first_atlas_audit import audit
from round23_ak3_register import independent,chart
from round23_ak3_prefix_atlas import prefix
def run(w,d):
    path=w/'six-atlas'/d;root=json.loads((path/'root.json').read_bytes());v=json.loads((path/'verdict.json').read_bytes())
    q=root['original'];a,b,p,n,m=root['query'].split();chart(q,root['query'],root['chart'])
    assert all(not r['area'][0] for _,r in root['deletions'])
    audit(w,d)
    states=json.loads((path/'nodes'/(root['node']+'.json')).read_bytes())['states'];tests=[];names=[]
    assert len(states)==v['total']
    for st in states:
        for mode,row,i,f,ss in root['labels']:
            by={}
            for s in ss:
                assert independent(q.split()[:2],mode,f,s)==q
                by.setdefault(prefix(mode,s),[]).append(f'{mode}/{row}/{f}/{s}')
            for s,labels in by.items():
                tests.append(' '.join([a,b,str(f),s,str(len(st)),*st]));names.append(labels)
    vals=list(map(int,subprocess.check_output([w/'prefix-atlas-check'],input='\n'.join(tests)+'\n',text=True).split()))
    assert len(vals)==v['tested']==len(tests)
    counts=Counter(name for yes,labels in zip(vals,names) if yes for name in labels)
    assert counts==v['counts'];r=dict(states=len(states),native_assignments=len(tests),counts=counts)
    (path/'prefix-verified.json').write_text(json.dumps(r));print(d,r)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])
