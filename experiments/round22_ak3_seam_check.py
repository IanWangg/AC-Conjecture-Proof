"""Rebuild all balanced separating subsets for each requested marked sphere."""
import argparse
from collections import Counter
import gzip
from itertools import combinations
import json
from pathlib import Path
import subprocess
from round22_ak3_bundle import files,gzip_json
from round22_ak3_shared import necklace,inverse
from round22_ak3_menu import exponents,menu
from round22_ak3_disks_collect import digest,dump
ARCHIVE=Path('certificates/round22_ak3_separating_subsets.json.gz')
OUT=Path('results/round22_ak3_separating_checks.json')
def check(w,n,known):
    m,r,i=n.split('-');pair=open('certificates/round18_ak3_c33_low20.tsv').read().splitlines()[int(r)-1].split()
    e=menu(m,pair)[int(i)];coeffs=list(map(necklace,e['boundary'][:-1]));rim=necklace(e['boundary'][-1]);all_=Counter(coeffs)
    signs=[tuple(map(necklace,(p,inverse(p)))) for p in pair];sub={}
    for k in range(2,len(coeffs)+1,2):
        for c in set(combinations(coeffs,k)):
            if exponents(''.join(c))!=(0,0):continue
            removed=Counter(c);assert all(removed[a]==removed[b] for a,b in signs)
            left=all_-removed;tag='-'.join(str(removed[a]) for a,b in signs)
            sub[tag]=[sum(left[x] for x in s) for s in signs]
            assert known[tag]['node']==digest(sorted([rim,*left.elements()]))
    assert sub.keys()==known.keys()
    req=''.join(' '.join([*pair,rim,*map(str,b)])+'\n' for b in sub.values());out=[]
    for solver in ('area','disk'):
        rs=subprocess.check_output([w/solver],input=req,text=True).splitlines()
        out.append([bool(int(z.split()[0])) for z in rs])
    assert out[0]==out[1]==[known[k]['hit'] for k in sub]
    return dict(tested=len(sub),positive=sorted(k for k,t in zip(sub,out[0]) if t))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('names',nargs='*');ap.add_argument('--pack',action='store_true');ap.add_argument('--restore',action='store_true');a=ap.parse_args()
    if a.pack:gzip_json(ARCHIVE,files(a.work/'seams-five'))
    else:
        ars=json.loads(gzip.decompress(ARCHIVE.read_bytes()))
        if a.restore:
            (a.work/'seams-five').mkdir(exist_ok=True,parents=True)
            for k,v in ars.items():dump(a.work/'seams-five'/(k+'.json'),v)
        else:
            results={n:check(a.work,n,ars[n]) for n in a.names}
            if OUT.exists():
                old=json.loads(OUT.read_bytes());assert all(old[k]==results[k] for k in old.keys()&results.keys());results={**old,**results}
            OUT.write_text(json.dumps(results,sort_keys=True,separators=(',',':'))+'\n')
            print(results)
