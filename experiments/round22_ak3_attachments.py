"""Test vertex contacts and bounded intervening bridges for a separating inverse pair."""
from pathlib import Path
from round22_ak3_pinch_data import chart_path
from collections import Counter,defaultdict,deque
from itertools import product
import argparse,json,subprocess
from round22_ak3_orbits import Core,orbit
from round22_ak3_shared import conjugate,necklace,reduce,inverse
from round22_ak3_disks_collect import dump
from round22_ak3_menu import signed_expansion,menu,census
def cases(work,name,maxbridge,independent=False,folder="pinch-higher"):
    m,row,idx=name.split('-');source=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')][int(row)-1]
    e=menu(m,source)[int(idx)];raw=e['boundary'];labels=signed_expansion(m,e['first_receiver'],e['signs'])
    z=json.loads(chart_path(work,folder,name).read_bytes())['pinches'];assert len(z)==1;z=z[0]
    state=json.loads((work/folder/'nodes'/(z['node']+'.json')).read_bytes())['states'];assert len(state)==1;state=state[0]
    u=next(source[j] for j,n in enumerate(z['removed']) if n);h=Core(state)
    paths={0:''};stack=[0]
    for v in stack:
        for c in 'xXyY':
            if (v,c) in h.walk:
                t=h.walk[v,c][0]
                if t not in paths:paths[t]=paths[v]+c;stack.append(t)
    signs=[''.join('-' if v<0 else '+' for v in s) for s in product((-1,1),repeat=len(m)+1) if census(signed_expansion(m,e['first_receiver'],s))==census(labels)]
    prog=subprocess.Popen([work/'orbitcheck'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    rows=[];counts=Counter();passes=Counter();sample={}
    try:
        for v,path in paths.items():
            queue=deque([''])
            while queue:
                bridge=queue.popleft()
                if len(bridge)<maxbridge:
                    queue.extend(bridge+c for c in 'xXyY' if (bridge and c!=bridge[-1].swapcase()) or (not bridge and (v,c) not in h.walk))
                for k in range(len(u)):
                    a=u[k:]+u[:k]
                    if bridge and bridge[-1].swapcase() in (a[0],a[-1].swapcase()):continue
                    term=conjugate(a,path+bridge);bins=defaultdict(list)
                    for word,t in zip(z['words'],state):bins[word].append(t)
                    bins[necklace(u)].append(term);bins[necklace(inverse(u))].append(inverse(term))
                    terms=[bins[necklace(t)].pop() for t in raw]
                    if independent:
                        got=orbit(m,e,terms);expected=[int(q['compatible']) for q in got['histories']]
                    prog.stdin.write(''.join(' '.join([m,str(e['first_receiver']),s,labels,*terms])+'\n' for s in signs));prog.stdin.flush()
                    ans=[int(prog.stdout.readline().split()[2]) for s in signs]
                    if independent:assert ans==expected
                    counts[len(bridge)]+=1
                    for s,y in zip(signs,ans):
                        if y:
                            key=(len(bridge),s);passes[key]+=1;sample.setdefault(key,[v,bridge,k])
    finally:prog.stdin.close();prog.wait()
    return dict(signs=signs,placements={k:dict(tested=c,compatible_by_sign=[passes[k,s] for s in signs],examples=[sample.get((k,s)) for s in signs]) for k,c in sorted(counts.items())})
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('--max-bridge',type=int,default=0);a.add_argument('--independent',action='store_true');v=a.parse_args()
    p=v.work/('attachments-'+str(v.max_bridge));p.mkdir(exist_ok=True)
    for q in sorted((v.work/'pinch-higher'/'top').glob('*.json')):
        out=p/q.name
        if out.exists() and not v.independent:continue
        z=cases(v.work,q.stem,v.max_bridge,v.independent)
        if out.exists():assert json.loads(out.read_bytes())==json.loads(json.dumps(z))
        else:dump(out,z)
        print(q.stem,z,flush=True)
