"""An independent chart, move expansion and finite search for all lengths of a separating connector."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import permutations,product
from pathlib import Path
from round22_ak3_pinch_data import chart_path
import argparse,json,subprocess
from round22_ak3_shared import inverse,necklace,conjugator
from round22_ak3_menu import menu
from round22_ak3_attachments import cases as short
def folded(terms):
    adj={0:[]}
    for w in terms:
        v=0
        for i,c in enumerate(w):
            to=0 if i+1==len(w) else len(adj)
            adj.setdefault(to,[]);adj[v].append((c,to));adj[to].append((c.swapcase(),v));v=to
    while True:
        merge=None
        for v,row in adj.items():
            ds={}
            for c,u in row:
                if c in ds and ds[c]!=u:merge=sorted([ds[c],u]);break
                ds[c]=u
            if merge:break
        if not merge:break
        a,b=merge;adj[a]+=adj.pop(b)
        for v in adj:adj[v]=list({(c,a if t==b else t) for c,t in adj[v]})
    keys=sorted(adj);return [{c:keys.index(t) for c,t in adj[v]} for v in keys]
def moves(m,first,s):
    rows=[[(0,1,())],[(1,1,())]]
    for j,sg in enumerate(s):
        slot=first if m[min(j,len(m)-1)]=='A' else 1-first
        extra=rows[1-slot]
        if sg<0:extra=[(i,-d,v) for i,d,v in reversed(extra)]
        rows[slot]=rows[slot]+[(i,d,(j,)+v) for i,d,v in extra]
    return rows[slot]
def constraints(leaves,marked):
    prefix={v:i for i,(_,_,v) in enumerate(leaves)}
    assert len(prefix)==len(leaves)
    by=defaultdict(list)
    for p,idx in prefix.items():
        if p:by[p[-1]].append((prefix[p[:-1]],idx))
    keys=sorted(marked);of=[[(i,j) for i,(k,s,_) in enumerate(leaves) if (k,s)==t] for j,t in enumerate(keys)]
    out=set()
    for vs in product(*(set(permutations(marked[t])) for t in keys)):
        arr=[None]*len(leaves)
        for group,blocks in zip(vs,of):
            for v,(i,_) in zip(group,blocks):arr[i]=v
        tup=[]
        for edges in by.values():
            u=tuple(sorted(set((arr[i],arr[j]) for i,j in edges)))
            if len({a for a,b in u})<len(u) or len({b for a,b in u})<len(u):break
            if len(u)>1:tup.append(u)
        else:out.add(tuple(sorted(tup)))
    return out
def model(old,u,v,j,p,q,middle=None):
    g=[dict(y) for y in old]+[{} for _ in u];n=len(old)
    def edge(a,c,b):
        assert c not in g[a] and c.swapcase() not in g[b]
        g[a][c]=b;g[b][c.swapcase()]=a
    for i,c in enumerate(u):edge(n+i,c,n+(i+1)%len(u))
    def append(t,s):
        for c in s:
            z=len(g);g.append({});edge(t,c,z);t=z
        return t
    if middle is None:return g,{append(v,p),append(n+j,q)}
    s=p+middle+inverse(q);start=append(v,s[:-1]);edge(start,s[-1],n+j);return g,set()
def feasible(chart,sets):
    g,exits=chart
    @lru_cache(None)
    def explore(start):
        todo=[start];seen={start};escape=False
        for state in todo:
            if exits.intersection(state):escape=True
            chars=set(g[state[0]])
            for i in state[1:]:chars.intersection_update(g[i])
            for c in chars:
                pos=tuple(g[i][c] for i in state)
                if pos not in seen:seen.add(pos);todo.append(pos)
        return seen,escape
    @lru_cache(None)
    def works(r):
        a,b=zip(*r);visited,opaque=explore(tuple(a))
        return tuple(b) in visited or opaque and explore(tuple(b))[1]
    return [any(all(works(r) for r in sol) for sol in choices) for choices in sets]
def run(w,name,depth,folder="pinch-higher"):
    m,r,i=name.split('-');source=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')][int(r)-1];e=menu(m,source)[int(i)]
    z=json.loads(chart_path(w,folder,name).read_bytes())['pinches'][0]
    state=json.loads((w/folder/'nodes'/(z['node']+'.json')).read_bytes())['states'][0];graph=folded(state)
    choose={(necklace(u if sg==1 else inverse(u))):(k,sg) for k,u in enumerate(source) for sg in (1,-1)}
    marked=defaultdict(list)
    for word,term in zip(z['words'],state):
        if word not in choose:continue
        k,sg=choose[word];path=conjugator(source[k],term if sg>0 else inverse(term));at=0
        for c in path:at=graph[at][c]
        marked[k,sg].append(at)
    k=z['removed'].index(1);u=source[k];n=len(graph)
    for sg in (-1,1):marked[k,sg].append(n)
    signs=[];sets=[]
    for s in product((-1,1),repeat=len(m)+1):
        leaves=moves(m,e['first_receiver'],s)
        if Counter((k,sg) for k,sg,_ in leaves)!={t:len(vals) for t,vals in marked.items()}:continue
        signs.append(''.join('+' if t>0 else '-' for t in s));sets.append(constraints(leaves,marked))
    tables={};letters='xXyY'
    def rec(tag,k,ans):
        z=tables.setdefault((tag,k),[0]*(1+len(signs)));z[0]+=1
        for i,v in enumerate(ans):z[1+i]+=v
    def check(v,j,p,q):
        a=feasible(model(graph,u,v,j,p,q),sets);rec('sector',len(p),a)
        if not any(a):return
        assert len(p)<depth,('unresolved',name,v,j,p,q)
        for mid in ('',*letters):
            s=p+mid+inverse(q)
            if any(s[i]==s[i+1].swapcase() for i in range(len(s)-1)):continue
            ans=feasible(model(graph,u,v,j,p,q,mid),sets);rec('length',len(s),ans)
            assert not any(ans),(name,v,j,s)
        for a,b in product(letters,repeat=2):
            if a!=p[-1].swapcase() and b!=q[-1].swapcase():check(v,j,p+a,q+b)
    for v,g in enumerate(graph):
        for j,c in enumerate(u):
            for a,b in product(letters,repeat=2):
                if a not in g and b not in (c,u[j-1].swapcase()):check(v,j,a,b)
    return dict(signs=signs,counts={f'{t}-{k}':z for (t,k),z in sorted(tables.items())})
def main(w,depth,folder="pinch-higher",names=None,stage=False):
    from round22_ak3_corridors import make
    data=subprocess.check_output([w/'corridors',str(depth),'recursive'],input='\n'.join(make(w,folder,names))+'\n',text=True)
    native=defaultdict(dict)
    for line in data.splitlines():
        tag,name,num,*rec=line.split();assert tag in ('length','sector')
        native[name][tag+'-'+num]=list(map(int,rec))
    result={}
    for name in sorted(native):
        p=w/'corridor-audit'/(name+'.json');p.parent.mkdir(exist_ok=True)
        z=run(w,name,depth,folder);assert z['counts']==native[name],name
        z['short']=short(w,name,1,True,folder)
        assert all(not any(x['compatible_by_sign']) for x in z['short']['placements'].values())
        p.write_text(json.dumps(z,separators=(',',':')));result[name]=z
        print(name,len(z['counts']),flush=True)
    if stage:return
    if folder=='pinch-higher':assert len(result)==12
    else:assert names and set(result)==set(names)
    path=Path('results/round22_ak3_corridors.json' if folder=='pinch-higher' else 'results/round22_ak3_five_corridors.json');data=json.dumps(result,separators=(',',':'))+'\n'
    if path.exists():
        previous=json.loads(path.read_bytes())
        for key in result.keys() & previous.keys():assert result[key]==previous[key]
        if folder=='pinch-higher':assert previous.keys()==result.keys()
        result={**previous,**result}
    path.write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);p.add_argument('--depth',type=int,default=24);p.add_argument('--folder',default='pinch-higher');p.add_argument('--names',nargs='+');p.add_argument('--stage',action='store_true',help='audit the complementary charts without publishing an ordinary exclusion');v=p.parse_args();main(v.work,v.depth,v.folder,v.names,v.stage)
