"""Publish checked numerical summaries and the complete keyed six-product register."""
from pathlib import Path
from collections import Counter,defaultdict
import gzip,json,sys,hashlib
from round23_ak3_extensions import keys
def build(w):
    def obj(s):return json.loads((w/(s+'.json')).read_bytes())
    def publish(t,v):Path('results',f'round23_ak3_{t}.json').write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
    five=obj('five-summary');prev=json.loads(Path('results/round22_ak3_bounds.json').read_bytes())
    five['catalogue_rows']={k:dict(previous_five=v['counts'],round23_ordinary_exclusions=v['open'],ordinary_lower_bound=6) for k,v in prev['five']['rows'].items()}
    five['scope']='Unrestricted length for ordinary products from the nine indicated markings to first primitive row.';publish('bounds',five)
    rows=json.loads(gzip.decompress((w/'six-register.json.gz').read_bytes()));dest=Path('certificates/round23_ak3_six_register.json.gz')
    encoded=json.dumps(rows,separators=(',',':'),sort_keys=True).encode();dest.write_bytes(gzip.compress(encoded,compresslevel=9,mtime=0))
    def tally(rs):
        c=Counter();c['signed']=0
        for r in rs:
            c['signed']+=1;c[r['ordinary']]+=1;c['flat_'+{0:'negative',1:'positive',None:'open'}[r['sphere']]]+=1
        return dict(c)
    by=defaultdict(list);source=defaultdict(list)
    for k,r in rows.items():
        mode,row,slot,s=k.split('/');by[row].append(r);source[f'{mode}/{row}/{slot}'].append(r)
    total=tally(rows.values());assert total['signed']==18432 and total['excluded']+total['open']==18432
    six=obj('six-summary')
    for mode,r in six['modes'].items():
        t=tally(v for k,v in rows.items() if k.startswith(mode+'/'))
        assert t['signed']==1152 and all(t.get(k,0)==r.get(z,0) for k,z in (('excluded','excluded'),('open','open'),('flat_negative','sphere_0'),('flat_positive','sphere_1'),('flat_open','sphere_None')))
    assert len(by)==9 and all(len(v)==2048 for v in by.values()) and all(len(v)==64 for v in source.values())
    six.update(normalized=total,unnormalized_sign_and_receiver_choices=2*total['signed'],
         by_minimum={k:tally(v) for k,v in by.items()},by_mode_minimum_slot={k:tally(v) for k,v in source.items()},
         actual_corridor_extensions={k:rows[k] for k in keys()},surface_receipts=obj('surface-summary'),
         register_description='Keys are first five receivers/minimum/first slot/six signs. The sixth receiver repeats the fifth.',
         register_uncompressed_sha256=hashlib.sha256(encoded).hexdigest())
    publish('six',six);switch=obj('switch-summary')
    if (w/'extra-profile-summary.json').exists():switch['additional_AAABAA']=obj('extra-profile-summary')
    publish('switch',switch)
    pre=dict(former_five_corridor=obj('prefix-summary'),ABBBBB=obj('fixed-six-summary'),marker=obj('marker-results'))
    if (w/'corridor-prefix-summary.json').exists():pre['six_corridor']=obj('corridor-prefix-summary')
    if (w/'corridor-sew-summary.json').exists():pre['last_extension_pivot']=obj('corridor-sew-summary')
    publish('first_products',pre)
    ed=obj('branch-metadata');ed.pop('ledgers');publish('endpoints',dict(archived=obj('endpoint-summary'),additional=obj('branch-endpoint-summary'),additional_sample=ed))
    publish('controls',{k:obj(k) for k in ('controls','calibration','calibration-plus','positive-trees','six-controls','switch-control','sweep-controls','parallel-controls','fork-controls','fourth-controls')})
    print(total,flush=True)
if __name__=='__main__':build(Path(sys.argv[1]))
