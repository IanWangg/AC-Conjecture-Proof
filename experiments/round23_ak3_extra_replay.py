"""Rerun the completed AAABAA solver outputs from their saved input sectors."""
from pathlib import Path
import json,sys,subprocess
from round23_ak3_tree_bound import parse
def replay(w):
    d=w/'switch-atlas/6';counts={}
    def verify(cmd,data,path):
        out=subprocess.check_output(cmd,input=data,text=True);assert out.splitlines()==path.read_text().splitlines(),path
        return [t for t in out.splitlines() if parse(t)[0]]
    for sub in sorted(d.glob('*-D2')):
        if not (sub/'summary.json').is_file():continue
        name=sub.name.split('-')
        if sub.name.startswith('full-'):
            for f in sorted(sub.glob('*.tracks-check')):
                stem=f.name.split('.')[0];src=sub/(stem+'.in');one=sub/(stem+'.traffic')
                verify([w/'traffic',src,'3'],(d/'fourth.in').read_text(),one)
                verify([w/'tracks-check',d/'fourth.audit','3'],src.read_text(),f)
            continue
        # The outside branch has middle -1, reflected in the first two fields of the directory.
        mid=-1 if sub.name.startswith('-1-') else int(name[0])
        kind=next(s for s in name if s in ('single','double'));cpp='cpp' in name
        rec=json.loads((sub/'summary.json').read_bytes());seen=0
        for j in range(len(rec['levels'])):
            src=sub/f'{j}.in';first=sub/f'{j}.coarse';seen+=len(src.read_text().splitlines())
            if cpp:
                geo=(d/'base.in').read_text();yes=verify([w/'switch-select',src,'3','6',kind],geo,first)
            else:yes=verify([w/'switch-sweep-check',d/'base.audit',kind],src.read_text(),first)
            if yes and kind=='double' and mid in (0,-1):
                if cpp:
                    second=sub/f'{j}.subset';assert second.read_text().splitlines()==yes
                    verify([w/'switch-fork',second,'6'],geo,sub/f'{j}.out')
                else:verify([w/'switch-parallel-check',d/'base.audit'],''.join(v+'\n' for v in yes),sub/f'{j}.out')
        counts[sub.name]=seen;print(sub.name,seen,flush=True)
    return counts
if __name__=='__main__':replay(Path(sys.argv[1]))
