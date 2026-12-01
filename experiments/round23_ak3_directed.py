"""Directed collar automata for reduced donor words across unknown bridge interiors."""
from collections import defaultdict
from itertools import combinations, product
from functools import lru_cache
from pathlib import Path
import subprocess,sys
from round22_ak3_component_rules import graphs,signed,marked
from round22_ak3_three_contacts import families
from round22_ak3_corridors import rules
from round22_ak3_frontiers import encode
from round22_ak3_shared import inverse

def setup(gs,m,e):
    g=[]
    for h,_,_ in gs:
        off=len(g)
        g.extend([{c:{off+v} for (a,c),(v,_) in h.walk.items() if a==j} for j in range(h.n)])
    lab,vals=marked(gs)
    return g,[rules(lab,vals,m,e['first_receiver'],sg) for sg in signed(m,e)]

def automaton(base,arms,modulus,residues):
    g=[{c:set(ts) for c,ts in row.items()} for row in base]
    def vertex():
        g.append({});return len(g)-1
    def arc(a,c,b):g[a].setdefault(c,set()).add(b)
    def segment(a,w,b):
        for i,c in enumerate(w):
            u=b if i+1==len(w) else vertex();arc(a,c,u);a=u
    for (a,b,l,r),res in zip(arms,residues):
        if r=='.':
            segment(a,l,b);segment(b,inverse(l),a);continue
        for start,end,p,q in [(a,b,l,r),(b,a,r,l)]:
            cycle=[vertex() for _ in range(modulus)]
            segment(start,p,cycle[0]);segment(cycle[res],inverse(q),end)
            for j,v in enumerate(cycle):
                for c in 'xXyY':arc(v,c,cycle[(j+1)%modulus])
    return g

def screen(g,trials,flags,cap):
    @lru_cache(None)
    def reached(start,goal):
        if start==goal:return True
        todo=[(start,'')];seen=set(todo)
        for state,last in todo:
            for c in g[state[0]]:
                if c==last:continue
                choices=[g[u].get(c,()) for u in state]
                for dest in product(*choices):
                    if dest==goal:return True
                    z=(dest,c.swapcase())
                    if z not in seen:
                        seen.add(z);todo.append(z)
        return False
    @lru_cache(None)
    def accepts(tr):
        for k in range(2,min(cap,len(tr))+1):
            for es in combinations(tr,k):
                a,b=zip(*es)
                if not reached(a,b):return False
        return True
    return sum(1<<i for i,alts in enumerate(trials) if flags>>i&1 and any(all(accepts(tr) for tr in r) for r in alts))

def run(base,trials,arms,flags,mod,cap):
    out=0
    for res in product(*(range(mod) if r!='.' else (0,) for a,b,l,r in arms)):
        out|=screen(automaton(base,arms,mod,res),trials,flags&~out,cap)
        if out==flags:break
    return out

if __name__=='__main__':
    w,charts=map(Path,sys.argv[1:3]);mod,cap=map(int,sys.argv[3:5])
    name='ABAB-07-02'
    m,e,g=graphs(charts,name);base,ts=setup([g[k][0] for k in ('minusAB','A','B')],m,e)
    for line in (w/'sign0.remaining').read_text().splitlines():
        t=line.split();arms=[(int(a),int(b),p,q) for a,b,p,q in zip(t[1::4],t[2::4],t[3::4],t[4::4])]
        yes=run(base,ts,arms,int(t[0]),mod,cap);print('disjoint',yes,line,flush=True)
    for tag,m,e,pair,gs in families(charts,name):
        if tag not in (name+'_touch01_10_0',name+'_touch01_32_0'):continue
        base,ts=setup(gs,m,e)
        for line in (w/'magnus.log').read_text().splitlines():
            t=line.split()
            if t[0]!=tag or not any(map(int,t[5:])):continue
            a,b,p,q=t[1:5]
            flags=sum(1<<i for i,v in enumerate(t[5:]) if int(v))
            yes=run(base,ts,[(int(a),int(b),p,q)],flags,mod,cap)
            print(tag,yes,a,b,p,q,flush=True)
