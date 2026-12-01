"""Test pure block twists and equal-class Hurwitz half twists on each signed expansion."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import json,argparse,subprocess,time
from round22_ak3_shared import spherical_factors,inspect,lift,reorder,audit,reduce,conjugator
from round22_ak3_menu import census,signed_expansion,menu
def main():
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path);ap.add_argument('dest',type=Path);ap.add_argument('binary')
    ap.add_argument('--iterations',type=int,default=5000);ap.add_argument('--workers',type=int,default=1)
    a=ap.parse_args();a.dest.mkdir(parents=True,exist_ok=True)
    src=[line.split() for line in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    def run(p):
        dest=a.dest/p.name
        if dest.exists():return
        entry=json.loads(p.read_bytes());proof=entry.get('witness')
        if not proof:return
        m,r,j=p.stem.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(j)];f=e['first_receiver']
        old=signed_expansion(m,f,e['signs']);raw=proof if isinstance(proof,list) else spherical_factors(e['boundary'],proof)
        out=[]
        for signs in product((-1,1),repeat=len(m)+1):
            word=signed_expansion(m,f,signs)
            if census(word)!=census(old):continue
            terms=reorder(old,raw[:-1],word)+[raw[-1]]
            line=' '.join([m,str(f),''.join('+' if z==1 else '-' for z in signs),*terms])
            v=json.loads(subprocess.check_output([a.binary,str(a.iterations)],input=line+'\n',text=True));v['signs']=signs
            if v['mismatch']==0:
                terms=v['factors'];assert not reduce(''.join(terms))
                for z,k in zip(word,terms):
                    w=pair[z.lower()=='y'];conjugator(w if z.islower() else w[::-1].swapcase(),k)
                conjugator(e['boundary'][-1],terms[-1])
                v['actual']=lift(pair,m,f,signs,inspect(pair,m,f,signs,terms[:-1]));assert v['actual']
            out.append(v)
        dest.write_text(json.dumps(out))
    with ThreadPoolExecutor(a.workers) as pool:list(pool.map(run,sorted(a.folder.glob('*.json'))))
if __name__=='__main__':main()
