"""Full reverse side versus a reproducible subset of pass-zero beam rows."""
import json,sys,subprocess,random
from pathlib import Path
from round05_ak3_orbit_audit import word_orbit
from round06_stable_proof_cap23_charts import compact_row
w=Path(sys.argv[1]).resolve()
def load(name):
    return [tuple(l.split()) for l in (w/name).read_text().splitlines()]
f=random.Random(2323).sample([p for p in load('f0.tsv') if 34<=sum(map(len,p))<=42 and max(map(len,p))<=31],1024)
r=load('rplus.tsv')
def emit(name,rows):
    (w/name).write_text(''.join(a+'\t'+b+'\n' for a,b in rows))
emit('sample1024.tsv',f)
(w/'packed1024.tsv').write_bytes(b''.join(sorted(set(map(compact_row,f)))))
emit('marked1024.tsv',sorted({tuple(sorted(p)) for a,b in f for p in zip(word_orbit(a),word_orbit(b))}))
# Swapping sides preserves the existential join and the allowed signed alphabet.
# Small reverse energies make the direct bridge bound needlessly expensive.
for i in range(8):
    dest=w/f'subgroup-{i}.json'
    if dest.exists():continue
    part=r[i::8]
    low=[p for p in part if sum(map(len,p))<=20]
    high=[p for p in part if sum(map(len,p))>20]
    emit('reverse-shard.tsv',part)
    emit('high-shard.tsv',high)
    (w/'packed-low.tsv').write_bytes(b''.join(sorted(set(map(compact_row,low)))))
    result={}
    for tag,exe,source,other in [('small','index','packed-low.tsv','sample1024.tsv'),
                                  ('large','index','packed1024.tsv','high-shard.tsv'),
                                  ('tails','tails','marked1024.tsv','reverse-shard.tsv')]:
        target=w/f'{exe}-answer.json'
        subprocess.run([w/exe,w/source,w/other,target],check=True)
        result[tag]=json.loads(target.read_text())
        assert 'NO_' in result[tag]['status'],result[tag]
    dest.with_suffix('.tmp').write_text(json.dumps(result))
    dest.with_suffix('.tmp').rename(dest)
