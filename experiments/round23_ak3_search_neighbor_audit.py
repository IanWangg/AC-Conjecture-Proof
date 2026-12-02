"""Two independent one-extra-product tests over the six-product and pass-zero union."""
import json,sys,subprocess,hashlib
from pathlib import Path
from collections import defaultdict
from round01_ak3_archive import pair_key,cyclic_key,cyclic_word
from elementary_verify import reduce,inverse
# The reference module runs its full previous-round CLI on import. Load just
# its unchanged, stand-alone marking functions from the pinned repository.
reference={}
exec(Path('experiments/round22_ak3_search_audit.py').read_text().split('w=Path(sys.argv[1])')[0],reference)
frame,images,orbit=(reference[k] for k in ('frame','images','orbit'))
w=Path(sys.argv[1]).resolve()
def load(p):return [tuple(l.split()) for l in p.read_text().splitlines()]
def put(p,rows):p.write_text(''.join(a+'\t'+b+'\n' for a,b in rows))
def index(rows):
    result=defaultdict(set)
    for p in rows:
        for a,b in orbit(frame(p)):
            result[a].add(b)
            result[b].add(a)
    return result
def run(tag,rev,table,rows):
    f=w/'neighbor-input.tsv';put(f,rows)
    triples=w/'triples.tsv'
    a=json.loads(subprocess.check_output([w/'neighbor',rev,f,triples]))
    candidate=set()
    for p in rows:
        v=frame(p)
        for i in (0,1):
            for s in (1,-1):
                perms=('x'+('y' if s==1 else 'Y'),'y') if i==0 else ('x','y'+('x' if s==1 else 'X'))
                z=tuple(map(cyclic_key,images(v,*perms)))
                prefix=z[i]+'\t'+z[1-i]+'\t'
                for t in table.get(z[1-i],()):
                    candidate.add(prefix+t)
    with triples.open() as stream:
        for line in stream:candidate.remove(line.rstrip('\n'))
    assert not candidate
    with triples.open('rb') as stream:
        b=json.loads(subprocess.check_output([w/'contact'],stdin=stream))
    assert (a['triples'],a['hits'])==(b['triples'],b['hits'])
    assert (a['hits']>0)==(tag=='control'),(tag,a,b)
    dest=w/f'neighbor-{tag}.json'
    dest.with_suffix('.tmp').write_text(json.dumps(dict(triangle=a,contact=b)))
    dest.with_suffix('.tmp').rename(dest)
# Construct a product in an archive marking and transport by a Nielsen shear.
u,d=('XyxYY','yX')
q='xyyy'
new=cyclic_word(reduce(u+q+d+inverse(q)))
p=pair_key(images((new,d),'xy','y'))
rev=w/'neighbor-control.tsv';put(rev,[p])
run('control',rev,index([p]),[pair_key((u,d))])
family=sys.argv[2] if len(sys.argv)>2 else 'baseline'
assert family in ('baseline','open')
r=w/'rplus.tsv'
table=index(load(r))
allrows=sorted(set(load(w/'f0.tsv')+load(w/'corridor.tsv')))
prefix=''
if family=='open':
    allrows=sorted(set(load(w/'open.tsv')).difference(allrows))
    prefix='open-'
for k in range(64):
    if not (w/f'neighbor-{prefix}{k}.json').exists():
        run(prefix+str(k),r,table,allrows[k::64])
