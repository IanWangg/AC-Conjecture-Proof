"""Scan all backward endpoints against the five forward witnesses, in parallel shards."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from collections import Counter
import sys,json,subprocess
w=Path(sys.argv[1])
rows=(w/'backward.tsv').read_bytes().splitlines(keepends=True)
# Subgroup controls and stratified scan leave the five-witness input files last.
assert len((w/'packed.tsv').read_text().splitlines())==5
def shard(i):
    part=w/f'part{i}.tsv'
    part.write_bytes(b''.join(rows[i::24]))
    out={}
    for tool,file in [('index','packed.tsv'),('tails','marked.tsv')]:
        target=w/f'part{i}-{tool}.json'
        subprocess.run([w/tool,w/file,part,target],stderr=subprocess.DEVNULL,check=True)
        out[tool]=json.loads(target.read_text())
    return out
with ThreadPoolExecutor(max_workers=14) as pool: results=list(pool.map(shard,range(24)))
# One Python coordinator thread per single-process external worker.
print(json.dumps(dict(reverse_rows=len(rows),shards=results),indent=2))
