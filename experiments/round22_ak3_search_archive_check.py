"""Read just the printed pure ledgers, without importing the archive replay code."""
from functools import lru_cache
from pathlib import Path
import zipfile,re,sys,json
w=Path(sys.argv[1])
@lru_cache(maxsize=131072)
def canon(word):
    while len(word)>1 and word[0]==word[-1].swapcase(): word=word[1:-1]
    if len(word)>39: return ''
    return min(v[k:]+v[:k] for v in (word,word[::-1].swapcase()) for k in range(len(word)))
rows=set()
states=paths=0
with zipfile.ZipFile(w/'pure.zip') as archive:
    for name in archive.namelist():
        if not re.fullmatch(r'n\d+row\d+_pureAC\.txt',Path(name).name): continue
        paths+=1
        for line in archive.read(name).splitlines():
            m=re.match(rb'^\s*(start|\d+\s+(?:r1|r2|swap))\s*.*?<([xyXY]+),\s*([xyXY]+)>\s*$',line)
            if not m: continue
            states+=1
            p=tuple(sorted(canon(s.decode()) for s in m.groups()[1:]))
            if p[0] and sum(map(len,p))<=40: rows.add(p)
expected={tuple(s.split()) for s in (w/'known.tsv').read_text().splitlines()}
assert paths==640 and states==444209 and rows==expected
print(json.dumps(dict(paths=paths,printed_states=states,keys=len(rows))))
