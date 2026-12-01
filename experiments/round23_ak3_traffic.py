"""Simultaneously read reduced words with nonpassing tracks on each separating interval."""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys
from round22_ak3_shared import inverse
from round23_ak3_directed import setup
from round22_ak3_component_rules import graphs
from round22_ak3_three_contacts import families

def chart(base,arms):
    g=[{c:[(t,0) for t in ts] for c,ts in d.items()} for d in base]
    physical=list(range(len(g)));owner=[0]*len(g)
    def node(ident,key):
        at=len(g);g.append({});physical.append(ident);owner.append(key);return at
    def arc(a,c,b,k):g[a].setdefault(c,[]).append((b,k))
    for k0,(a,b,l,r) in enumerate(arms,1):
        ids=lambda side,i:(k0,side,i)
        if r=='.':
            for start,end,s,d in ((a,b,l,1),(b,a,inverse(l),-1)):
                at=start
                for i,c in enumerate(s):
                    dst=end if i+1==len(s) else node(ids(0,i+1 if d==1 else len(s)-i-1),d*k0)
                    arc(at,c,dst,d*k0);at=dst
        else:
            for start,end,s,t,d in ((a,b,l,r,1),(b,a,r,l,-1)):
                at=start;key=d*k0
                for i,c in enumerate(s):
                    dst=node(ids(d,i+1) if i+1<len(s) else None,key)
                    arc(at,c,dst,key);at=dst
                for c in 'xXyY':arc(at,c,at,key)
                for j,c in enumerate(inverse(t)):
                    dst=end if j+1==len(t) else node(ids(-d,len(t)-j-1),key)
                    arc(at,c,dst,key);at=dst
    return g,physical,owner

def screen(base,trials,arms,flags,cap):
    return on_chart(chart(base,arms),trials,flags,cap)

def on_chart(model,trials,flags,cap,forbidden=frozenset()):
    import os
    if os.environ.get("R23_GRAPH_AUDIT"):
        from round23_ak3_native_graph import screen as native
        return native(model,trials,flags,cap,forbidden)
    g,physical,owner=model
    @lru_cache(None)
    def reached(start,goal):
        if start==goal:return True
        todo=[(start,'',())];seen=set(todo)
        for pos,avoid,old in todo:
            for c in g[pos[0]]:
                if c==avoid:continue
                for moves in product(*(g[v].get(c,()) for v in pos)):
                    dest,keys=zip(*moves);used=set(keys)
                    if any(-k in used for k in used if k) or any(keys.count(k)>1 for k in used if abs(k) in forbidden):continue
                    known=[physical[t] for t in dest if physical[t] is not None]
                    if len(known)!=len(set(known)):continue
                    # While two tracks occupy one interval they keep their entry order.
                    order=old+tuple(i for i,k in enumerate(keys) if k and not owner[pos[i]])
                    if any(keys[i]==keys[j] and owner[dest[i]] and not owner[dest[j]]
                           for idx,i in enumerate(order) for j in order[idx+1:]):continue
                    if dest==goal:return True
                    new=tuple(i for i in order if owner[dest[i]])
                    # Only the relative order on each occupied connector matters.
                    new=tuple(sorted(new,key=lambda i:owner[dest[i]]))
                    st=(dest,c.swapcase(),new)
                    if st not in seen:seen.add(st);todo.append(st)
        return False
    @lru_cache(None)
    def passes(tr):
        for k in range(2,min(cap,len(tr))+1):
            for es in combinations(tr,k):
                a,b=zip(*es)
                if not reached(a,b):return False
        return True
    return sum(1<<i for i,alts in enumerate(trials) if flags>>i&1 and any(all(passes(tr) for tr in rule) for rule in alts))

if __name__=='__main__':
    w,charts=map(Path,sys.argv[1:3]);name='ABAB-07-02';cap=int(sys.argv[3])
    m,e,gs=graphs(charts,name);g,t=setup([gs[k][0] for k in ('minusAB','A','B')],m,e)
    for line in (w/'sign0.remaining').read_text().splitlines():
        z=line.split();arms=[(int(a),int(b),p,q) for a,b,p,q in zip(z[1::4],z[2::4],z[3::4],z[4::4])]
        print('disjoint',screen(g,t,arms,1,cap),line,flush=True)
    for tag,m,e,p,gs in families(charts,name):
        if tag not in (name+'_touch01_10_0',name+'_touch01_32_0'):continue
        g,t=setup(gs,m,e)
        for line in (w/'magnus.log').read_text().splitlines():
            z=line.split()
            if z[0]!=tag or not any(map(int,z[5:])):continue
            a,b,p,q=z[1:5]
            print(tag,screen(g,t,[(int(a),int(b),p,q)],30,cap),a,b,p,q,flush=True)
