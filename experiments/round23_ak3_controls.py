"""Strict six-product, fixed-first-sphere and nonpassing connector controls."""
import json,gzip,subprocess,sys
from copy import deepcopy
from pathlib import Path
from round22_ak3_control_ledgers import check
from round22_ak3_component_rules import signed
from round22_ak3_collar_controls import group
from round22_ak3_frontiers import encode
from round22_ak3_menu import menu,census,signed_expansion
from round22_ak3_shared import reduce,inverse,necklace,conjugate
from round23_ak3_directed import setup
from round23_ak3_traffic import screen
from round23_ak3_layers import initial

def solvers(w,q):
    out={}
    for s in ('area','disk'):
        row=list(map(int,subprocess.check_output([w/s],input=q+'\n',text=True).split()[:4]))
        assert row[0]==1;out[s]=row
    return out

def main(w):
    v=json.loads(Path('certificates/round22_ak3_controls.json').read_bytes());control=v['ABAB']
    out={};ledgers={}
    for mode in ('ABABA','ABABB'):
        cert=deepcopy(control['certificate']);sg=[s for _,s,g in control['operations']]
        if mode=='ABABA':
            first=1;sg=[1]+sg;cert['start'][1]=reduce(cert['start'][1]+inverse(cert['start'][0]))
            cert['moves'].insert(0,dict(op='multiply',i=1,j=0))
        else:
            first=0;sg.append(1);cert['moves'].append(dict(op='multiply',i=1,j=0))
            cert['target'][1]=reduce(cert['target'][1]+cert['target'][0])
        checks=check(cert);assert len(checks['product_slots'])==6
        a,b=cert['start'];e=next(e for e in menu(mode,(a,b)) if e['first_receiver']==first and tuple(e['multiplicities'])==census(signed_expansion(mode,first,sg)))
        x,X,y,Y=e['multiplicities'];q=' '.join([a,b,e['boundary'][-1],str(x+X),str(y+Y)])
        out[mode]=dict(strict=checks,query=q,solvers=solvers(w,q));ledgers[mode]=cert
    # The inherited distance-zero sphere witnesses the precise five/three suffix budget.
    pos=next(v for v in json.loads(gzip.decompress(Path('certificates/round22_ak3_first_products.json.gz').read_bytes())).values()
             if v['area'][0] and any(t[0]=='ABAB-07-02' for t in v['labels']))
    out['suffix']=dict(query=pos['query'],solvers=solvers(w,pos['query']))
    # A known ordinary fixture inside the first component, joined to two unmarked circles.
    mode='AABB';v=v[mode];start=v['certificate']['start'];rows=[[a] for a in start]
    for i,s,g in v['operations']:
        donor=rows[1-i] if s==1 else list(map(inverse,rows[1-i][::-1]))
        rows[i]+=[conjugate(t,g) for t in donor]
    factors=rows[i]+[inverse(reduce(''.join(rows[i])))];pair=list(map(necklace,start))
    groups=[group(list(map(necklace,factors)),factors,pair)]+[group([c],[c],pair) for c in 'xy']
    signs=tuple(s for _,s,_ in v['operations'])
    e=dict(first_receiver=0,multiplicities=census(signed_expansion(mode,0,signs)))
    good=list(signed(mode,e)).index(signs);raw=encode('control',mode,e,groups)+'\n'
    base,trials=setup(groups,mode,e)
    out['marked']={}
    for mid in (-1,0,1,2):
        ports=subprocess.check_output([w/'ports',str(mid)],input=raw,text=True,stderr=subprocess.DEVNULL)
        chosen=next(l for l in ports.splitlines() if good in map(int,l.split('|')[1].split()))
        pp=w/'control.ports';pp.write_text(chosen+'\n')
        live=subprocess.check_output([w/'sectors',pp,str(mid)],input=raw,text=True,stderr=subprocess.DEVNULL)
        lf=w/'control.live';lf.write_text(live);sector=next(s for s in initial(lf) if int(s.split()[0])>>good&1)
        lf.write_text(sector+'\n');flags=int(subprocess.check_output([w/'traffic',lf,'3'],input=raw,text=True).split()[0])
        z=sector.split();arms=[(int(a),int(b),l,r) for a,b,l,r in zip(z[1::4],z[2::4],z[3::4],z[4::4])]
        chart=base+([{}] if mid<0 else [])
        assert screen(chart,trials,arms,1<<good,3)==1<<good and flags>>good&1
        out['marked'][mid]=sector
    # The common word x^7 carries (0,1) to (2,3) across the same six-edge bridge.
    base=[{'x':{1}},{'X':{0}},{'x':{3}},{'X':{2}}];trials=[[[((0,2),(1,3))]]]
    inp='stagger 2 2 1 0 x 1 2 1 0 x 1 1 1 1 2 0 2 1 3\n'
    lf=w/'control.live';cases=['1 1 2 xxx XXX','1 1 2 xxxxxx .']
    lf.write_text('\n'.join(cases)+'\n')
    assert subprocess.check_output([w/'traffic',lf,'3'],input=inp,text=True).splitlines()==cases
    for row in cases:
        _,a,b,l,r=row.split();assert screen(base,trials,[(int(a),int(b),l,r)],1,3)==1
    out['overlap']=cases
    (w/'controls.json').write_text(json.dumps(out));(w/'control-ledgers.json').write_text(json.dumps(ledgers))
    print(out)
if __name__=='__main__':main(Path(sys.argv[1]))
