"""Check the staggered-border test and handle compression on realized positive fixtures."""
from pathlib import Path
import json,subprocess,sys
from round23_ak3_borders import solve
from round23_ak3_handles import compressed
from round23_ak3_genus import solve as bounded_genus
from round22_ak3_menu import menu,census,signed_expansion
from round22_ak3_shared import inverse

def run(w):
    A=[{'x':{1}},{'X':{0}},{'x':{3}},{'X':{2}}];rule=[[[((0,2),(1,3))]]]
    # word x^7 along a line of eight edges, two overlapping traversals of x^6.
    hit=solve(A,rule,(1,2,'xxx','XXX'),2,1)
    raw='stagger 2 2 1 0 x 1 2 1 0 x 1 1 1 1 2 0 2 1 3\n'
    path=w/'border-positive.in';path.write_text('1 2 xxx XXX 1\n')
    native=subprocess.check_output([w/'borders-check',path],input=raw,text=True).split()
    assert len(hit)==1 and hit[0][0]==1 and (0,3) in hit[0][2] and native[-2:]==['1','1']
    results={'border':dict(bridge='xxxxxx',transport='xxxxxxx',signature=hit[0][1],overlaps=hit[0][2],native=native)}
    orig=json.loads(Path('certificates/round22_ak3_controls.json').read_bytes())['ABAB']
    L=json.loads((w/'control-ledgers.json').read_bytes());s=tuple(x[1] for x in orig['operations'])
    for mode,sg,r in [('ABABA',(1,)+s,1),('ABABB',s+(1,),0)]:
        a,b=L[mode]['start'];q=next(e for e in menu(mode,(a,b)) if e['first_receiver']==r and tuple(e['multiplicities'])==census(signed_expansion(mode,r,sg)))
        profiles=compressed(mode,r,sg);checked=[]
        for g,x,X,y,Y in profiles:
            ws=[a]*x+[inverse(a)]*X+[b]*y+[inverse(b)]*Y+[q['boundary'][-1]]
            assert bounded_genus(ws,g)
            native=subprocess.check_output([w/'genus',str(g)],input=' '.join(ws)+'\n',text=True).split()
            assert native[0]=='1';checked.append([g,x,X,y,Y])
        results[mode]=checked
    # A reduced pair of opposite copies of the shared C can be separated by an arbitrary word.
    # This fixture has nontrivial handle profiles even if the two strict extensions have none.
    for mode in ['ABABA','ABABB']:
        pair=('x','y');sg=(1,1,1,1,1,-1);r=0
        prof=compressed(mode,r,sg)
        if not prof:continue
        from round21_ak3_four_products_verify import receivers
        rows=list(pair)
        for i,t in zip(receivers(mode,r),sg):rows[i]+=rows[1-i] if t>0 else inverse(rows[1-i])
        rim=inverse(rows[i]);checks=[]
        for g,x,X,y,Y in prof:
            ws=['x']*x+['X']*X+['y']*y+['Y']*Y+[rim]
            assert bounded_genus(ws,g)
            out=subprocess.check_output([w/'genus',str(g)],input=' '.join(ws)+'\n',text=True).split()
            assert out[0]=='1';checks.append([g,x,X,y,Y])
        results[mode+'-basis']=checks
    (w/'calibration.json').write_text(json.dumps(results))
    print(results)
if __name__=='__main__':run(Path(sys.argv[1]))
