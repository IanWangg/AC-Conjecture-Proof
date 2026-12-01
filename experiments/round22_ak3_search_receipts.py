"""Archive reproducible frontier snapshots, hashes, product checks and controls."""
import gzip,json,sys
from pathlib import Path
from hashlib import sha256
from euclidean_primitive_audit import primitive_cyclic_word
from stallings_search import primitive
w=Path(sys.argv[1])
result={}
for side in ['seventh','forward','step-control']:
    result[side]={k:json.loads((w/f'{side}-{k}.json').read_text()) for k in ['brute','native']}
    native=result[side]['native']
    assert bool(native['hit'])==bool(result[side]['brute']['hits'])
result['seventh'].update(json.loads((w/'seventh-info.json').read_text()))
independent=json.loads((w/'first-independent.json').read_text())
assert independent==dict(count=result['seventh']['first_classes'],sha256=result['seventh']['first_sha256'])
result['first_independent']=independent
for name in ['forward','backward','seventh']:
    data=(w/(name+'.tsv')).read_bytes()
    Path('certificates/round22_ak3_search_'+name+'.tsv.gz').write_bytes(gzip.compress(data,mtime=0))
    result[name+'_sha256']=sha256(data).hexdigest()
    if name!='backward':
        words={s.decode() for s in data.split()}
        assert primitive('xxyxy') and primitive_cyclic_word('xxyxy')
        positives=sorted(s for s in words if primitive_cyclic_word(s))
        assert positives==sorted(s for s in words if primitive(s))
        result[name]['distinct_coordinates']=len(words)
        result[name]['primitive_coordinates']=positives
Path('results/round22_ak3_search_products.json').write_text(json.dumps(result,indent=2)+'\n')
