"""Apply the first-exit language test before extending any tripod collar."""
from pathlib import Path
import json,subprocess,sys
from round23_ak3_layers import initial,children
from round23_ak3_restart_input import prepare
def run(w,ch,name,depth):
    root=w/'star-layers'/name;root.mkdir(parents=True,exist_ok=True)
    seed=list(initial(w/f'{name}.live.-1'));src=(w/(name+'.in')).read_text()
    for level in range(3*depth+2):
        if not seed:break
        f=root/f'{level}.in';out=root/f'{level}.out';table=root/f'{level}.rules'
        f.write_text(''.join(z+'\n' for z in seed))
        if not out.exists():
            prepare(w,ch,name,[f],table)
            tmp=out.with_suffix('.partial')
            with tmp.open('w') as result:subprocess.run([w/'restart',f,'3','1500','1',table],input=src,stdout=result,text=True,check=True)
            tmp.replace(out)
        results=out.read_text().splitlines();assert len(results)==len(seed)
        nxt=[];done=[];survivors=0
        for z in results:
            if z.startswith('0 '):continue
            survivors+=1;ls=list(children(z,depth))
            if ls:nxt.extend(ls)
            else:done.append(z)
        (root/f'{level}.done').write_text(''.join(v+'\n' for v in done))
        print(name,level,len(seed),survivors,len(done),len(nxt),flush=True);seed=nxt
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]))
