"""Build the track census and file digests from the individually reproducible records."""
from collections import Counter,defaultdict
from hashlib import sha256
import json
from pathlib import Path
from round23_ac_disproof_signs import canonical

REPO=Path(__file__).resolve().parents[1]
PREFIX='round23_ac_disproof_'
RESULTS=REPO/'results'


def read(name):
    return json.loads((RESULTS/f'{PREFIX}{name}.json').read_text())


def histogram(values):
    return dict(sorted(Counter(map(str,values)).items()))


def masks(name):
    raw=read(name);bits=raw['gap_masks']
    tables=defaultdict(Counter)
    for codes in raw['first_excluding_depth'].values():
        assert len(codes)==len(bits)
        for gap,depth in zip(bits,codes):
            tables[gap.count('1')][depth]+=1
    return {n:dict(sorted(c.items())) for n,c in sorted(tables.items())}


def flat(raw):
    classes={}
    for word,value in raw.items():
        k=canonical(word)
        assert classes.setdefault(k,value)==value
    return {'signed_words':histogram(raw.values()),'sign_classes':histogram(classes.values())}


def main():
    records={p.stem.removeprefix(PREFIX):p for p in sorted(RESULTS.glob(PREFIX+'*.json'))
             if p.stem!=PREFIX+'incidence'}
    files=[RESULTS/'round22_ac_disproof_incidence.json',*records.values(),
           *sorted((REPO/'certificates').glob(PREFIX+'*'))]
    stages=read('six')['first_excluding_depth'];reasons=read('six_stages')
    by_depth=defaultdict(Counter)
    for w,r in reasons.items():by_depth[stages[w][-1]][r]+=1
    out={
        'source':['xxxYYYY','xyxYXY'],
        'repository_base':'53e94ce71ec8e924ad4c428ed37e3329f7ff7beb',
        'target':'any free basis of the fixed ambient free group on x,y',
        'ordinary_AC_triviality_resolved':False,
        'minimum_necessary_single_generator_conjugations':9,
        'minimum_necessary_conjugations_on_each_axis':2,
        'minimum_before_subgroup_contains_one_ambient_primitive':7,
        'minimum_before_simultaneous_unimodular_primitive_slopes':8,
        'minimum_before_final_single_axis_run':5,
        'nine_products_before_fourth_conjugation_at_least':3,
        'nine_axis_change_generating_pair_width_at_least':19,
        'six_by_permitted_gaps':masks('six'),
        'six_unrestricted_failure_reasons':dict(by_depth),
        'seven_by_permitted_gaps':masks('seven'),
        'seven_mod4':histogram(row[2] for row in read('seven_refined')),
        'classifications':{},
        'sha256':{str(p.relative_to(REPO)):sha256(p.read_bytes()).hexdigest() for p in files}
    }
    for name in records:
        raw=read(name)
        if (isinstance(raw,dict) and raw and all(set(w)<=set('xXyY') for w in raw)
            and all(isinstance(v,(int,str)) for v in raw.values())):
            out['classifications'][name]=flat(raw)
    n9=read('nine');survivors={s for s,v in n9.items() if v=='+'}
    checks={}
    for name in ('nine_mod4','nine_placement','nine_placed_mod4','nine_central','nine_central3','nine_four'):
        if name not in records:continue
        checks[name]=read(name)
        survivors-=set(s for s,v in checks[name].items() if v=='excluded')
    survivors={s for s in survivors if min(s.lower().count(t) for t in 'xy')>=2}
    # An axis-tail key appends the positive name of the final homogeneous axis.
    tail_rejections=defaultdict(set)
    for name in records:
        if name.startswith('tail') and name[4:5].isdigit():
            n=int(name[4])
            for case,v in read(name).items():
                if v!='+':tail_rejections[n].add(case)
    for s in tuple(survivors):
        if any(len(set(s[n:].lower()))==1 and s[:n]+s[-1].lower() in cases
               for n,cases in tail_rejections.items() if n<len(s)):
            survivors.discard(s)
    gaps={n:masks(f'nine_gaps{n}') for n in range(3,7) if f'nine_gaps{n}' in records}
    out['nine_restricted_masks_on_full_three_mod4_positive_domain']=gaps
    out['nine_distinct_internal_product_gaps_at_least']=max((n+1 for n,row in gaps.items() if '+' not in row[n]),default=1)
    reps=Counter(canonical(w) for w in survivors)
    out['nine_remaining_after_unconditional_checks']={
        'applied_restrictions':['full binary','at least two conjugations on each axis','terminal homogeneous suffix tests',*checks],
        'signed_words':len(survivors),'class_signed_multiplicities':dict(sorted(reps.items())),
        'per_filter_on_remaining':{k:histogram(v.get(s,'unexamined') for s in survivors) for k,v in checks.items()},
        'interpretation':'survival of necessary tests only. Product and length assumptions are excluded from this intersection.'}
    # Intertwining a sign reversal with common conjugation changes the receiver
    # of that transport only. It preserves the timing of every Nielsen move.
    six_mask_record=next((n for n in ('nine_gaps6','nine_gaps6_checked') if n in records),None)
    if six_mask_record:
        rec=read(six_mask_record)
        masks6=set(rec['gap_masks'])
        assert len(masks6)==21 and all(m.count('1')==6 and m.endswith('1') for m in masks6)
        by_class={k:masks6.copy() for k in reps}
        for word,codes in rec['first_excluding_depth'].items():
            k=canonical(word)
            if k in reps:
                by_class[k].intersection_update(m for m,v in zip(rec['gap_masks'],codes) if v=='+')
        threshold=defaultdict(int)
        for k,ms in by_class.items():
            for m in ms:threshold[m]+=reps[k]
        surviving={k:sorted(ms) for k,ms in by_class.items() if ms}
        out['nine_exactly_six_occupied_gaps']={
            'signed_words_checked_by_raw_mask_test':len(rec['first_excluding_depth']),
            'domain_complete':six_mask_record=='nine_gaps6',
            'surviving_sign_classes_with_masks':dict(sorted(surviving.items())),
            'surviving_signed_words':sum(reps[k] for k in surviving),
            'surviving_signed_schedule_mask_pairs':sum(threshold.values()),
            'surviving_signed_schedule_counts_by_mask':dict(sorted(threshold.items())),
            'interpretation':'Intersect full-schedule necessary tests with every available binary mask restriction in a sign class. Unexamined words impose no mask restriction.'}
        if not surviving:out['nine_distinct_internal_product_gaps_at_least']=7
        six_words=[w for w in survivors if canonical(w) in surviving]
        before_first=read('nine_initial1')
        if all(before_first[w]=='>0' for w in six_words):
            out['nine_minimum_necessary_row_products']=7
        else:out['nine_minimum_necessary_row_products']=6
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=='__main__':main()
