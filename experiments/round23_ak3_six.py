"""Checkpoint independently agreed six-product sphere decisions."""
import concurrent.futures
import itertools
import json
import os
import subprocess
import sys
from pathlib import Path
from round22_ak3_menu import menu
from round22_ak3_component_rules import signed
from round22_ak3_shared import necklace, inverse

def universe():
    pairs = [s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
    jobs = {}
    for mode in ['ABABB','ABABA'] + ['A'+''.join(t) for t in itertools.product('AB', repeat=4) if 'A'+''.join(t) not in ('ABABB','ABABA','AAAAA')]:
        for row in [7,1,2,3,4,5,6,8,9]:
            pair = pairs[row-1]
            for i,e in enumerate(menu(mode,pair)):
                a,A,b,B = e['multiplicities']
                rim = e['boundary'][-1]
                rim = min(necklace(rim),necklace(inverse(rim)))
                q = ' '.join([*pair,rim,str(a+A),str(b+B)])
                jobs.setdefault(q,[]).append([mode,row,i,e['first_receiver'],[''.join('+' if n>0 else '-' for n in signs) for signs in signed(mode,e)]])
    return jobs

def run(item):
    import hashlib
    q,labels=item
    path=dest/(hashlib.sha256(q.encode()).hexdigest()+'.json')
    if path.exists(): return
    vals=[]
    for engine in ['area','disk']:
        try:
            output=subprocess.check_output([work/engine],input=q+'\n',text=True,timeout=float(sys.argv[3]),env=dict(os.environ,AK_DISK_CACHE='200000'))
        except subprocess.TimeoutExpired: return
        vals.append(list(map(int,output.split()[:4])))
    assert vals[0][0]==vals[1][0]
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(dict(query=q,labels=labels,area=vals[0],disk=vals[1])))
    tmp.replace(path)
if __name__=='__main__':
    work=Path(sys.argv[1]);dest=work/'six';dest.mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(int(sys.argv[2])) as pool:
        list(pool.map(run,universe().items()))
