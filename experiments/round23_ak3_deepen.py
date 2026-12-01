"""Refine the few central-component sectors surviving the pendant-interval language tests."""
from pathlib import Path
from collections import Counter
import hashlib,json,subprocess,sys
from round22_ak3_component_rules import graphs
from round23_ak3_directed import setup
from round23_ak3_one_arm import reindex
from round23_ak3_layers import children
from round23_ak3_tree_bound import parse

def run(w,ch,name,mid,depth):
    folder=w/'deepen'/f'{name}.{mid}';folder.mkdir(parents=True,exist_ok=True)
    m,e,gs=graphs(ch,name);base,tr=setup([gs[k][0] for k in ('minusAB','A','B')],m,e)
    raw=(w/(name+'.in')).read_text()
    def batch(rows,bin,args,stage):
        f=folder/f'{stage}.in';f.write_text(''.join(x+'\n' for x in rows))
        if not rows:return []
        out=subprocess.check_output([w/bin,f,*args],input=raw,text=True).splitlines()
        assert len(out)==len(rows)
        return [v for v in out if not v.startswith('0 ')]
    front=[]
    for file in sorted((w/'layers'/f'{name}.{mid}').glob('*.done')):front.extend(file.read_text().splitlines())
    for level in range(2*depth+1):
        sts=[];f=folder/f'{level}.json'
        if f.exists():
            z=json.loads(f.read_bytes());front=z['next'];print(level,z['counts'],'resume',flush=True)
            if not front:break
            continue
        alive=batch(front,'traffic',['3'],str(level)+'-basic');sts.extend([len(front),len(alive)])
        continued=[];single=[];fixed=[]
        for v in alive:
            flags,arms=parse(v);ids=[i for i,a in enumerate(arms) if a[-1]!='.']
            if not ids:fixed.append(v);continue
            if len(ids)==2:continued.append(v);continue
            j=ids[0];g,t,a,cut,graph=reindex(base,tr,arms,j)
            nf=folder/'one.in';nf.write_text(' '.join(map(str,[*a,flags]))+'\n')
            count=subprocess.check_output([w/'borders-check',nf],input=graph,text=True).split()
            single.append([v,int(count[-1])])
        alive=continued
        for nm,args in [('leaf',['3','full']),('whole',['3','1200']),('whole',['3','2000','whole'])]:
            alive=batch(alive,nm,args,str(level)+'-'+str(len(sts)));sts.append(len(alive))
        saved=[];front=[]
        for v in alive+fixed+[str(k)+v[v.index(' '):] for v,k in single if k]:
            nxt=list(children(v,depth))
            if nxt:front.extend(nxt)
            else:saved.append(v)
        obj=dict(counts=sts,live=alive,single=single,fixed=fixed,terminal=saved,next=front)
        tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(obj));tmp.replace(f)
        print(level,sts,'single',len(single),'survive',sum(bool(k) for _,k in single),'terminal',len(saved),'next',len(front),flush=True)
        if not front:break
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
