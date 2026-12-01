"""Verify receipt membership against independent native axis menus, and count complete fixed-donor shells."""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import hashlib,json,subprocess,sys
from round22_ak3_shared import necklace,inverse
from round23_ak3_fixed_six import groups,inputs
from round23_ak3_register import chart
def run(w):
    plans=groups(w);jobs=inputs(w,4);native=defaultdict(set)
    @lru_cache(None)
    def classes(U,V):
        z=subprocess.check_output([w/'firstclasses','4'],input=U+' '+V+'\n',text=True).splitlines()
        assert int(z[0])==len(z)-1
        return [(int(t.split()[0]),t.split()[1]) for t in z[1:]]
    for (row,f,s,U,V,p),ss in plans.items():
        for d,C in classes(U,V if s=='+' else inverse(V)):native[' '.join([C,V,p,'5','1'])].add((row,f,s,p,d))
    assert set(native)==set(jobs)
    for q,labels in jobs.items():
        assert native[q]=={(r,f,s,p,d) for r,f,s,p,d,l,g,b,ss in labels}
    status={};partial=0
    for f in (w/'fixed-six').glob('*.json'):
        d=json.loads(f.read_bytes());q=d['query'];assert f.stem==hashlib.sha256(q.encode()).hexdigest() and q in jobs
        for row,h,s,p,dist,l,g,b,ss in d['labels']:
            assert (row,h,s,p,dist) in native[q] and necklace(l+g+b+inverse(g))==q.split()[0] and len(g)==dist
        for e in ('area','disk'):
            if e in d:chart(q,d[e+'_test'],d[e+'_chart'])
        if 'disk' in d and 'area' in d:
            assert d['disk'][0]==d['area'][0];status[q]=d['disk'][0]
        else:partial+=1
    counts=defaultdict(Counter)
    for q,ls in native.items():
        d=min(z[-1] for z in ls);counts[d][str(status.get(q,'open'))]+=1
    ret=dict(classes=len(plans),levels=dict(counts),single_engine=partial,positives=[q for q,h in status.items() if h]);assert not ret['positives']
    (w/'fixed-six-summary.json').write_text(json.dumps(ret,indent=2));print(ret)
if __name__=='__main__':run(Path(sys.argv[1]))
