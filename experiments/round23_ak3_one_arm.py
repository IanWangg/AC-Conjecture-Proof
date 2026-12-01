"""Treat all fixed arms as known graph edges and solve the remaining single-interval relaxation."""
from collections import defaultdict
from pathlib import Path
import json,subprocess,sys,hashlib
from round23_ak3_directed import setup
from round22_ak3_component_rules import graphs
from round23_ak3_borders import solve

def reindex(base,tr,arms,var):
    g=[{c:set(v) for c,v in row.items()} for row in base]
    if max(max(a,b) for a,b,p,q in arms)==len(g):g.append({})
    for j,(a,b,p,q) in enumerate(arms):
        if j==var:continue
        assert q=='.';at=a
        for k,c in enumerate(p):
            v=b if k==len(p)-1 else len(g)
            if v==len(g):g.append({})
            assert c not in g[at] and c.swapcase() not in g[v]
            g[at][c]={v};g[v][c.swapcase()]={at};at=v
    a,b,p,q=arms[var];seen={a};queue=[a]
    for u in queue:
        for vs in g[u].values():
            for v in vs:
                if v not in seen:queue.append(v);seen.add(v)
    assert b not in seen;parts=[sorted(seen),sorted(set(range(len(g)))-seen)]
    order=sum(parts,[]);idx={v:i for i,v in enumerate(order)}
    raw=['residual',2];adj=[]
    for part in parts:
        ids={v:i for i,v in enumerate(part)}
        edges=[(ids[v],c,ids[u]) for v in part for c,vs in g[v].items() if c.islower() for u in vs]
        raw.extend([len(part),len(edges),*(s for row in edges for s in row)])
        for v in part:adj.append({c:{idx[u] for u in vs} for c,vs in g[v].items()})
    rules=[[[[(idx[a],idx[b]) for a,b in es] for es in rule] for rule in alts] for alts in tr]
    raw.append(len(rules))
    for alts in rules:
        raw.append(len(alts))
        for rule in alts:
            raw.append(len(rule))
            for es in rule:raw.extend([len(es),*(z for xy in es for z in xy)])
    return adj,rules,(idx[a],idx[b],p,q),len(parts[0]),' '.join(map(str,raw))+'\n'

def main(w,ch,name,mid,both):
    m,e,gs=graphs(ch,name);base,tr=setup([gs[k][0] for k in ('minusAB','A','B')],m,e)
    dest=w/'one-arm';dest.mkdir(exist_ok=True)
    batch=defaultdict(list)
    for f in sorted((w/'layers'/f'{name}.{mid}').glob('*.done')):
        for line in f.read_text().splitlines():
            z=line.split();arms=[(int(a),int(b),p,q) for a,b,p,q in zip(z[1::4],z[2::4],z[3::4],z[4::4])]
            unknown=[j for j,(a,b,p,q) in enumerate(arms) if q!='.']
            if len(unknown)!=1:continue
            j=unknown[0];key=(j,tuple('variable' if k==j else arm for k,arm in enumerate(arms)),arms[j][:2])
            batch[key].append((line,arms,int(z[0])))
    for key,ls in batch.items():
        j=key[0];adj,rules,(_,_,_,_),cut,raw=reindex(base,tr,ls[0][1],j)
        rows=[]
        for line,arms,flags in ls:
            h=hashlib.sha256((name+mid+line).encode()).hexdigest()
            f=dest/(h+'.json');old=json.loads(f.read_bytes()) if f.exists() else dict(equation=name,middle=int(mid),sector=line)
            if 'cpp' in old and (not both or 'python' in old):continue
            a,b,p,q=arms[j];A,B=reindex(base,tr,arms,j)[2][:2];rows.append((f,old,(A,B,p,q),flags))
        if not rows:continue
        temp=w/f'one-{name}-{mid}.in';temp.write_text(''.join(f'{a} {b} {p} {q} {v}\n' for _,_,(a,b,p,q),v in rows))
        lines=subprocess.check_output([w/'borders-check',temp],input=raw,text=True).splitlines();assert len(lines)==len(rows)
        for (f,obj,arm,flags),out in zip(rows,lines):
            nums=out.split();assert nums[:4]==list(map(str,arm))
            obj['cpp']=list(map(int,nums[4:]))
            if both:
                live=solve(adj,rules,arm,cut,flags);mask=0
                for flag,mp,edges in live:mask|=flag
                obj['python']=[len(live),mask];assert obj['python']==obj['cpp'][-2:]
            tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(obj));tmp.replace(f)
        print(name,mid,len(ls),sum(int(l.split()[-1])!=0 for l in lines),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],sys.argv[4],'--audit' in sys.argv)
