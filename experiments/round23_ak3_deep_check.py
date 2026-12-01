"""Check the closure of the three centered shapes, including each further subdivision."""
from itertools import product
from pathlib import Path
from collections import Counter
import json,sys,subprocess
from round23_ak3_short_check import data,parse,build,reverse,leaf_choices,on_chart,test
from round23_ak3_tree_bound import join
from round22_ak3_shared import inverse
def subdivisions(v,depth):
    flags,arms=parse(v);candidates=[(len(x),k) for k,(a,b,x,y) in enumerate(arms) if y!='.' and len(x)<depth]
    if not candidates:return []
    _,j=min(candidates);a,b,p,q=arms[j];out=[]
    for k in range(2):
        for letters in product('xXyY',repeat=k):
            z=p+''.join(letters)+inverse(q)
            if all(x!=y.swapcase() for x,y in zip(z,z[1:])):
                s=arms[:];s[j]=a,b,z,'.';out.append(join(flags,s))
    for x,y in product('xXyY',repeat=2):
        if x==p[-1].swapcase() or y==q[-1].swapcase():continue
        s=arms[:];s[j]=a,b,p+x,q+y;out.append(join(flags,s))
    return out
def leaves(base,tr,ps,arms,mask):
    options=[]
    for a,b,l,r in arms:
        side,v,p=next((side,v,p) for side,v in enumerate((a,b)) for p in ps if v in p and sum(u in p for x,y,_,_ in arms for u in (x,y))==1)
        options.append(list((reverse(g) if g and side else g,g is None) for g in leaf_choices(base,p,v)))
    out=0
    for ls in product(*options):
        gs=[g for g,n in ls];m=build(base,arms,gs,[0,1])
        if m:out|=on_chart(m,tr,mask&~out,3,{j+1 for j,(g,n) in enumerate(ls) if n})
        if out==mask:break
    return out
def run(w,ch,name,mid):
    base,tr,ps=data(ch,name);f=w/'deepen'/f'{name}.{mid}';layer=w/'layers'/f'{name}.{mid}'
    front=sum([v.read_text().splitlines() for v in sorted(layer.glob('*.done'))],[])
    outcomes=[]
    for k in range(16):
        if not front:break
        receipt=json.loads((f/f'{k}.json').read_bytes())
        s=subprocess.check_output([w/'tracks-check',w/(name+'.audit'),'3'],input='\n'.join(front)+'\n',text=True).splitlines()
        alive=[t for t in s if not t.startswith('0 ')];nexts=[];single=dict(receipt['single']);report=Counter()
        for idx,line in enumerate(alive):
            if idx%50==0:print(mid,k,idx,len(alive),flush=True)
            flag,arms=parse(line)
            if line in single:
                from round23_ak3_one_arm import reindex
                from round23_ak3_borders import solve
                j=next(j for j,z in enumerate(arms) if z[-1]!='.')
                adj,rs,arm,cut,_=reindex(base,tr,arms,j);live=0
                for h,_,_ in solve(adj,rs,arm,cut,flag):live|=h
                assert live==single[line]
            else:
                live=leaves(base,tr,ps,arms,flag)
                if live:
                    live=test(base,tr,ps,arms,live,1400,'short')
                if live:
                    live=test(base,tr,ps,arms,live,2100,'whole')
            expected=dict((parse(v)[1].__repr__(),parse(v)[0]) for v in receipt['live']+receipt['fixed'])
            expected.update((repr(parse(v)[1]),h) for v,h in receipt['single'])
            production=expected.get(repr(arms),0)
            assert not (live&~production),(k,line,live,production)
            report[live]+=1
            if production:nexts.extend(subdivisions(join(production,arms),6))
        assert Counter(nexts)==Counter(receipt['next']),(k,report,len(nexts),len(receipt['next']))
        outcomes.append([len(front),len(alive),dict(report),len(nexts)]);front=nexts;print(name,mid,k,outcomes[-1],flush=True)
    assert not front;(f/'independent.json').write_text(json.dumps(outcomes))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]))
