"""Positive checks on the bounded defect and on actual signed flat products."""
import json,random,sys
from collections import Counter
from pathlib import Path
from free_waypoint_search import words_upto
from elementary_verify import inverse,reduce
from round01_ak3_archive import cyclic_word
from round23_ak3_search_subwords import check,current
w=Path(sys.argv[1]);rng=random.Random(23183)
small=[q for q in words_upto(9) if q]
bases=[l.split() for l in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]]
tested=Counter();maxima=Counter()
for i in range(6000):
    a,b=rng.choice(bases);n=rng.randrange(1,5);m=rng.randrange(1,6)
    factors=[a]*n+[b]*m;rng.shuffle(factors);word=''
    for u in factors:
        if rng.randrange(2):u=inverse(u)
        q=rng.choice(small);word=reduce(word+q+u+inverse(q))
    t=cyclic_word(word)
    if t:
        assert check((a,b,t,n,m)) is None;tested['signed_flat']+=1
    u=cyclic_word(rng.choice(small));v=cyclic_word(rng.choice(small));q=rng.choice(small)
    t=cyclic_word(reduce(u+q+v+inverse(q)))
    for k in range(2,8):
        delta=current(t,k).copy() if t else Counter()
        delta.subtract(current(u,k));delta.subtract(current(v,k))
        d=sum(map(abs,delta.values()));assert d<=6*(k-1)
        maxima[k]=max(maxima[k],d);tested['pants']+=1
(w/'subword-controls.json').write_text(json.dumps(dict(tested=tested,observed_maxima=maxima)))
