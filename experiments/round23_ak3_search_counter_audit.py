"""Full Whitehead catalogue for the enlarged reverse side and an independent sample."""
import json,sys,random,subprocess
from pathlib import Path
w=Path(sys.argv[1]).resolve()
sample=set()
for k,source in enumerate(('f0','open','corridor','rescue','descent-pass-0')):
    rows=(w/(source+'.tsv')).read_bytes().splitlines(keepends=True)
    sample.update(random.Random(23471+k).sample(rows,1024))
p=w/'counter-audit.tsv';p.write_bytes(b''.join(sorted(sample)))
answer=json.loads(subprocess.check_output([w/'ambient',p,w/'counter-union.tsv']))
bulk=json.loads(subprocess.check_output([w/'bulk','scan',w/'counter-index',p]))
assert answer['matching_forward_rows']==bulk['euclidean']==bulk['subtractive']==0 and answer['forward_rows']==bulk['rows']
(w/'counter-audit.json').write_text(json.dumps(dict(whitehead=answer,lookup=bulk)))
