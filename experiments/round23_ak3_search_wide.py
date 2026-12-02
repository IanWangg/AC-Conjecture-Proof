"""All first-pass rows at energy 34--40 inside the packed word limit, against the reverse union."""
import sys,json,subprocess
from pathlib import Path
from round06_stable_proof_cap23_charts import compact_row
from round05_ak3_orbit_audit import word_orbit
w=Path(sys.argv[1]).resolve()
def load(file):return [tuple(l.split()) for l in (w/file).read_text().splitlines()]
def emit(file,rows):(w/file).write_text(''.join(a+'\t'+b+'\n' for a,b in rows))
def pack(file,rows):(w/file).write_bytes(b''.join(sorted(set(map(compact_row,rows)))))
def run(engine,a,b,name):
    dest=w/f'wide-{name}.json'
    if dest.exists():return
    tmp=dest.with_suffix('.tmp')
    subprocess.run([w/engine,w/a,w/b,tmp],check=True)
    result=json.loads(tmp.read_text())
    assert 'NO_' in result['status'],result
    tmp.rename(dest)
f=[p for p in load('f0.tsv') if 34<=sum(map(len,p))<=40 and max(map(len,p))<=31]
r=load('rplus.tsv');lo=[p for p in r if sum(map(len,p))<=20];hi=[p for p in r if sum(map(len,p))>20]
emit('wide-raw.tsv',f);pack('wide-f.tsv',f);pack('wide-low.tsv',lo)
run('index','wide-low.tsv','wide-raw.tsv','low')
for i in range(16):
    emit('wide-high.tsv',hi[i::16]);run('index','wide-f.tsv','wide-high.tsv',f'high-{i}')
for i in range(4):
    marked={tuple(sorted(row)) for a,b in f[i::4] for row in zip(word_orbit(a),word_orbit(b))}
    emit('wide-marked.tsv',sorted(marked))
    run('tails','wide-marked.tsv','rplus.tsv',f'tails-{i}')
