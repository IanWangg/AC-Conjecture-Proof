"""Formal three-row shortening of four-active five-edge excursions."""
import json
from collections import Counter
from itertools import product
from round12_stable_disproof_four_active import ball, terminal_cases
from round12_stable_disproof_symbolic6 import cyclic_relation, substitute_removed, inverse, rewrites

def main():
    reached = ball(("a", "b", "c"), 4)
    cases = terminal_cases(5)
    counts = Counter()
    remaining = []
    for removed, donor, rows in sorted(cases):
        if rows in reached:
            counts["literal"] += 1
            continue
        if substitute_removed(removed, donor, rows) in reached:
            counts["last_equality"] += 1
            continue
        relation = cyclic_relation(removed + inverse(donor))
        if relation and any(tuple(sorted(target)) in reached for target in
                            product(*(rewrites(row, relation) for row in rows))):
            counts["rewrite"] += 1
        else:
            remaining.append((removed, donor, rows))
    print(json.dumps(dict(radius=len(reached), cases=len(cases), counts=counts,
                          remaining=remaining), indent=1))

if __name__ == "__main__":
    main()
