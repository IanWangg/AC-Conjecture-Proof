"""One more product against every enlarged reverse pair for all entries and samples."""
import json,sys,subprocess,random
from pathlib import Path
from round01_ak3_archive import pair_key,cyclic_word
from elementary_verify import inverse,reduce
w=Path(sys.argv[1]).resolve()
def put(n,states):(w/n).write_text(''.join(a+'\t'+b+'\n' for a,b in states))
def scan(f,r):return json.loads(subprocess.check_output([w/'expanded-step',w/f,w/r]))
a,b='XyxYY','yX';q='xyyy';c=cyclic_word(reduce(a+q+b+inverse(q)))
trans=str.maketrans(dict(x='xy',X='YX',y='y',Y='Y'))
put('expanded-control-f.tsv',[pair_key((a,b))]);put('expanded-control-r.tsv',[pair_key((reduce(c.translate(trans)),reduce(b.translate(trans))))])
control=scan('expanded-control-f.tsv','expanded-control-r.tsv');assert control['hits']
(w/'expanded-step-control.json').write_text(json.dumps(control))
def load(name):return [tuple(l.split()) for l in (w/name).read_text().splitlines()]
sources=set(load('entries.tsv'))
for i,n in enumerate(['f0','open','corridor','rescue','descent-pass-0','targeted']):
    sources.update(random.Random(238214+i).sample(load(n+'.tsv'),1024))
sources=sorted(sources)
for shard in range(16):
    dest=w/f'expanded-step-{shard}.json'
    if dest.exists():continue
    put('expanded-step-slice.tsv',sources[shard::16])
    result=scan('expanded-step-slice.tsv','counter-union.tsv')
    assert result['hits']==0,result
    dest.with_suffix('.tmp').write_text(json.dumps(result));dest.with_suffix('.tmp').rename(dest)
