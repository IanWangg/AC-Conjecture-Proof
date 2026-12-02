"""Summarize verified checkpoints and stream the globally unique union."""
import gzip,hashlib,json,os,subprocess,sys
from collections import Counter,defaultdict
from pathlib import Path
w=Path(sys.argv[1]).resolve()
def read(n):return json.loads((w/n).read_text())
def tally(paths,old=None):
    hist=Counter()
    digest=hashlib.sha256()
    overlaps=0
    with subprocess.Popen(['sort','--parallel=1','--batch-size=512','-mu',*paths],env=dict(os.environ,LC_ALL='C'),stdout=subprocess.PIPE) as sort:
        for row in sort.stdout:
            hist[len(row)-2]+=1
            digest.update(row)
            if old and row in old:overlaps+=1
        assert sort.wait()==0
    return dict(distinct=sum(hist.values()),energy=dict(sorted(hist.items())),sha256=digest.hexdigest(),round22_overlap=overlaps if old else None)
shards=defaultdict(list)
for p in w.glob('beam-*-*.gz'):
    _,e,s=p.stem.split('-');shards[int(e)].append(int(s))
full=0
while len(shards.get(full,[]))==120:full+=1
partial={e:sorted(s) for e,s in shards.items() if e>=full}
groups=[read(f'group-{i}.json') for i in range((max(shards)+8)//8)]
assert sum(x['checkpoints'] for x in groups)==sum(map(len,shards.values()))
counts=Counter()
for g in groups:counts.update(g['counts'])
corr=read('corridor-result.json')
opened=read('open-result.json')
rescue=read('rescue-result.json')
targeted=read('targeted-result.json')
targeted['energy']=json.loads(subprocess.check_output([w/'merge-check',w/'targeted.tsv']))
assert sum(targeted['energy'].values())==targeted['frame']['rows']
follow=read('follow-result.json')
descent=[json.loads(p.read_text()) for p in sorted(w.glob('descent-pass-*.json'))]
bulk={p.stem:json.loads(p.read_text()) for p in sorted(w.glob('bulk-*.json'))}
assert all(bulk['bulk-'+n][k]==0 for n in ('entries','targeted','open','rescue','corridor','follow') for k in ('euclidean','subtractive','signed'))
assert all(bulk[f'bulk-group-{i}']['rows']==g['frame']['rows'] for i,g in enumerate(groups))
assert all('bulk-'+p.stem in bulk for p in w.glob('descent-pass-*.json'))
rank=sorted({tuple(row) for obj in [*(g['frame'] for g in [*groups,corr,opened,rescue,targeted,follow,*descent]),*bulk.values()] for row in obj['closest']},key=lambda row:(row[0],-row[1],row[2:]))[:5]
base=w/'corridor.sorted.tsv'
with base.open('wb') as out:subprocess.run(['sort','-u',w/'corridor.tsv'],env=dict(os.environ,LC_ALL='C'),stdout=out,check=True)
paths=sorted(w.glob('group-*.tsv'))
beam=tally(paths)
extra=[w/(p.stem+'.tsv') for p in sorted(w.glob('descent-pass-*.json'))]
sources=[*paths,base,w/'open.tsv',w/'rescue.tsv',w/'entries.tsv',w/'targeted.tsv',w/'follow.tsv',*extra]
old=set(gzip.decompress(Path('certificates/round22_ak3_search_forward.tsv.gz').read_bytes()).splitlines(keepends=True))
combined=tally(sources,old)
independent_hist=json.loads(subprocess.check_output([w/'merge-check',*sources]))
assert {int(k):v for k,v in independent_hist.items()}==combined['energy']
with subprocess.Popen(['sort','--parallel=1','--batch-size=512','-mu',*sources],env=dict(os.environ,LC_ALL='C'),stdout=subprocess.PIPE) as merge:
    primitive=json.loads(subprocess.check_output([w/'primitive'],stdin=merge.stdout))
    assert merge.wait()==0 and sum(primitive.values())==combined['distinct'] and '1' not in primitive
# Independently verify each reported length gap and shared signed cyclic row.
ref={}
exec(Path('experiments/round22_ak3_search_audit.py').read_text().split('w=Path(sys.argv[1])')[0],ref)
hamming=[]
for gap,length,forward,reverse,u in rank:
    f=tuple(map(ref['cyclic_key'],ref['frame'](tuple(forward.split()))))
    assert len(u)==length and u in f
    assert any(u in v and abs(len(f[1-f.index(u)])-len(v[1-v.index(u)]))==gap
               for v in ref['orbit'](ref['frame'](tuple(reverse.split()))))
    v=f[1-f.index(u)]
    choices=[]
    for pair in ref['orbit'](ref['frame'](tuple(reverse.split()))):
        if u not in pair:continue
        other=pair[1-pair.index(u)]
        if len(v)!=len(other):continue
        for t in (other,ref['inverse'](other)):
            choices.extend(sum(i!=j for i,j in zip(v,t[k:]+t[:k])) for k in range(len(t)))
    hamming.append(dict(length=len(v),mismatches=min(choices) if choices else None))
neighbors=[read(f'neighbor-{i}.json') for i in range(64)]
open_neighbors=[read(f'neighbor-open-{i}.json') for i in range(64)]
subgroups=[read(f'subgroup-{i}.json') for i in range(8)]
two={p.stem:json.loads(p.read_text()) for p in sorted(w.glob('two-*.json'))}
suffix={p.stem:json.loads(p.read_text()) for p in sorted(w.glob('suffix-*.json'))}
near=read('near-decisions.json')
for _,_,a,b,_ in rank:assert a+' / '+b in near['pairs']
wide={p.stem:json.loads(p.read_text()) for p in sorted(w.glob('wide-*.json'))}
counter_joins={p.stem:json.loads(p.read_text()) for p in sorted(w.glob('counter-join-*.json'))}
last={p.stem:json.loads(p.read_text()) for p in w.glob('last-*.json') if p.stem!='last-bench'}
assert all(last[f'last-group-{i}']['longest']['rows']==g['frame']['rows'] for i,g in enumerate(groups))
assert all('last-'+p.stem.replace('.sorted','') in last for p in sources)
expanded_step={p.stem:json.loads(p.read_text()) for p in w.glob('expanded-step-*.json')}
assert set(expanded_step)=={'expanded-step-control',*(f'expanded-step-{i}' for i in range(16))}
assert set(counter_joins)=={f'counter-join-{i}' for i in range(128)}
assert len(wide)==21 and len(two)==49 and len(suffix)==1114
assert len(descent)==16 and follow['counts']['roots']==3*10315
assert all(x['hits']==0 and x['reverse']==2066830 for k,x in expanded_step.items() if k!='expanded-step-control')
assert sum(x['reverse'] for x in counter_joins.values())+149481==2066830
four_budget=read('four-budget.json')
for val in four_budget['pairs'].values():
    if 'survivor_markings' in val:continue
    markings=sorted({tuple(row[3]) for row in val['survivors']})
    val['survivor_markings']=markings
    val['survivors']=[[slot,mode,sign,markings.index(tuple(end)),status]
                      for slot,mode,sign,end,status in val['survivors']]
assert read('signed-six-receipt.json')['labels']==read('signed-six-replay.json')['verified']==10315
res=dict(four_refine=read('four-refine.json'),rescue_rim=read('rescue-suffix.json'),rescue_refine=read('rescue-refine.json'),follow=follow,signed_six=read('signed-six-receipt.json'),signed_six_replay=read('signed-six-replay.json'),four_budget=four_budget,independent_beam=read('beam-independent.json'),subword_controls=read('subword-controls.json'),last_products=last,expanded_one_product=expanded_step,reverse_archive=tally([w/'known.tsv']),new_reverse_walk=tally([w/'r0.tsv']),deep_union=tally(extra),targeted=targeted,closest_hamming=hamming,entry_report=read('entry-report.json'),counter_audit=read('counter-audit.json'),counter_subgroups=counter_joins,three_budget=read('three-budget.json'),rescue=rescue,bulk_scans=bulk,counterbeam=read('counter.json'),expanded_reverse=tally([w/'counter-union.tsv']),wide_subgroups=wide,two_products=two,two_product_suffix=suffix,near=near,primitive_length=primitive,descent=descent,descent_controls=read('descent-controls.json'),open_neighbors=open_neighbors,beam_controls=read('beam-controls.json'),full_passes=full,partial_passes=partial,beam=beam,combined=combined,reverse=tally([w/'rplus.tsv']),coverage=counts,
    closest=rank,groups=groups,archive=read('archive.json'),calibration=[read('cal1'),read('cal2')],subset=read('slice.json'),
    subset_subgroups=read('subgroups.json'),subgroup_shards=subgroups,corridor=corr,all_open=opened,neighbors=neighbors,neighbor_control=read('neighbor-control.json'),reverse_batches=read('reverse.json'))
if (w/'rescue-individual.json').is_file():res['rescue_individual']=read('rescue-individual.json')
(w/'receipt.json').write_text(json.dumps(res,indent=1)+'\n')
