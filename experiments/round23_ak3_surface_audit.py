"""Verify all surface receipt coordinates and dual thresholds, with an option to rerun cut decisions."""
from collections import Counter
import hashlib,json,subprocess,sys
from pathlib import Path
from round22_ak3_curvature_verify import check
from round22_ak3_shared import inverse,necklace
from round23_ak3_register import chart
from round23_ak3_handle_queue import boundary
def build(w,recheck=False):
    from round23_ak3_pants_queue import existing
    from round23_ak3_six_budget import excess
    known={ref:(a,i,j,k,h) for a,rs in existing(w).items() for i,j,k,h,ref in rs};deps={}
    stats=Counter()
    for folder in ('handles','pants','crosscaps','parity'):
        for file in sorted((w/folder).glob('*.json')):
            v=json.loads(file.read_bytes());q=v['query'];assert file.stem==hashlib.sha256(q.encode()).hexdigest()
            t=v.get('test',q);chart(q,t,v.get('chart',''));a,b,p,n,m,k=t.split();n,m,k=map(int,(n,m,k))
            if folder in ('crosscaps','parity'):
                ws=[a]*n+[b]*m+[p];kind='unoriented';hit=v['python'];assert hit==v['cpp'][0]
            else:
                ws,_=boundary(t);kind='genus'
                if folder=='handles':hit=v['checked'];assert hit==v['native'][0]
                else:
                    hit=v['hit'];typ=v['method']
                    if typ in ('turn','dipole-turn'):
                        ws=sorted(map(necklace,ws));cert=v['proof'];z,_=check(ws,cert)
                        if typ=='turn':assert not any(necklace(inverse(s)) in ws for s in ws)
                        else:
                            A,B,P=q.split()[:3];x,y=excess(A,B,P)
                            children=[(i,j) for i,j in ((n-2,m),(n,m-2)) if i>=x and j>=y]
                            assert children==[(i,j) for i,j,ref in v['children']]
                            parent=folder+'/'+file.name;deps[parent]=[]
                            for i,j,ref in v['children']:
                                name,px,py,g,hit2=known[ref]
                                assert name==(A,B,P) and not hit2 and px>=i and py>=j and g>=k and (px-i)%2==(py-j)%2==0
                                deps[parent].append(ref)
                        inp=[len(ws),*ws,cert['scale'],*cert['turn'],*cert['edge']]
                        assert int(subprocess.check_output([w/'dual'],input=' '.join(map(str,inp))+'\n',text=True))==z==v['total']
                        assert z<cert['scale']*(sum(map(len,ws))//2-len(ws)+2-2*k) and hit==0
                        stats[folder+'/'+typ+'/0']+=1;continue
                    if typ=='sphere':
                        assert v['disk'][0]==v['area'][0]==hit and k==0
                        if recheck:
                            for exe in ('disk','area'):assert int(subprocess.check_output([w/exe],input=' '.join(t.split()[:-1])+'\n',text=True).split()[0])==hit
                        stats[folder+'/'+typ+'/'+str(hit)]+=1;continue
                    assert typ=='cut' and v['python']==v['native'][0]==hit
            if recheck:
                py=int(subprocess.check_output([sys.executable,'-B','experiments/round23_ak3_'+kind+'.py',str(k),*ws],text=True))
                cpp=int(subprocess.check_output([w/kind,str(k)],input=' '.join(ws)+'\n',text=True).split()[0]);assert py==cpp==hit
            stats[folder+'/'+kind+'/'+str(hit)]+=1
    visited=set()
    def visit(q,anc):
        assert q not in anc
        if q in visited:return
        for c in deps.get(q,[]):visit(c,anc|{q})
        visited.add(q)
    for q in deps:visit(q,set())
    return dict(stats)
if __name__=='__main__':
    w=Path(sys.argv[1]);r=build(w,'--recheck' in sys.argv);(w/'surface-summary.json').write_text(json.dumps(r,indent=2));print(r)
