"""All contacts of two out of three components on the remaining AAABBB diagram."""
from pathlib import Path
from collections import Counter,defaultdict
import json,sys,subprocess
from round23_ak3_prefix_atlas import prefix,common
from round22_ak3_component_audit import prep
from round22_ak3_component_contacts import pwords
from round22_ak3_orbits import Core
from round22_ak3_atlas import signature
from round22_ak3_corridor_check import folded
from round22_ak3_shared import necklace,inverse,conjugate,conjugator,reduce
def second(st):
    g=folded(st);g=[dict(ds) for ds in g];marks=defaultdict(list)
    for t in st:
        w=necklace(t);v=0
        for c in conjugator(w,t):v=g[v][c]
        marks[v].append(w)
    alive=set(range(len(g)));todo=[i for i,d in enumerate(g) if len(d)<2]
    for i in todo:
        if i not in alive:continue
        assert not marks[i];alive.remove(i)
        for c,u in g[i].items():
            if u in alive:
                del g[u][c.swapcase()]
                if len(g[u])<2:todo.append(u)
    def key(i):
        tab={i:0};B=[i];arr=[]
        for v in B:
            row=[]
            for c in 'xXyY':
                if c not in g[v]:row.append(-1);continue
                u=g[v][c]
                if u not in tab:tab[u]=len(B);B.append(u)
                row.append(tab[u])
            arr.append((tuple(row),tuple(sorted(marks[v]))))
        return tuple(arr)
    return min(key(i) for i in alive)
def run(w,idx=0):
    root=w/'switch-atlas';d=root/str(idx);D=root/str(2 if idx==0 else 5);D.mkdir(exist_ok=True);m=json.loads((d/'menu.json').read_bytes());summ=json.loads((d/'summary.json').read_bytes());pair=m['actual'].split()[:2]
    def states(k):return json.loads((d/'nodes'/(summ[k]['node']+'.json')).read_bytes())['states']
    A=states('r-3-'+str(int(m['actual'].split()[-1])-4))[0];B=states('b-0-1')[0];g={};hist={}
    for tag,L,R,rest,covered in [('root',A,B,B,'r-3-'+str(int(m['actual'].split()[-1])-2)),('circles',B,B,A,'b-0-2')]:
        sig=lambda st:signature(st,list(map(necklace,st)))
        seen={sig(st):second(st) for st in states(covered)};old=set(seen);prior=set(seen.values());assert len(prior)==len(seen)
        counts=Counter()
        for a,u in enumerate(pwords(Core(L))):
            for b,v in enumerate(pwords(Core(R))):
                t=reduce(u+inverse(v));ls=L+[conjugate(s,t) for s in R];k=sig(ls);h=second(ls)
                if k in seen:assert seen[k]==h;counts['inherited' if k in old else 'repeated']+=1
                else:
                    assert h not in seen.values();seen[k]=h;counts['new']+=1
                    g[f'{tag}-{a}-{b}']=[ls,rest] if tag=='root' else [rest,ls]
        lp=prep(list(zip(map(necklace,L),L)),pair,0)[2];rp=prep(list(zip(map(necklace,R),R)),pair,0)[2]
        keys={second(L+[conjugate(t,reduce(u+inverse(v))) for t in R]) for u in lp.values() for v in rp.values()}
        assert keys-prior==set(seen.values())-prior;hist[tag]=counts
    out=dict(groups=g,counts=hist);(D/'extra.json').write_text(json.dumps(out));print(hist)
def vertices(w,i=2):
    from round23_ak3_switch_bridges import configurations
    d=w/'switch-atlas'/str(i);out=d/'vertices';out.mkdir(exist_ok=True)
    for label,(U,V),m in configurations(w,i):
        f=out/(label+'.json')
        if f.exists():continue
        pair=m['actual'].split()[:2];signs=sorted({''.join(sorted(prefix(md,s))) for md,_,_,_,ss in m['labels'] for s in ss});records=[]
        for group in (U,V):records.append(list(zip(map(necklace,group),group)))
        paths=[prep(st,pair,0)[2].values() for st in records];tests=[];yes=[]
        for u in paths[0]:
            for v in paths[1]:
                terms=U+[conjugate(t,reduce(u+inverse(v))) for t in V];rr=common(terms,list(map(necklace,terms)),pair,0,signs)
                for s in signs:tests.append(' '.join([*pair,'0',s,str(len(terms)),*terms]));yes.append(int(rr[s]))
        z=list(map(int,subprocess.check_output([w/'prefix-atlas-check'],input='\n'.join(tests)+'\n',text=True).split()))
        assert z==yes;f.write_text(json.dumps(dict(patterns=len(signs),tests=len(z),hits=sum(z))));print(label,len(z),sum(z),flush=True)
if __name__=='__main__':(vertices(Path(sys.argv[1]),int(sys.argv[3]) if len(sys.argv)>3 else 2) if 'vertices' in sys.argv else run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 0))
