"""Regenerate the one-letter partition and compare every viable sign and collar."""
from pathlib import Path
from itertools import permutations,product
import sys,subprocess
from round23_ak3_layers import initial
def reproduce(work,name,middle,flags=None,binary=None):
    records=[]
    hub=(work/(name+'.audit')).read_text().split(' ',1)[0]
    for line in (work/f'{name}.ports.{middle}').read_text().splitlines():
        left,right=line.split('|')
        if flags is None:flags=31 if name.endswith('02') else 1
        z=left.split();ports=list(zip(z[::2],z[1::2]))
        # The common hub follows the three disjoint cores in the stored marking.
        if middle<0:
            specs=[list(zip(ports,[(hub,c) for c in letters])) for letters in permutations('xXyY',3)]
        else:specs=[list(zip(ports[::2],ports[1::2]))]
        for ends in specs:
            rows=[[f'{a} {b} {c} {d}']+([f'{a} {b} {c} .'] if c==d.swapcase() else []) for (a,c),(b,d) in ends]
            for arms in product(*rows):records.append(f'{flags} '+' '.join(arms))
    out=subprocess.check_output([binary or work/'sectors-check',work/(name+'.audit')],input='\n'.join(records)+'\n',text=True).splitlines()
    expected=list(initial(work/f'{name}.live.{middle}'))
    assert sorted(out)==sorted(expected)
    return len(records),len(out)
if __name__=='__main__':
    w=Path(sys.argv[1])
    for name in ('ABAB-07-02','ABAB-07-05'):
        for mid in (-1,0,1,2):print(name,mid,*reproduce(w,name,mid),flush=True)
