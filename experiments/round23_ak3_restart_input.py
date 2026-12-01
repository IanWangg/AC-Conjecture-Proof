"""Record the minimal synchronized root starting sets for each root port and collar."""
from pathlib import Path
import sys
from round23_ak3_companions import data
from round23_ak3_restart import setup
from round23_ak3_tree_bound import parse
def prepare(w,ch,name,files,dest):
    g,t,ps=data(ch,name);opt=setup(g,ps[0]);keys=set()
    for f in files:
        for row in f.open():
            _,arms=parse(row);a,b,l,r=next(t for t in arms if t[0] in ps[0]);keys.add((a,l))
    with dest.open('w') as out:
        for a,l in sorted(keys):
            for i,alts in enumerate(t):
                for j,rule in enumerate(alts):
                    for v in opt(rule,a,l):print(a,l,i,j,len(v),*sorted(v),file=out)
    print(len(keys),'root collars',flush=True)
if __name__=='__main__':prepare(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],list(map(Path,sys.argv[5:])),Path(sys.argv[4]))
