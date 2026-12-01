"""Replay independently constructed controls and verify native and split decisions."""
import argparse
import json
from pathlib import Path
import subprocess
from round22_ak3_shared import inspect,lift,conjugate,inverse,reduce,replay,spherical_factors
from round22_ak3_menu import menu,census,signed_expansion
from round21_ak3_four_products_verify import cyclic,primitive_cyclic_word

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('contract');ap.add_argument('split')
    ap.add_argument('--controls',type=Path,default=Path('certificates/round22_ak3_controls.json'))
    args=ap.parse_args()
    results={}
    for mode,v in json.loads(args.controls.read_text()).items():
        proof=v['certificate']
        assert replay(proof)==v['replay']
        source=proof['start'];ops=v['operations'];signs=[s for _,s,_ in ops]
        assert all(not primitive_cyclic_word(cyclic(w)) for w in source)
        rows=[[a] for a in source]
        raw=source[:]
        for i,s,g in ops:
            donor=rows[1-i]
            if s<0:donor=[inverse(w) for w in reversed(donor)]
            rows[i]=rows[i]+[conjugate(w,g) for w in donor]
            raw[i]=reduce(raw[i]+conjugate(raw[1-i] if s>0 else inverse(raw[1-i]),g))
            assert raw[i]==reduce(''.join(rows[i]))
        assert raw==['x','y']
        assert lift(source,mode,0,signs,inspect(source,mode,0,signs,rows[i]))
        e=next(e for e in menu(mode,source) if e['first_receiver']==0 and tuple(e['multiplicities'])==census(signed_expansion(mode,0,signs)))
        boundary=e['boundary']
        # Control sources may be based conjugates of cyclically reduced words.
        words=' '.join(map(cyclic,boundary))+'\n'
        def invoke(binary):
            return subprocess.check_output([binary],input=words,text=True).split(maxsplit=3)
        hit,joins,_,witness=invoke(args.contract)
        assert hit=='1' and invoke(args.split)[0]=='1'
        tree=json.loads(witness)
        spherical_factors(boundary,tree)
        results[mode]=dict(boundary=boundary,witness=tree,contractions=int(joins),elementary=len(proof['moves']))
    print(json.dumps(results))
if __name__=='__main__':main()
