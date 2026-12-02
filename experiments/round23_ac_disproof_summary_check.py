"""Audit the exported domain joins, mask orientations and theorem counts directly."""
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import groupby,product
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PREFIX='round23_ac_disproof_'
def read(name):return json.loads((ROOT/'results'/(PREFIX+name+'.json')).read_bytes())
def signature(w):
    runs=[(axis,list(run)) for axis,run in groupby(w,str.lower)]
    return tuple((axis,len(g),g.count(axis) if i+1<len(runs) else None) for i,(axis,g) in enumerate(runs))
def universe(n):return {''.join(w) for w in product('xXyY',repeat=n)}
def main():
    summary=read('incidence')
    for name,digest in summary['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest
    for n,tag in [(6,'six'),(7,'seven')]:
        d=read(tag);assert set(d['first_excluding_depth'])==universe(n)
        assert d['gap_masks']==[''.join(m) for m in product('01',repeat=n-1)]
        st={(w,m) for w,codes in d['first_excluding_depth'].items()
            for m,c in zip(d['gap_masks'],codes,strict=True) if c=='+'}
        if n==6:assert not st
        else:assert st=={(w,m) for w,m,v in read('seven_refined') if v=='mod4_prefix2'}
    d=read('eight');assert d.keys()==universe(8)
    assert {s for s,v in d.items() if v=='+'}=={s for s,v in read('eight_mod4').items() if v==2}
    d=read('nine');assert d.keys()==universe(9)
    passed={s for s in d if d[s]=='+'};q=read('nine_mod4')
    assert q.keys()==passed and sum(v=='+' for v in q.values())==1460
    for name,count in [('oneprimitive6_four',4),('oneprimitive6',48),('tail4_four0',10),
                       ('tail4_four2',1),('tail4_four3',0),('oneprimitive6_final',0),('primitive7',0)]:
        assert sum(v=='+' for v in read(name).values())==count
    for n in (3,4,5):
        g=read('nine_gaps'+str(n))
        assert g['first_excluding_depth'].keys()=={s for s,v in q.items() if v=='+'}
        expected={str(format(i,'08b')) for i in range(256) if i&1 and i.bit_count()==n}
        assert set(g['gap_masks'])==expected and all('+' not in row and len(row)==len(expected) for row in g['first_excluding_depth'].values())
    actual=summary['nine_remaining_after_unconditional_checks']
    filters=[]
    for f in (ROOT/'results').glob(PREFIX+'tail*.json'):
        rows=json.loads(f.read_bytes())
        filters.append({w for w,v in rows.items() if v!='+'})
    tables=[read(tag) for tag in actual['per_filter_on_remaining']]
    words=[]
    for w in passed:
        if min(w.lower().count('x'),w.lower().count('y'))<2:continue
        if any(t.get(w)=='excluded' for t in tables):continue
        axis=w[-1].lower();bad=False
        for i in range(1,9):
            if all(c.lower()==axis for c in w[i:]) and any(w[:i]+axis in t for t in filters):
                bad=True;break
        if not bad:words.append(w)
    assert len(words)==actual['signed_words']
    counts=Counter(map(signature,words))
    assert {signature(k):v for k,v in actual['class_signed_multiplicities'].items()}==counts
    q6=summary.get('nine_exactly_six_occupied_gaps')
    if q6:
        record=read('nine_gaps6' if q6['domain_complete'] else 'nine_gaps6_checked')
        forbidden=defaultdict(set)
        for w,codes in record['first_excluding_depth'].items():
            for m,code in zip(record['gap_masks'],codes,strict=True):
                if code!='+':forbidden[signature(w)].add(m)
        freq=Counter()
        for w in words:freq.update(set(record['gap_masks'])-forbidden[signature(w)])
        assert dict(freq)==q6['surviving_signed_schedule_counts_by_mask']
        assert sum(freq.values())==q6['surviving_signed_schedule_mask_pairs']
        possible=[w for w in words if set(record['gap_masks'])-forbidden[signature(w)]]
        assert len(possible)==q6['surviving_signed_words']
        first=read('nine_initial1')
        minimum=6 if any(first[w]==0 for w in possible) else 7
        assert minimum==summary['nine_minimum_necessary_row_products']
    print('Verified receipt digests, expanded domains, exclusions and mask intersections.')


if __name__=='__main__':main()
