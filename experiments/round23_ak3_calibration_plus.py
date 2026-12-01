"""Nonvacuous pendant, root-period, affine-vertex and twisted-surface positive controls."""
from pathlib import Path
from collections import Counter
import json,subprocess,sys
from round23_ak3_restart import setup
from round23_ak3_star_check import checker,alternatives,companions
from round23_ak3_tree_bound import join
from round23_ak3_short_check import test
from round23_ak3_powers import evaluate,parts
from round23_ak3_profiles import collapse
from round23_ak3_unoriented import solve
from round22_ak3_shared import inverse,reduce
def fixture(spec,mv):
    graph=[];pieces=[];raw=['positive',len(spec)]
    for n,es in spec:
        off=len(graph);pieces.append(range(off,off+n));graph.extend({} for i in range(n))
        raw.extend([n,len(es)])
        for a,c,b in es:
            graph[a+off][c]={b+off};graph[b+off][c.swapcase()]={a+off};raw.extend((a,c,b))
    raw.extend([1,1,1,len(mv),*(v for row in mv for v in row)])
    return graph,[[(tuple(mv),)]],pieces,' '.join(map(str,raw))+'\n'
def run(w):
    out={}
    def run_native(name,sector,raw,args):
        f=w/'calibration-batch.in';f.write_text(sector+'\n')
        row=subprocess.check_output([w/name,f,*args],input=raw,text=True).strip()
        assert row==sector,(name,row,sector);return row
    g,ts,ps,raw=fixture([(3,[(0,'x',1),(1,'x',2)]),(3,[(0,'x',1),(1,'x',2),(2,'y',0)]),(1,[(0,'x',0)])],[(0,3),(1,4),(2,5)])
    ar=[(2,7,'xxx','XXX'),(3,7,'XXX','.'),(6,7,'y','.')];line=join(1,ar)
    # The strictly earlier track winds x^6 before the other two reach its end.
    opt=setup(g,ps[0])(ts[0][0],2,'xxx');opt2=alternatives(g,ps[0],2,ts[0][0])
    assert opt==[frozenset((0,1))] and opt2==set(opt)
    f=w/'control-restart.rules';f.write_text('2 xxx 0 0 2 0 1\n')
    assert checker(g,ts,ps)(ar,1)==1
    out['staggered_tripod']=dict(arms=ar,transport='x'*11,start=[0,1,2],end=[3,4,5],forced=[0,1],
                                 native=run_native('restart',line,raw,['3','1500','1',f]))
    g,ts,ps,raw=fixture([(8,[(i,'x',i+1) for i in range(6)]+[(0,'y',0),(1,'y',7)]),(1,[(0,'y',0)]),(1,[(0,'y',0)])],[(8,7),(0,6)])
    ar=[(8,7,'xxx','XXX'),(9,6,'X','.')];line=join(1,ar)
    assert companions(g,ps[1],8,ts[0][0])==(0,)
    assert test(g,ts,ps,ar,1,1500,'whole')==1
    out['forced_satellite']=dict(arms=ar,transport='xxxxxx',start=[8,0],end=[7,6],companion=[0],
                                 native=run_native('feedback',line,raw,['3','1400','6']))
    N=8;ws=['zy','X'*N+'Y','Zy','x'*N+'Y','xy','XY','xy','xy','YXYX']
    vs=[parts(s) for s in ws];X=[(e,d) for v in vs for t,e,d in v if not t];Y=[d for v in vs for t,e,d in v if t]
    good,_,_,_,need=evaluate(X,Y);assert N in good
    q=' '.join(map(str,[N,need,len(X),len(Y),*(z for row in X for z in row),*Y]))
    val=subprocess.check_output([w/'power-check'],input=q+'\n',text=True).strip();assert val.startswith('1 ')
    out['exponent_regions']=dict(cuffs=ws,substitution='z=x^8',native=val)
    records=[]
    for mode in ('ABABA','ABABB','ABBBA'):
        sg=(1,-1,-1,1,-1,1);rows=['x','y'];f=0
        for j,s in enumerate(sg):
            i=f^(mode[min(j,4)]=='B');rows[i]=reduce(rows[i]+(rows[1-i] if s==1 else inverse(rows[1-i])))
        rim=inverse(rows[i])
        for k,t,x,X,y,Y in sorted(collapse(mode,f,sg,True)):
            if not t:continue
            cuffs=['x']*(x+X)+['y']*(y+Y)+[rim];assert solve(cuffs,2*k)
            result=subprocess.check_output([w/'unoriented',str(2*k)],input=' '.join(cuffs)+'\n',text=True).split()
            assert result[0]=='1';records.append([mode,2*k,x+X,y+Y,rim])
    assert records;out['twisted']=records
    (w/'calibration-plus.json').write_text(json.dumps(out));print(json.dumps(out))
if __name__=='__main__':run(Path(sys.argv[1]))
