"""Expand a bundled signed marking to its literal AK(3) ledger; 'all' checks the bundle."""
import gzip,hashlib,json,subprocess,sys
from pathlib import Path
from round01_ak3_archive import cyclic_word,min_rotation,pair_key
from elementary_verify import inverse,reduce
from free_waypoint_search import expand_edge
from round07_automorphism_transport import normalize_pair
from round22_ak3_search_strict import check

scratch=Path(sys.argv[1]).resolve()
scratch.mkdir(parents=True,exist_ok=True)
wanted=sys.argv[2]
bundle=Path(sys.argv[3]) if len(sys.argv)>3 else Path('certificates/round23_ak3_search_signed_six.jsonl.gz')
strict=scratch/'strict'
if not strict.exists():subprocess.run(['c++','-O2','-std=c++17','experiments/round06_stable_proof_strict_verify.cpp','-o',strict],check=True)
minima=json.load(gzip.open('certificates/round20_ak3_c33_minima_routes.json.gz','rt'))
seeds=Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()[:9]
register=json.load(gzip.open('certificates/round23_ak3_six_register.json.gz','rt'))
seen=set();counts={}
with gzip.open(bundle,'rt') as records:
    for line in records:
        item=json.loads(line);label=item['label']
        if wanted!='all' and wanted!=label:continue
        assert label not in seen and register[label]['ordinary']=='open'
        seen.add(label)
        mode,row,slot,signs=label.split('/')
        proof=minima[int(row)-1]['certificate']
        marking=seeds[int(row)-1].split()
        if slot=='1':marking.reverse()
        st=tuple(marking);ops=proof['moves']+normalize_pair(tuple(proof['target']),st)
        assert len(item['edges'])==6
        for n,(edge,receiver,sign) in enumerate(zip(item['edges'],mode+mode[-1],signs)):
            i,u,v,q=edge
            assert i==int(receiver=='B') and (n!=0 or not q)
            donor=marking[1-i] if sign=='+' else inverse(marking[1-i])
            assert len(u)==len(marking[i]) and u in marking[i]*2
            assert len(v)==len(donor) and v in donor*2
            marking[i]=min_rotation(cyclic_word(reduce(u+q+v+inverse(q))))
            st,moves=expand_edge(st,edge);ops+=moves
            assert pair_key(st)==pair_key(marking)
        ledger=dict(proof,target=list(st),moves=ops)
        assert list(st)==item['endpoint'] and check(scratch,ledger,strict)==item['strict']
        assert hashlib.sha256(json.dumps(ledger,sort_keys=True,separators=(',',':')).encode()).hexdigest()==item['sha256']
        counts[item['source']]=counts.get(item['source'],0)+1
        if wanted!='all':print(json.dumps(ledger));break
if wanted=='all':
    assert seen=={k for k,v in register.items() if v['ordinary']=='open'}
    print(json.dumps(dict(verified=len(seen),sources=counts)))
elif not seen:raise SystemExit('no such ordinary-open marking')
