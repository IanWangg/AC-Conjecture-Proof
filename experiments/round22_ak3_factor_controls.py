"""Positive spherical decisions from the strict shared-row realizations."""
import argparse,json,subprocess
from pathlib import Path
from round22_ak3_shared import reduce,inverse,conjugate,conjugator
from round22_ak3_menu import signed_expansion
def run(w):
    out={}
    for file in sorted(Path('certificates').glob('round22_ak3_*controls.json')):
        cases={}
        for m,item in json.loads(file.read_bytes()).items():
            pair=item['certificate']['start'];ops=item['operations'];ss=[s for i,s,g in ops];rows=[[v] for v in pair]
            for i,s,g in ops:
                extras=rows[1-i] if s==1 else [inverse(t) for t in rows[1-i][::-1]]
                rows[i]+=[conjugate(t,g) for t in extras]
            goal='xy'[i];terms=rows[i]+[inverse(goal)];assert not reduce(''.join(terms))
            symbols=signed_expansion(m,0,ss);labels={c:w for c,w in zip('xXyY',(pair[0],inverse(pair[0]),pair[1],inverse(pair[1])))}
            boundary=[labels[c] for c in symbols]+[inverse(goal)]
            assert len(terms)==len(boundary)
            for t,b in zip(terms,boundary):conjugator(b,t)
            line=[m,*pair,*[str(x) if x!='' else '.' for op in ops for x in op],str(len(boundary)),*boundary]
            size=int(subprocess.check_output([w/'factorcontrols'],input=' '.join(line)+'\n',text=True))
            assert size==len(terms);cases[m]=dict(width=size,verified_factors=terms)
        out[file.stem]=cases
    return out
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);w=a.parse_args().work
    obj=run(w);p=Path('certificates/round22_ak3_positive_factors.json')
    if p.exists():assert json.loads(p.read_bytes())==obj
    p.write_text(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n');print('21 native and independent positive factorizations')
