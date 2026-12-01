"""Build small backwards five-product fixtures and independently replay their ledgers."""
from itertools import product
import json
import random
from io import BytesIO
from round21_ak3_four_products_verify import (StrictPath, replay, primitive_cyclic_word, cyclic,
    cyclic_peak, receivers, signed_expansion, census)

MODES = ["A" + "".join(t) for t in product("AB", repeat=3) if t != ("A",)*3]

def short_abelian_orbits():
    def key(rows):
        return tuple(sorted(min((x,y),(-x,-y)) for x,y in rows))
    front={key([(1,0),(0,1)])};seen=set(front)
    for _ in range(4):
        front={key([(a+s*c,b+s*d),(c,d)]) for pair in front for (a,b),(c,d) in (pair,pair[::-1])
               for s in (-1,1)}-seen
        seen.update(front)
    return key,seen

def fixture(mode,min_standard=False):
    rng = random.Random(mode)
    best = None
    key,short=short_abelian_orbits()
    for _ in range(2500 if min_standard else 1500):
        signs = rng.choices([-1,1], k=5)
        tails = rng.choices(["","x","X","y","Y","xy","XY","yx","YX"], k=5)
        operations = list(zip(receivers(mode,0), signs, tails))
        back = StrictPath(["x","y"])
        for i,s,g in reversed(operations):
            back.factor(i,1-i,-s,g)
        source = tuple(back.rows)
        if min_standard:
            from round21_ak3_four_products_verify import exponents
            if key(list(map(exponents,source))) in short:continue
        if any(primitive_cyclic_word(cyclic(w)) for w in source):
            continue
        score = sum(map(len,source))
        if best is None or score < best[0]:
            best = (score,source,operations)
    _,source,operations = best
    path = StrictPath(source,BytesIO())
    for i,s,g in operations:
        path.factor(i,1-i,s,g)
    assert path.rows == ["x","y"] and path.counts["multiply"] == 5
    proof = dict(format="ordinary-ac-elementary-v1",start=list(source),target=path.rows,
                 moves=list(map(json.loads,path.sink.getvalue().splitlines()[1:])))
    return dict(operations=operations,certificate=proof,replay=replay(proof),peak=cyclic_peak(proof))

if __name__ == "__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--minimum-to-standard',action='store_true')
    args=parser.parse_args()
    print(json.dumps({mode:fixture(mode,args.minimum_to_standard) for mode in MODES},indent=1))
