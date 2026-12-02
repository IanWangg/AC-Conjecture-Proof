"""Check run classes against every raw six-, seven- and eight-letter record."""
from collections import defaultdict
from itertools import groupby,product
from math import prod
from pathlib import Path
import json
from round23_ac_disproof_signs import canonical
from round23_ac_disproof_classes import alternate


def compositions(n):
    if not n:yield ()
    for i in range(1,n+1):
        for tail in compositions(n-i):yield (i,*tail)


def key(s):
    runs=[(a,list(g)) for a,g in groupby(s,key=str.lower)]
    return tuple((a,len(r),r.count(a) if i+1<len(runs) else None)
                 for i,(a,r) in enumerate(runs))


if __name__=='__main__':
    folder=Path(__file__).resolve().parents[1]/'results'
    out={}
    for n,name in [(6,'six'),(7,'seven'),(8,'eight'),(9,'nine')]:
        by_class={};representatives=set()
        flat=None
        if n<9:
            r=json.loads((folder/f'round23_ac_disproof_{name}.json').read_text())
            flat={s:row[-1] for s,row in r['first_excluding_depth'].items()} if 'gap_masks' in r else r
        for letters in product('xXyY',repeat=n):
            s=''.join(letters);k=key(s);c=canonical(s)
            assert key(c)==key(alternate(s))==k and canonical(alternate(s))==c
            representatives.add(c)
            if flat is not None:
                assert by_class.setdefault(k,flat[s])==flat[s]
        expected=2*sum(prod(i+1 for i in parts[:-1]) for parts in compositions(n))
        assert len(representatives)==expected
        if flat is not None:assert len(by_class)==expected
        out[n]=dict(classes=expected,signed_words=4**n,raw_depths_checked=len(flat) if flat else 0)
    print(json.dumps(out,sort_keys=True,indent=2))
