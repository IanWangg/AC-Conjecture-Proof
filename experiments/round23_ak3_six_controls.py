"""Construct based products with repeated donor transports, and replay reduced pants controls."""
from pathlib import Path
from collections import Counter
import json,subprocess,sys
from round22_ak3_shared import inverse,necklace,reduce,conjugate
from round23_ak3_first_atlas import check_state
from round23_ak3_prefix_atlas import common,prefix
from round23_ak3_pants import profile
from round23_ak3_pants_queue import forward
from round23_ak3_parity import profiles as parity
from round23_ak3_genus import solve
from round23_ak3_unoriented import solve as nonorient
def run(w):
    rec={};tw=[]
    for mode in ('ABBBB','AABBB','AAABB','AAABA','ABABA','ABABB'):
        for f in (0,1):
            for s in ('+-++--','--+-++'):
                pair=['x','y'];rows=[['x'],['y']]
                for j,c in enumerate(mode+mode[-1]):
                    i=f^(c=='B');donor=rows[1-i];g=('xy','Yx','Xxy','yxX','Y','x')[j]
                    forms=donor if s[j]=='+' else [inverse(t) for t in reversed(donor)]
                    rows[i]=rows[i]+[conjugate(t,g) for t in forms]
                rim=inverse(reduce(''.join(rows[i])));terms=rows[i]+[rim]
                assert not reduce(''.join(terms)) and necklace(rim) not in 'xXyY'
                labels=list(map(necklace,terms));p=prefix(mode,s)
                assert common(terms,labels,pair,f,[p])[p]
                def native(exe,signs):
                    inp=['x','y',str(f),signs,str(len(terms)),*terms]
                    assert subprocess.check_output([w/exe],input=' '.join(inp)+'\n',text=True).strip()=='1'
                native('prefix-atlas-check',p)
                if mode=='ABBBB':
                    assert s in check_state(terms,labels,pair,f,[s]);native('first-atlas-check',s)
                a,b,g=profile(mode,f,s);assert (a,b,g)==forward(mode,f,s)
                marks=[sum(v.count(t)-v.count(t.upper()) for v in rows[i]) for t in 'xy']
                ls=['x' if marks[0]>0 else 'X']*a+['y' if marks[1]>0 else 'Y']*b+[rim]
                # Small controls for the surface solvers use identity conjugators: their rim
                # is still primitive since they are products from a basis.
                base=['x','y']
                for j,c in enumerate(mode+mode[-1]):
                    i=f^(c=='B');base[i]=reduce(base[i]+(base[1-i] if s[j]=='+' else inverse(base[1-i])))
                ls[-1]=inverse(base[i]);assert solve(ls,g)
                assert subprocess.check_output([w/'genus',str(g)],input=' '.join(ls)+'\n',text=True).split()[0]=='1'
                for n,m,k in parity(mode,f):
                    ws=['x']*n+['y']*m+[ls[-1]]
                    assert nonorient(ws,k) and subprocess.check_output([w/'unoriented',str(k)],input=' '.join(ws)+'\n',text=True).split()[0]=='1'
                    tw.append((n,m,k))
                rec[f'{mode}/{f}/{s}']=dict(prefix=p,terms=terms,basis_rim=ls[-1],oriented=[a,b,g])
    out=dict(rows=rec,parity_controls=tw);(w/'six-controls.json').write_text(json.dumps(out));print(len(rec),len(tw))
if __name__=='__main__':run(Path(sys.argv[1]))
