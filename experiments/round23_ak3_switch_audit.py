"""Rebuild the deletion menu, every marking, and every vertex identification on the two-piece surfaces."""
from pathlib import Path
from collections import Counter
import json,subprocess,sys
from round22_ak3_component_audit import prep
from round22_ak3_shared import necklace,inverse,conjugate,reduce
from round22_ak3_disks_collect import digest
from round23_ak3_first_atlas_audit import audit
from round23_ak3_switch_bridges import configurations
from round23_ak3_handle_queue import boundary
from round23_ak3_prefix_atlas import prefix
from round23_ak3_register import chart
def run(w,idx):
    d=w/'switch-atlas'/str(idx);menu=json.loads((d/'menu.json').read_bytes());src=menu['query'];q=menu['actual']
    chart(src,q,menu['chart']);a,b,p,n,m=q.split();n,m=int(n),int(m)
    ws,_=boundary(q+' 0');words=sorted(map(necklace,ws));tab=Counter(words)
    A=min(tab[necklace(a)],tab[necklace(inverse(a))]);B=min(tab[necklace(b)],tab[necklace(inverse(b))])
    legal={(n-2*i,m-2*j) for i in range(A+1) for j in range(B+1)}
    vals={tuple(map(int,u.split()[3:])):(u,{s:menu['values'][s][j] for s in ('area','disk')}) for j,u in enumerate(menu['queries'])}
    assert legal==set(vals);expected={}
    for (i,j),(line,results) in vals.items():
        assert results['area'][0]==results['disk'][0]
        if results['area'][0]:
            assert line.split()[:3]==[a,b,p];expected[f'r-{i}-{j}']=sorted(map(necklace,boundary(line+' 0')[0]))
            for t in range((n-i)//2+1):
                for u in range((m-j)//2+1):
                    if t+u:expected[f'b-{t}-{u}']=sorted(map(necklace,[a,inverse(a)]*t+[b,inverse(b)]*u))
    assert expected==menu['pieces'];s=json.loads((d/'summary.json').read_bytes());assert set(s)==set(expected)
    root=dict(query=q,words=words,node=digest(words),deletions=[vals[v] for v in ((n-2,m),(n,m-2)) if v in legal],signs=[],first=0)
    audit(w,'switch',d,root,dict(hits=[],counts={}))
    for k,v in s.items():
        assert digest(expected[k])==v['node']
        assert v['states']==len(json.loads((d/'nodes'/(v['node']+'.json')).read_bytes())['states'])
    top=s[f'r-{n}-{m}'];sts=json.loads((d/'nodes'/(top['node']+'.json')).read_bytes())['states'];signs=sorted({''.join(sorted(prefix(m,s))) for m,row,id,f,ss in menu['labels'] for s in ss})
    tests=[' '.join([a,b,'0',s,str(len(st)),*st]) for st in sts for s in signs]
    z=subprocess.check_output([w/'prefix-atlas-check'],input='\n'.join(tests)+'\n',text=True).split()
    assert len(z)==len(tests) and not any(map(int,z)) and not top['counts'];ct={}
    prod=json.loads((d/'bridges.json').read_bytes())
    for name,(U,V),r in configurations(w,idx):
        groups=[list(zip(map(necklace,ls),ls)) for ls in (U,V)];H,_,paths=prep(groups[0],[a,b],0);K,_,pt=prep(groups[1],[a,b],0)
        tests=[]
        for u in paths.values():
            for v in pt.values():
                shift=reduce(u+inverse(v));terms=U+[conjugate(t,shift) for t in V]
                tests.extend(' '.join([a,b,'0',s,str(len(terms)),*terms]) for s in signs)
        ans=list(map(int,subprocess.check_output([w/'prefix-atlas-check'],input='\n'.join(tests)+'\n',text=True).split()))
        assert len(ans)==len(tests) and not any(ans) and not prod[name]['contact'] and prod[name]['counts']['contact']==len(H)*len(K)
        ct[name]=len(H)*len(K)
    out=dict(top_states=len(sts),signs=signs,two_piece_contacts=ct,pieces={k:v['states'] for k,v in s.items()})
    (d/'top-verified.json').write_text(json.dumps(out));print(out,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
