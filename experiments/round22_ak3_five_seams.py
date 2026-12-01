"""Classify every balanced separating subset of a positive five-product equation."""
from pathlib import Path
import json,argparse,subprocess,os
from round22_ak3_menu import menu
from round22_ak3_disks_collect import digest,dump
from round22_ak3_shared import necklace,inverse
def run(w,sec,names):
    src=[v.split() for v in open('certificates/round18_ak3_c33_low20.tsv')];out=w/'seams-five';out.mkdir(exist_ok=True)
    for path in sorted((w/'five-hits').glob('*.json'),key=lambda f:(0 if '-02-' in f.stem else 1, f.stem)):
        name=path.stem
        if names and name not in names:continue
        m,r,i=name.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(i)];z=e['multiplicities'];rim=e['boundary'][-1]
        f=out/path.name;rows=json.loads(f.read_bytes()) if f.exists() else {}
        for a in range(min(z[:2]),-1,-1):
            for b in range(min(z[2:]),-1,-1):
                key=f'{a}-{b}'
                if not(a or b) or key in rows:continue
                count=[q-(a if t<2 else b) for t,q in enumerate(z)]
                coeff=[necklace(u) for n,u in zip(count,[pair[0],inverse(pair[0]),pair[1],inverse(pair[1])]) for _ in range(n)]
                ws=sorted(coeff+[necklace(rim)]);h=digest(ws);cs=[sum(count[:2]),sum(count[2:])];rec=dict(node=h,budget=cs)
                for folder in ('hybrid/nodes','rim-oracle'):
                    p=w/folder/(h+'.json')
                    if p.exists():
                        v=json.loads(p.read_bytes());rec.update(hit=v['hit'],source=folder);break
                if 'hit' not in rec:
                    line=' '.join([*pair,rim,*map(str,cs)])+'\n';vals=[]
                    try:
                        for solver in ['area','disk']:
                            q=subprocess.check_output([w/solver],text=True,input=line,timeout=sec).split(maxsplit=4)
                            vals.append(bool(int(q[0])));rec[solver]=list(map(int,q[1:4]))
                        assert vals[0]==vals[1];rec['hit']=vals[0];rec['source']='direct'
                    except subprocess.TimeoutExpired:continue
                rows[key]=rec;dump(f,rows)
        limit=(min(z[:2])+1)*(min(z[2:])+1)-1
        print(name,len(rows),limit,[k for k,v in rows.items() if v['hit']],flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('--seconds',type=float);a.add_argument('names',nargs='*');v=a.parse_args();run(v.work,v.seconds,v.names)
