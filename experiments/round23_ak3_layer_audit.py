"""Regenerate complete central-component collar layers and compare every nonpassing sign mask."""
from collections import Counter
from pathlib import Path
import subprocess,json,sys
from round23_ak3_layers import initial
from round23_ak3_tree_bound import parse,join,next_sectors
def run(w,name,mid):
    layer=w/'layers'/f'{name}.{mid}';front=Counter(initial(w/f'{name}.live.{mid}'));logs=[]
    for j in range(8):
        if not front:break
        s=(layer/f'{j}.in').read_text().splitlines();assert Counter(s)==front
        result=(layer/f'{j}.out').read_text().splitlines()
        for k in range(0,len(s),1000):
            out=subprocess.check_output([w/'tracks-check',w/(name+'.audit'),'3'],input='\n'.join(s[k:k+1000])+'\n',text=True).splitlines()
            assert out==result[k:k+1000]
        front=Counter();terminal=Counter()
        for row in result:
            flags,arms=parse(row)
            if not flags:continue
            children=list(next_sectors(flags,arms))
            if not children:terminal[row]+=1
            for v in children:front[join(flags,v)]+=1
        assert terminal==Counter((layer/f'{j}.done').read_text().splitlines())
        logs.append([len(s),sum(not v.startswith('0 ') for v in result),sum(terminal.values())])
        print(name,mid,j,*logs[-1],flush=True)
    assert not front
    (layer/'independent.json').write_text(json.dumps(logs))
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
