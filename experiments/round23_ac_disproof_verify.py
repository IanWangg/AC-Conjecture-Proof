"""Independent check from Schreier generators, dense maps and receiver subsets."""
import argparse
from functools import lru_cache
from itertools import permutations,product
import json
from multiprocessing import Pool
from pathlib import Path

from round22_ac_disproof_support.verify import step, loop_stage, fold, pm, START


@lru_cache(1024)
def pairs(block):
    out=set()
    for choices in product((False,True),repeat=len(block)):
        p=tuple(pm.reduce(''.join(c for c,b in zip(block,choices) if b==i)[::-1]) for i in (False,True))
        if sum(map(len,p))==len(block):
            out.add(tuple(sorted(p)))
    return sorted(out)


@lru_cache(8192)
def visit(k,blocks,d):
    if d and not visit(k,blocks,0):
        return False
    if len(blocks)==1 and loop_stage(k)!=2:
        return False
    for pair in pairs(blocks[0]):
        for lines in permutations(range(1,4),2) if d else [(0,0)]:
            g=step(k,pair,lines)
            if (g==(0,0,0,0) if len(blocks)==1 else visit(g,blocks[1:],max(d-1,0))):
                return True
    return False


def check(chunk):
    for s,row in chunk:
        masks=[''.join(p) for p in product('01',repeat=len(s)-1)]
        assert set(row)==set(masks)
        for m in masks:
            cuts=[0]+[i for i,c in enumerate(m,1) if c=='1']+[len(s)]
            blocks=tuple(s[a:b] for a,b in zip(cuts,cuts[1:]))
            result=next((d for d in range(len(blocks)+1) if not visit(fold(START),blocks,d)),'+')
            assert result==row[m],(s,m,result,row[m])
    return len(chunk)


def audit_prefix(args):
    prefix,items,directory=args
    if directory and (directory/prefix).exists():
        return len(items)
    count=check(items)
    if directory:
        (directory/prefix).write_text(str(count))
    return count


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('receipt',type=Path)
    parser.add_argument('--workers',type=int,default=26)
    parser.add_argument('--work',type=Path,help='optional checkpoint directory, keyed by receipt digest')
    args=parser.parse_args()
    assert visit(fold(('xxyyX','y')),tuple('xyXyX'),5)
    rows=json.loads(args.receipt.read_text())
    if 'gap_masks' in rows:
        mask_order=rows['gap_masks']
        n=len(next(iter(rows['first_excluding_depth'])))
        assert mask_order==[''.join(b) for b in product('01',repeat=n-1)]
        assert all(len(codes)==len(mask_order) for codes in rows['first_excluding_depth'].values())
        rows={s:{mask_order[i]:(int(c) if c!='+' else '+') for i,c in enumerate(codes)}
              for s,codes in rows['first_excluding_depth'].items()}
    n=len(next(iter(rows)))
    assert set(rows)=={''.join(p) for p in product('xXyY',repeat=n)}
    items=sorted(rows.items())
    directory=None
    if args.work:
        from hashlib import sha256
        directory=args.work / ('check-'+sha256(args.receipt.read_bytes()).hexdigest())
        directory.mkdir(parents=True,exist_ok=True)
    jobs=[(items[i][0][:-3],items[i:i+64],directory) for i in range(0,len(items),64)]
    with Pool(args.workers,maxtasksperchild=1) as pool:
        print(sum(pool.imap_unordered(audit_prefix,jobs)))
