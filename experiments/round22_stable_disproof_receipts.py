"""Assemble completeness receipts from checkpointed computations; fail closed on missing comparisons."""
import argparse,hashlib,json,re
from collections import Counter
from pathlib import Path
from round22_stable_disproof_words import words

def read(p):return json.loads(p.read_text())
def write(name,value):
    Path('results/round22_stable_disproof_'+name+'.json').write_text(json.dumps(value,indent=2)+'\n')
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        while b:=f.read(1<<20):h.update(b)
    return h.hexdigest()
def timing(path):
    s=path.read_text();guard=re.findall(r'sampled peak RSS (\d+) KiB',s)
    t=re.search(r'(?m)^(\d+\.\d+) (\d+)$',s)
    if not t or not guard:raise ValueError(path)
    return dict(seconds=float(t[1]),guard_kib=int(guard[-1]),time_maxrss_kib=int(t[2]))
def baseline(w):
    public=read(Path('results/round21_stable_disproof_nested_blocks.json'))['runs']
    runs=[]
    for old in public:
        d=old['degree'];new=read(w/f'd{d}.json')
        assert all(new[k]==old[k] for k in new)
        log=w/f'd{d}.log';layers={}
        for line in log.read_text().splitlines():
            fields=line.split()
            if fields[0] in ('AK','basis','AK-trimmed','basis-trimmed'):
                layers.setdefault(fields[0],{})[fields[1]]=list(map(int,fields[2:]))
        assert layers==old['layer_counts_by_cut_stage']
        other=read(w/f'indbase{d}.json')
        assert other['degree']==d and other['hits']==new['hits'] and other['words_by_cut']==[100,55,55]
        new.update(timing(log),all_layer_counts_equal=True,independent=dict(other,**timing(w/f'indbase{d}.log')))
        runs.append(new)
    lang=w/'language.json'
    assert lang.read_bytes()==Path('results/round21_stable_disproof_nested_language.json').read_bytes()
    write('reproduction',dict(runs=runs,occupation_census_sha256=digest(lang),occupation_count=read(lang)['exact_occupation_words']))
def two(w):
    census=words();records=[];stats=Counter()
    for h,width in sorted(census.items()):
        primary=read(w/'bridges'/(h+'.json'));audit=read(w/'bridgeaudit'/(h+'.json'))
        assert primary['word']==h and primary['degree']==8 and primary['control']==0
        assert all(primary[k]==audit[k] for k in ('word','split','hits','layers'))
        primary['gap']=primary.get('gap',2);assert primary['gap']==audit.get('gap',2)
        desc=h.strip('2').split('4');collar=[len(desc[0])-1,len(desc[-1])-1]
        covered=width==5 and min(collar)<=1
        records.append(dict(width=width,local_cap=covered,**primary,audit_seconds=audit['seconds'],audit_guard_kib=audit['guard_kib']))
        stats[(width,covered,bool(primary['hits']))]+=1
    summary=[]
    for s in range(5,15):
        rr=[r for r in records if r['width']==s]
        summary.append(dict(width=s,total=len(rr),local=sum(r['local_cap'] for r in rr),nonempty=sum(bool(r['hits']) for r in rr)))
    def observed_span(directory,field):
        ends=[(w/directory/(r['word']+'.json')).stat().st_mtime for r in records]
        return round(max(ends)-min(end-r[field] for end,r in zip(ends,records)),2)
    write('two_padding',dict(degree=8,total=len(records),by_width=summary,
        primary_elapsed_span_seconds=observed_span('bridges','seconds'),
        audit_elapsed_span_seconds=observed_span('bridgeaudit','audit_seconds'),
        primary_job_seconds=sum(r['seconds'] for r in records),audit_job_seconds=sum(r['audit_seconds'] for r in records),
        peak_primary_kib=max(r['guard_kib'] for r in records),peak_audit_kib=max(r['audit_guard_kib'] for r in records),records=records))
