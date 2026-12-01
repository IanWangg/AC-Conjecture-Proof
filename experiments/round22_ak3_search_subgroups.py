"""Cross-check a stratified above-33 subgroup slice with two repository engines."""
from pathlib import Path
from random import Random
from itertools import product
from round06_stable_proof_cap23_charts import compact_row
from round01_ak3_archive import pair_key
import sys,json,subprocess
w=Path(sys.argv[1])
def test(f,r,name):
    def write(path,rows):
        (w/path).write_text(''.join(a+'\t'+b+'\n' for a,b in sorted(rows)))
    (w/'packed.tsv').write_bytes(b''.join(sorted(set(map(compact_row,f)))))
    marked=set()
    for a,b in [('x','y'),('y','x')]:
        for u,v in product((a,a.upper()),(b,b.upper())):
            t=str.maketrans('xXyY',u+u.swapcase()+v+v.swapcase())
            marked.update(pair_key([x.translate(t),y.translate(t)]) for x,y in f)
    write('marked.tsv',marked)
    write('targets.tsv',r)
    result={}
    for program,source in [('index','packed.tsv'),('tails','marked.tsv')]:
        output=w/(name+program+'.json')
        subprocess.run([w/program,w/source,w/'targets.tsv',output],check=True)
        result[program]=json.loads(output.read_text())
    return result
rng=Random(2203)
def sample(file,lo,hi,n):
    eligible=[tuple(s.split()) for s in (w/file).read_text().splitlines()
              if lo<=len(s)-1<=hi and max(map(len,s.split()))<=31]
    return rng.sample(eligible,n)
control=test([('x','y')],[pair_key(('xy','y'))],'control')
assert all('NO_' not in s['status'] for s in control.values())
scan=test(sample('forward.tsv',34,40,128),sample('backward.tsv',38,40,512),'scan')
rows=json.loads(Path('results/round22_ak3_search_batch.json').read_text())['closest']
near=test(sorted({tuple(r[2]) for r in rows}), sorted({tuple(r[3]) for r in rows}),'near')
print(json.dumps(dict(control=control,scan=scan,near=near),indent=2))
