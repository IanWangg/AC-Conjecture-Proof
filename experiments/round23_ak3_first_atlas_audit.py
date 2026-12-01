"""Audit every live sewing, every candidate rim return, deletion and signed first-word lift."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import json,subprocess,sys
from round22_ak3_atlas import sew
from round22_ak3_disk_atlas import parts
from round22_ak3_shared import inverse,necklace
from round22_ak3_disks_collect import digest
from round22_ak3_menu import exponents
from round22_ak3_subgroups import verify
from round23_ak3_handle_queue import boundary
def audit(w,i,dest=None,root=None,verdict=None):
    if dest is None:dest=w/'six-atlas'/str(i)
    if root is None:root=json.loads((dest/'root.json').read_bytes())
    if verdict is None:verdict=json.loads((dest/'verdict.json').read_bytes())
    a,b,p,n,m=root['query'].split();ws,_=boundary(root['query']+' 0');assert sorted(map(necklace,ws))==root['words'] and digest(root['words'])==root['node']
    from round22_ak3_menu import exponents
    raw=Counter(root['words'])
    legal={(int(n)-2*(k==0),int(m)-2*(k==1)) for k,t in enumerate([a,b])
           if raw[necklace(t)] and raw[necklace(inverse(t))]}
    assert legal=={tuple(map(int,q.split()[3:])) for q,_ in root['deletions']}
    for q,row in root['deletions']:
        assert q.split()[:3]==[a,b,p] and (int(q.split()[3]),int(q.split()[4])) in [(int(n)-2,int(m)),(int(n),int(m)-2)]
        assert row['area'][0]==row['disk'][0]
    nodes={p.stem:json.loads(p.read_bytes()) for p in (dest/'nodes').glob('*.json')};labs={necklace(t) for t in [a,inverse(a),b,inverse(b)]}
    def answer(ws):
        if all(s in labs for s in ws):
            return all(ws.count(necklace(t))==ws.count(necklace(inverse(t))) for t in (a,b))
        f=dest/'oracle'/(digest(ws)+'.json')
        if not f.exists():return None
        r=json.loads(f.read_bytes());assert r['words']==list(ws) and len(r['area'])==len(r['disk'])==3;return bool(r['hit'])
    for key,v in nodes.items():
        words=v['words']
        if not v.get('pivot') or v.get('inverse_from'):continue
        z,j=v['pivot'];allsteps=[];used=set()
        for k,t in enumerate(words):
            if k==z or t in used:continue
            used.add(t)
            for u,c in enumerate(words[z]):
                if j>=0 and u!=j:continue
                for h,d in enumerate(t):
                    if d==c.swapcase():allsteps.append([z,u,k,h])
        assert len(allsteps)==v['candidates']
        live=[]
        for s in allsteps:
            child,*_=sew(words,s);yes=answer(child);assert yes is not None
            if yes:live.append(s)
        assert live==v['steps']
        if 'returns' in v:
            # Independent raw subset enumeration. Optional forced sites have no feasible nontrivial split.
            w0=words[z][j:]+words[z][:j];rest=words[:z]+words[z+1:];opts=[]
            for h in range(1,len(w0)):
                if w0[0]!=w0[h].swapcase():continue
                seen=set()
                for t in range(1,len(rest)):
                    for subset in combinations(range(len(rest)),t):
                        u=tuple(rest[j] for j in subset)
                        if u in seen:continue
                        seen.add(u)
                        if exponents(w0[1:h]+''.join(u))==(0,0):opts.append([h,sum(1<<k for k in subset)])
            from round22_ak3_branch import forced
            if not v['return_candidates'] and forced(words,z,j):opts=[]
            assert len(opts)==v['return_candidates'];live=[]
            for cut in opts:
                L,R,*_=parts(words,z,j,*cut);s,t=answer(L),answer(R)
                assert s is False or t is False or (s is True and t is True)
                if s and t:live.append(cut)
            assert sorted(live)==sorted(v['returns'])
    verify(w,False,['pinch-five'],{'orbit-higher':{},'orbit-five':{},'pinch-five':{'nodes':nodes,'roots':{}}})
    states=nodes[root['node']]['states'];claimed=dict(verdict['hits']);signed={}
    for sig in ([] if '.' in str(i) else root['signs']):
        key=sig[0],sig[1:].count('+');signed.setdefault(key,[]).append(sig)
    tests=[];expected=[]
    for j,st in enumerate(states):
        for ss in signed.values():
            hits=[s in claimed.get(j,{}) for s in ss];assert len(set(hits))==1
            tests.append(' '.join([a,b,str(root['first']),ss[0],str(len(st)),*st]));expected.append(int(hits[0]))
    ans=subprocess.check_output([w/'first-atlas-check'],input='\n'.join(tests)+'\n',text=True).split() if tests else []
    assert list(map(int,ans))==expected
    result=dict(states=len(states),native_assignments=len(tests),nodes=len(nodes),full_sewing_menu=True,counts=verdict['counts'])
    (dest/'verified.json').write_text(json.dumps(result));print(result)
if __name__=='__main__':audit(Path(sys.argv[1]),sys.argv[2])
