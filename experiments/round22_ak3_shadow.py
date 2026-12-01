"""Test low-width positive-genus quadratic consequences of actual shared relators."""
import argparse,json,subprocess
from pathlib import Path
from itertools import product
from concurrent.futures import ThreadPoolExecutor
from round22_ak3_rewire import all_relations
from round22_ak3_menu import menu,signed_expansion,census

def run_entry(path,rows,dest,binary):
    if (dest/path.name).exists():return
    native=json.loads(path.read_text())
    if not native['hit']:return
    mode,row,case=path.stem.split('-')
    src=rows[int(row)-1];e=menu(mode,src)[int(case)];first=e['first_receiver']
    output=[];cache={}
    for signs in product((-1,1),repeat=len(mode)+1):
        if census(signed_expansion(mode,first,signs))!=tuple(e['multiplicities']):continue
        stats=[0,0];obstruction=None;seen=set()
        for swaps in range(1<<(len(signs)-1)):
            if obstruction:break
            # Formal independent conjugators of the literal source rows.
            marked=['z'+src[0]+'Z','t'+src[1]+'T']
            for (g,w),pairs in sorted(all_relations(marked,mode,first,signs,e['boundary'][-1],swaps).items(),key=lambda k:(len(k[0][1]),k[0][0])):
                if g!=1 or len(w)>6 or (g,w) in seen:continue
                seen.add((g,w))
                if (g,w) not in cache:
                    try:
                        bit=subprocess.check_output([binary],input=' '.join([str(g),*w])+'\n',text=True,timeout=2)
                        cache[g,w]=bool(int(bit))
                    except subprocess.TimeoutExpired:cache[g,w]=None
                result=cache[g,w]
                if result is False:
                    obstruction=dict(swaps=swaps,pairs=pairs,genus=g,words=w);break
                stats[int(result is None)]+=1
        output.append(dict(signs=signs,positive=stats[0],pending=stats[1],obstruction=obstruction))
    (dest/path.name).write_text(json.dumps(output))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path);p.add_argument('dest',type=Path);p.add_argument('binary');p.add_argument('--workers',type=int,default=1)
    a=p.parse_args();a.dest.mkdir(parents=True,exist_ok=True)
    rows=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(lambda f:run_entry(f,rows,a.dest,a.binary),sorted(a.src.glob('*.json'))))
