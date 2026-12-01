"""Check an unfinished inverse pair with the generic integer-count rim search."""
from pathlib import Path
from itertools import product
import argparse,json,subprocess,time,os
from round22_ak3_menu import menu
from round22_ak3_shared import necklace,inverse
from round22_ak3_inverse_queue import main as reconcile
from round22_ak3_disks_collect import dump
def run(w,rows,m):
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')];folder=w/'packed-results';folder.mkdir(exist_ok=True)
    for r in rows:
        seen=set()
        for i,e in enumerate(menu(m,src[r-1])):
            name=f'{m}-{r:02}-{i:02}.json';ws=e['boundary'];a=tuple(sorted(map(necklace,ws)));key=min(a,tuple(sorted(necklace(inverse(t)) for t in a)))
            if key in seen:continue
            if (w/'hybrid/top'/name).exists() or all((w/d/name).exists() for d in ['contract-results','split-results']):continue
            seen.add(key);p=folder/name
            if not p.exists():
                start=time.monotonic();ans=subprocess.check_output([w/'packed2'],text=True,input=' '.join(ws)+'\n',env=dict(os.environ,AK_PACKED_TRACE='1',AK_DISK_CACHE='5000000')).split(maxsplit=4)
                h,j,s,v=map(int,ans[:4]);z=dict(hit=bool(h),joins=j,splits=s,visits=v,seconds=time.monotonic()-start,memo_cap=5000000)
                if h:z['proof']=json.loads(ans[4])
                dump(p,z);print(name,h,j,flush=True)
            reconcile(w,1,None,[r],[m],True,'disk',0)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('--rows',nargs='+',type=int,required=True);a.add_argument('--mode',default='ABAB')
    v=a.parse_args();run(v.work,v.rows,v.mode)
