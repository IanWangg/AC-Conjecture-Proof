"""Apply the common-tail last-basis test and cyclic slope covers to survivors."""
import argparse
import json
from round23_ac_disproof_codec import unpack
from multiprocessing import Pool
from pathlib import Path

from primitive_map_pairs import fold
from round23_ac_disproof_census import SOURCE, blocks_of
from round23_ac_disproof_last_basis import exact_last
from round23_ac_disproof_voltage import refined


def classify(item):
    s,mask=item
    blocks=tuple(blocks_of(s,mask))
    for modulus in (4,3):
        for depth in range(1,len(blocks)+1):
            profile=(modulus,)*depth+(2,)*(len(blocks)-depth)
            if not refined(SOURCE,blocks,profile):
                return (s,mask,f'mod{modulus}_prefix{depth}')
    return (s,mask,'passes' if exact_last(SOURCE,blocks) else 'common_tail')


def group(job):
    rows,directory=job
    output=[]
    for s,m in rows:
        path=directory/(s+'_'+m+'.json') if directory else None
        if path and path.exists():
            result=json.loads(path.read_text())
        else:
            result=classify((s,m))
            if path:
                tmp=path.with_suffix('.tmp')
                tmp.write_text(json.dumps(result))
                tmp.replace(path)
        output.append(result)
    return output


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('receipt',type=Path)
    parser.add_argument('--workers',type=int,default=26)
    parser.add_argument('--work',type=Path)
    opts=parser.parse_args()
    if opts.work: opts.work.mkdir(parents=True,exist_ok=True)
    control=fold(('xxyyX','y'))
    blocks=tuple('xyXyX')
    assert exact_last(control,blocks)
    for m in (3,4):
        assert refined(control,blocks,(m,)*len(blocks))
    rows=unpack(json.loads(opts.receipt.read_text()))
    jobs=[(s,m) for s,v in rows.items() for m,d in v.items() if d=='+']
    with Pool(opts.workers,maxtasksperchild=1) as pool:
        batches=[(jobs[i:i+8],opts.work) for i in range(0,len(jobs),8)]
        result=sorted(row for batch in pool.imap_unordered(group,batches) for row in batch)
    print(json.dumps(result,indent=2))
