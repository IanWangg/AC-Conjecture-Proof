"""Exact subgroup joins from the 1,024 calibrated witnesses to new backward beams."""
import json,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from round06_stable_proof_cap23_charts import compact_row
w=Path(sys.argv[1]).resolve()
r=set((w/'counter-only.tsv').read_bytes().splitlines(keepends=True))
r.difference_update((w/'rplus.tsv').read_bytes().splitlines(keepends=True));r=sorted(r)
def scan(i):
    final=w/f'counter-join-{i}.json'
    if final.exists():return
    subset=r[i::128]
    part=w/f'cj-{i}.tsv';part.write_bytes(b''.join(subset))
    low=[line for line in subset if len(line)-2<=20]
    high=[line for line in subset if len(line)-2>20]
    hi=w/f'cj-{i}-high.tsv';hi.write_bytes(b''.join(high))
    tasks=[('large','index',w/'packed1024.tsv',hi),('all','tails',w/'marked1024.tsv',part)]
    if low:
        lo=w/f'cj-{i}-low.tsv'
        lo.write_bytes(b''.join(sorted({compact_row(tuple(l.decode().split())) for l in low})))
        tasks.append(('small','index',lo,w/'sample1024.tsv'))
    data=dict(reverse=len(subset),low=len(low))
    log=w/f'cj-{i}.log'
    with log.open('a') as err:
        for tag,exe,src,other in tasks:
            ans=w/f'cj-{i}-{tag}.json'
            tmp=ans.with_suffix('.tmp')
            if not ans.is_file():
                subprocess.run([w/exe,src,other,tmp],check=True,stderr=err)
                tmp.rename(ans)
            data[tag]=json.loads(ans.read_text());assert 'NO_' in data[tag]['status'],(i,data[tag])
    final.with_suffix('.tmp').write_text(json.dumps(data));final.with_suffix('.tmp').rename(final)
with ThreadPoolExecutor(max_workers=int(sys.argv[2]) if len(sys.argv)>2 else 8) as pool:
    list(pool.map(scan,range(128)))
