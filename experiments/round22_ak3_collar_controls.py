"""Positive controls for the projected fibre products at the ends of an unknown bridge."""
import argparse,json,subprocess
from pathlib import Path
from round22_ak3_shared import necklace,inverse,reduce,conjugate
from round22_ak3_menu import census,signed_expansion
from round22_ak3_suffix_atlas import group
from round22_ak3_component_audit import prep
from round22_ak3_component_rules import signed
from round22_ak3_collar_input import native_input
from round22_ak3_collar_check import preparation,check_chart

def free_port(g):
    for j,row in enumerate(g):
        for c in 'xXyY':
            if c not in row:return j,c
    raise AssertionError('missing attachment')

def run(w):
    out={}
    for p in sorted(Path('certificates').glob('round22_ak3_*controls.json')):
        out[p.stem]={}
        for m,v in json.loads(p.read_bytes()).items():
            rows=[[u] for u in v['certificate']['start']];ops=v['operations'];signs=tuple(s for i,s,g in ops)
            for i,s,g in ops:
                terms=rows[1-i] if s>0 else [inverse(t) for t in rows[1-i][::-1]]
                rows[i]=rows[i]+[conjugate(t,g) for t in terms]
            ts=rows[i]+[inverse(reduce(''.join(rows[i])))];sub=lambda w:''.join(c+c for c in w)
            pair=[necklace(sub(u)) for u in v['certificate']['start']];words=[sub(t) for t in ts]
            left=group(list(map(necklace,words)),words,pair);right=group(['xy'],['xy'],pair)
            groups=[left,right];e=dict(first_receiver=0,multiplicities=census(signed_expansion(m,0,signs)))
            h=left[0];g=[{c:u for (j,c),(u,k) in h.walk.items() if j==i} for i in range(h.n)]
            a,c=free_port(g);b,d=free_port([{c:u for (j,c),(u,k) in right[0].walk.items() if j==0}])
            ans=subprocess.check_output([w/'collarhom','2'],input=native_input(m,m,e,pair,groups,[(a,h.n+b,c,d)])+'\n',text=True).split()[2:]
            base,E,rules=preparation(groups,pair,m,e);gg,_,_=prep(left[2],pair,0);g2,_,_=prep(right[2],pair,len(gg))
            a,c=free_port(gg);b,d=free_port(g2);res=check_chart(base,E,rules,(a,b+len(gg),c,d))
            j=list(signed(m,e)).index(signs);assert int(ans[j])==1 and res[j]
            out[p.stem][m]=True
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);a=p.parse_args()
    z=run(a.work);path=Path('results/round22_ak3_collar_controls.json')
    if path.exists():assert json.loads(path.read_bytes())==z
    path.write_text(json.dumps(z,sort_keys=True,separators=(',',':'))+'\n');print(sum(map(len,z.values())),'positive controls')
