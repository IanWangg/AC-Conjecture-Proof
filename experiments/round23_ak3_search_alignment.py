"""Literal cyclic Hamming alignments for the published closest representatives."""
import json,sys
from pathlib import Path
ref={}
exec(Path('experiments/round22_ak3_search_audit.py').read_text().split('w=Path(sys.argv[1])')[0],ref)
j=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'results/round23_ak3_search_coverage.json'))
result=[]
for row,expected in zip(j['closest'],j['closest_hamming']):
    gap,length,forward,reverse,common=row
    f=[ref['cyclic_key'](v) for v in ref['frame'](forward.split())]
    complement=f[1-f.index(common)]
    choices=[]
    for marked in ref['orbit'](ref['frame'](reverse.split())):
        if common not in marked:continue
        other=marked[1-marked.index(common)]
        if len(other)!=len(complement):continue
        for oriented in (other,ref['inverse'](other)):
            doubled=oriented*2
            for cut in range(len(other)):
                s=doubled[cut:cut+len(other)]
                mismatch=[i for i,(a,b) in enumerate(zip(complement,s)) if a!=b]
                choices.append((len(mismatch),s,mismatch))
    distance,aligned,positions=min(choices)
    assert gap==0 and length==len(common) and distance==expected['mismatches'] and len(aligned)==expected['length']
    result.append(dict(forward=forward,reverse=reverse,common=common,forward_complement=complement,
        reverse_complement=aligned,zero_based_mismatch_positions=positions))
print(json.dumps(result,indent=2))