def one(w,width):
    # w is a per-width directory with standard stage names, or symlinks in scratch.
    rows=[]
    for sg in (1,-1):
        for op in (1,5,6,7,8,16,17,18,19,23,24,25,26):
            stem=f'{sg}_{op}';audit=read(w/'audit'/(stem+'.json'))
            raw=w/'raw'/(stem+'.log');lift=w/'systems'/(stem+'.log')
            a=list(map(int,re.search(r'(?m)^counts (.*)$',raw.read_text())[1].split()))
            b=list(map(int,re.search(r'(?m)^lifted (\d+) systems (\d+)$',lift.read_text()).groups()))
            rules=w/'rules'/(stem+'.log')
            if rules.exists():
                c=list(map(int,re.search(r'(?m)^rules (.*)$',rules.read_text())[1].split()));rt=timing(rules)
            else:
                pp=[read(p) for p in sorted((w/'rules'/'pieces').glob(stem+'.*.json'))]
                c=[sum(q['counts'][i] for q in pp) for i in range(5)]
                rt=dict(seconds=sum(q['seconds'] for q in pp),guard_kib=max((q['guard_kib'] for q in pp),default=0))
            assert audit['terminals']==a[0] and audit['raw']==a[2]==sum(c)
            assert audit['lifted']==b[0] and audit['systems']==b[1]
            rows.append(dict(sign=sg,first=op,terminal_comparisons=a[0],short_comparisons=a[1],short_residual_templates=a[2],
                             additional_rules=c,marked_comparisons=b[0],systems=b[1],audit=audit,
                             raw_timing=timing(raw),rules_timing=rt,lift_timing=timing(lift)))
    final={}
    for side in ('ak','basis'):
        assert (w/('queries-'+side+'.txt')).read_bytes()==(w/('checkqueries-'+side+'.txt')).read_bytes()
        final[side]={}
        for g in ('free','d10'):
            name=f'out-{side}-{g}'
            record=read(w/(name+'.json'));record.update(timing(w/(name+'.log')));final[side][g]=record
        ind=read(w/('ind-'+side+'.json'))
        assert all(ind[k]==final[side]['free'][k] for k in ('queries','hits','ball_seven'))
        final[side]['independent_free']=dict(ind,**timing(w/('ind-'+side+'.log')))
        final[side]['query_sha256']=digest(w/('queries-'+side+'.txt'))
    totals={key:sum(r[key] for r in rows) for key in ('terminal_comparisons','short_comparisons','short_residual_templates','marked_comparisons','systems')}
    stages=['raw_timing','rules_timing','lift_timing','audit']
    stats={k:dict(job_seconds=round(sum(r[k]['seconds'] for r in rows),3),peak_kib=max(r[k]['guard_kib'] for r in rows)) for k in stages}
    spec=(w/'spec-all.log').read_text()
    labels,values=re.search(r'(?m)^seeds (.*)$',spec)[0].split()[::2],re.search(r'(?m)^seeds (.*)$',spec)[0].split()[1::2]
    write(f'width{width}',dict(width=width,shards=rows,totals=totals,performance=stats,
          systems_sha256=digest(w/'systems-all.txt'),specialization=dict(zip(labels,map(int,values))),
          specialization_timing=timing(w/'spec-all.log'),audit_specialization=read(w/'checkqueries.json'),
          audit_specialization_timing=timing(w/'checkqueries.log'),idle_queries=read(w/'queries.json'),outside=final))
def remaining():
    from itertools import combinations
    def result(s):return read(Path('results/round22_stable_disproof_'+s+'.json'))
    assert result('reproduction')['runs'][1]['hits']==[0,0,0]
    two=result('two_padding')
    assert two['total']==715 and not any(row['nonempty'] for row in two['by_width'])
    for width in (9,10):
        out=result(f'width{width}')['outside']
        assert all(out[side][engine]['hits']==0 for side in ('ak','basis') for engine in ('free','d10','independent_free'))
    n=result('nielsen');assert n['maximum_nielsen']==10 and all(v['survivors']==0 for v in n['levels'])
    eleven=result('nielsen11');minimum=12 if eleven['verified']==eleven['class_survivors'] else 11
    assert result('conjugations')['independent']['survivors']==0
    signs=result('four_schedules')['second']
    schedules=[dict(width=s,idle_before=i,idle_after=18-s-i,word='2'*(1+i)+'3'*(s-1)+'2'*(19-s-i))
               for s in range(11,19) for i in range(19-s)]
    other={''.join('3' if a<=t<b else '2' for t in range(19))
           for a,b in combinations(range(1,19),2) if b-a+1>=11}
    assert {v['word'] for v in schedules}==other and len(schedules)==36
    write('remaining',dict(scope='free stable length 20, normalized single-letter instruction model, literal AK(3) to the unordered positive basis',
        stable_lower_bound=20,ordinary_lower_bound=21,padding_pairs=1,middle_instructions=18,
        allowed_count_pairs=[dict(nielsen=k,original_letter_conjugations=18-k) for k in range(minimum,15)],
        four_conjugation_schedules=signs,degree9_occupation_schedules=schedules,
        status='necessary conditions only; existence of compatible free paths is open'))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('stage',choices=('baseline','two','nine','ten','conjugations','four','remaining'));p.add_argument('work',type=Path)
    args=p.parse_args()
    if args.stage=='remaining':remaining()
    elif args.stage=='baseline':baseline(args.work)
    elif args.stage=='two':two(args.work)
    elif args.stage=='four':
        w=args.work;primary=read(w/'four-schedules.json');audit=read(w/'four-checked.json')
        assert primary['positive_three'] and audit['positive_three']
        assert len(primary['first'])==audit['first'] and len(primary['second'])==audit['second']
        assert set(primary['second'])<=set(primary['first']) and audit['checked']==256
        write('four_schedules',dict(primary,independent=audit,primary_timing=timing(w/'four-schedules.log'),audit_timing=timing(w/'four-checked.log')))
    elif args.stage=='conjugations':
        w=args.work
        proof=read(w/'conjprimary.json');audit=read(w/'conjaudit.json')
        assert audit['survivors']==proof['survivors']==0
        assert audit['characters_checked']==len(proof['characters'])
        write('conjugations',dict(proof=proof,independent=audit,primary_timing=timing(w/'conjprimary.log'),audit_timing=timing(w/'conjaudit.log')))
    else:one(args.work,9 if args.stage=='nine' else 10)
