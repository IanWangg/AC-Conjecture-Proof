"""Specialize unresolved inner-block templates to a short collar from an outer birth."""
from itertools import permutations
from collections import Counter
import json,sys
from round11_stable_disproof_symbolic4 import ordinary,inverse,reduce
from round12_stable_disproof_symbolic6 import cyclic_relation

def main():
    n=int(sys.argv[2])
    states={tuple(sorted(('a','b',d))) for d in ('a','A')}
    for _ in range(n):
        states={tuple(sorted(v)) for p in states for v in ordinary(p) if '' not in v}
    templates=[l.split() for l in open(sys.argv[1])]
    cases=set()
    for state in states:
        for p in set(permutations(state)):
            table=str.maketrans(dict(zip('abcABC',(*p,*map(inverse,p)))))
            def sub(w):return reduce(w.translate(table))
            for r,u,v,*rows in templates:
                rel=cyclic_relation(sub(r))
                if any((rel.count(c)-rel.count(c.upper()))%16 for c in 'ab'):continue
                target=tuple(sorted(map(sub,rows)))
                if '' not in target:cases.add((rel or '-',*target))
    for item in sorted(cases):print(*item)
if __name__=='__main__':main()
