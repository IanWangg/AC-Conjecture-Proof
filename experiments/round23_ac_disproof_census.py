"""Checkpoint the exact necessary-test census by signed prefix."""
import argparse
from functools import lru_cache
from itertools import permutations, product
import json
from multiprocessing import Pool
from pathlib import Path

from round23_ac_disproof_codec import pack
from round22_ac_disproof_support import graphs
from round21_ac_disproof_five_conjugations import blocks_of, transports
from round19_ac_disproof_four_conjugations import SOURCE

ALPHABET = 'xXyY'
LINES = list(permutations((1, 2, 3), 2))
join = lru_cache(4096)(graphs.join)


@lru_cache(4096)
def passes(k, blocks, depth):
    # An unsplit suffix contains every refinement of that suffix.
    if depth and not passes(k, blocks, 0):
        return False
    last = len(blocks) == 1
    if last and not (graphs.parities(k) and graphs.joint(k)):
        return False
    for pair, _ in transports(blocks[0]):
        if pair[0] > pair[1]:
            continue
        for lines in LINES if depth else [(0, 0)]:
            core = join(k, pair, lines)
            if last:
                if core == graphs.ROSE:
                    return True
            elif passes(core, blocks[1:], max(0, depth-1)):
                return True
    return False


def controls():
    for d in range(7):
        assert passes(graphs.ROSE, tuple('xyxyxy'), d)
    # Last transport splits the stationary and moving row too.
    from primitive_map_pairs import fold
    assert passes(fold(('xxyyX','y')), tuple('xyXyX'), 5)


def shard(args):
    prefix, n, directory, depth = args
    checkpoint = directory / (prefix + '.json')
    if checkpoint.exists():
        return json.loads(checkpoint.read_text())
    rows = {}
    masks = sorted((''.join(p) for p in product('01',repeat=n-1)),key=lambda m:(-m.count('1'),m))
    for tail in product(ALPHABET,repeat=n-len(prefix)):
        s = prefix + ''.join(tail)
        record = {}
        for mask in masks:
            blocks = tuple(blocks_of(s,mask))
            for d in range(depth+1):
                # Refinement monotonicity across masks only holds at FULL split
                # for actual paths. Report stand-alone test results per mask.
                if not passes(SOURCE,blocks,min(d,len(blocks))):
                    record[mask] = d
                    break
            else:
                record[mask] = '+'
        rows[s] = record
    temp = checkpoint.with_suffix('.tmp')
    temp.write_text(json.dumps(rows,sort_keys=True))
    temp.replace(checkpoint)
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--work',type=Path,required=True)
    parser.add_argument('--workers',type=int,default=26)
    parser.add_argument('--length',type=int,default=6)
    parser.add_argument('--depth',type=int,default=3)
    opts=parser.parse_args()
    controls()
    directory=opts.work / f'n{opts.length}d{opts.depth}'
    directory.mkdir(parents=True,exist_ok=True)
    jobs=[(''.join(p),opts.length,directory,opts.depth) for p in product(ALPHABET,repeat=3)]
    with Pool(opts.workers,maxtasksperchild=1) as pool:
        rows={s:r for chunk in pool.imap_unordered(shard,jobs) for s,r in chunk.items()}
    print(json.dumps(pack(rows),sort_keys=True,separators=(',',':')))
