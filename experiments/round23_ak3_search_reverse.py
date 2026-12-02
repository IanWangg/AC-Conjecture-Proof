import random,sys,json
from pathlib import Path
from round22_ak3_search_walk import walk
w=Path(sys.argv[1])
known=[tuple(l.split()) for l in (w/'known.tsv').read_text().splitlines()]
rows=set(known)
stats=[]
for i in range(32):
    seeds=[('x','y')] if i%2==0 else known
    frontier,count=walk(seeds,False,random.Random(23000+i),68,512)
    stats.append(count)
    rows.update(frontier)
(w/'r0.tsv').write_text(''.join(a+'\t'+b+'\n' for a,b in sorted(rows)))
(w/'reverse.json').write_text(json.dumps(stats))
