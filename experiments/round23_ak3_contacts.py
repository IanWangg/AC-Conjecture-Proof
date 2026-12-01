"""Audit every length-five sector remaining on the two contact charts."""
from pathlib import Path
import subprocess,sys,json
from round22_ak3_three_contacts import families
from round22_ak3_frontiers import encode
from round23_ak3_directed import setup
from round23_ak3_macro import macro
from round23_ak3_borders import solve
from round23_ak3_traffic import screen
def audit(w,charts):
    out={};name='ABAB-07-02'
    for tag,m,e,pair,gs in families(charts,name):
        if tag not in (name+'_touch01_10_0',name+'_touch01_32_0'):continue
        data=encode(tag,m,e,gs)+'\n'
        g,tr=setup(gs,m,e);cut=gs[0][0].n;items=[]
        raw=subprocess.check_output([w/'twocomp','5','all'],input=data,text=True)
        sectors=[(int(a),int(b),p,q) for _,_,a,b,p,q in (z.split() for z in raw.splitlines()[:-1])]
        for a,b,p,q in sectors:
            f=screen(g,tr,[(a,b,p,q)],31,3)
            items.append((a,b,p,q,f))
        arms=w/(tag+'.traffic-input')
        arms.write_text(''.join(f'31 {a} {b} {p} {q}\n' for a,b,p,q in sectors))
        nr=subprocess.check_output([w/'traffic',arms,'3'],input=data,text=True).splitlines()
        assert [int(l.split()[0]) for l in nr]==[t[-1] for t in items]
        dest=w/(tag+'.border-input');dest.write_text(''.join(' '.join(map(str,z))+'\n' for z in items if z[-1]))
        native=subprocess.check_output([w/'borders-check',dest],input=data,text=True).splitlines()
        counts={};it=iter(native)
        for a,b,p,q,flag in items:
            if not flag:counts[f'{a} {b} {p} {q}']=[0,0];continue
            total,anc=macro(g,tr,(a,b,p,q),flag,cut)
            live=solve(g,tr,(a,b,p,q),cut,flag)
            row=next(it).split();assert row[:4]==list(map(str,(a,b,p,q)))
            test=0
            for mask,_,_ in live:test|=mask
            assert list(map(int,row[4:]))==[total,len(anc),len(live),test],(tag,row,anc,live)
            counts[' '.join(row[:4])]=[flag,test,total,len(anc),len(live)]
            print(tag,*row,flush=True)
        assert next(it,None) is None
        out[tag]=counts
    (w/'contact-results.json').write_text(json.dumps(out))
if __name__=='__main__':audit(*map(Path,sys.argv[1:]))
