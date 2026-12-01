"""Five-step three-row comparison after the strict shortening filter."""
import json,sys
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product
from round12_stable_disproof_four_active import ball,elimination
from round11_stable_disproof_symbolic4 import ordinary,inverse,reduce
from round12_stable_disproof_symbolic6 import cyclic_relation,rewrites,substitute_removed

def main():
    raw=json.load(open(sys.argv[1]))
    reached=ball(("a","b","c"),4)
    @lru_cache(None)
    def near(rows):
        return rows in reached or any(tuple(sorted(v)) in reached for v in ordinary(rows))
    residual=defaultdict(set)
    counts=Counter()
    for removed,donor,rows in raw["remaining"]:
        rows=tuple(rows)
        rel=cyclic_relation(removed+inverse(donor))
        if near(rows) or near(substitute_removed(removed,donor,rows)):
            counts["one_backward_edge"]+=1
        elif rel and any(near(tuple(sorted(p))) for p in product(*(rewrites(w,rel) for w in rows))):
            counts["rewrite_then_edge"]+=1
        else:
            residual[rel].add((removed,donor,rows))
    print(json.dumps(dict(strict=raw["counts"],radius=raw["radius"],cases=raw["cases"],normalized=counts,
                          residual={r:sorted(v) for r,v in sorted(residual.items())}),indent=1))
if __name__=="__main__":
    main()
