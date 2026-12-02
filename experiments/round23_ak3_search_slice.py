"""Cross-audit pass zero using existing independent Whitehead and GL2 decisions."""
import json,gzip,sys,subprocess
from pathlib import Path
from collections import Counter
w=Path(sys.argv[1]).resolve()
counts=Counter()
states=set()
for i in range(120):
    with gzip.open(w/f'beam-0-{i}.gz','rt') as f:
        counts.update(json.loads(next(f)))
        states.update(f)
(w/'f0.tsv').write_text(''.join(sorted(states)))
(w/'control.json').write_bytes((w/'cal2').read_bytes())
for program,name in [('audit','slice'),('subgroups','subgroups')]:
    with open(w/(name+'.json'),'w') as out:
        subprocess.run([sys.executable,'-B',f'experiments/round22_ak3_search_{program}.py',w],stdout=out,check=True)
(w/'pass0.json').write_text(json.dumps(counts))
