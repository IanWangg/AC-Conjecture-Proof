"""Check circle phases and every full donor lap used by a compulsory reverse departure."""
from pathlib import Path
import json,sys
from round22_ak3_shared import inverse
def run(w,i):
    d=w/'switch-atlas'/str(i)
    data=list(map(int,(d/'base.audit').read_text().split()));it=iter(data);n=next(it);g=[dict(zip('xXyY',[next(it) for _ in range(4)])) for v in range(n)]
    comp={};groups=[]
    for v in range(n):
        if v in comp:continue
        idx=len(groups);group=[v];comp[v]=idx
        for x in group:
            for t in g[x].values():
                if t>=0 and t not in comp:group.append(t);comp[t]=idx
        groups.append(group)
    assert len(groups)==3
    targets=set();source=None
    for cat in range(next(it)):
        for j in range(next(it)):
            for h in range(next(it)):
                op=[(next(it),next(it)) for k in range(next(it))];src=tuple(x for x,y in op)
                if source is None:source=src
                assert src==source and all(comp[x]==0 for x in src)
                targets.add(tuple(y for x,y in op))
    assert list(it)==[];assert len(set(source))==3
    V=json.loads((w/'switch-atlas'/('0' if i==3 else '4')/'menu.json').read_bytes())['actual'].split()[1]
    sites=[set() for _ in groups];doubles=0
    for y in targets:
        assert len(set(y))==len(y)
        for v in y:
            if comp[v]:sites[comp[v]].add(v)
        if all(comp[v]==0 for v in y):continue
        doubles+=sum(comp[v]!=0 for v in y)==2
        for word in (V,inverse(V)):
            for s in y:
                t=s
                for c in word:t=g[t][c];assert t>=0
                assert t==s
    assert all(len(s)==1 for s in sites[1:])
    return dict(circles=[len(z) for z in groups[1:]],marked_circle_vertices=[next(iter(s)) for s in sites[1:]],source=source,distinct_targets=len(targets),double_targets=doubles)
if __name__=='__main__':print(run(Path(sys.argv[1]),int(sys.argv[2])))
