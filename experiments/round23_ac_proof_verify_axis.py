"""Direct enumeration of gap residues and independently computed resultants."""

from functools import lru_cache
from itertools import product
import json
import sympy as sp


def main():
    z = sp.Symbol("z")
    rows = []
    for q in (5, 7):
        geom = sum(z**i for i in range(q))

        @lru_cache(None)
        def unit(profile):
            poly = sum(n * z**i for i, n in enumerate(profile))
            return abs(sp.resultant(poly, geom, z)) == 1

        hits = 0
        profiles = set()
        for gaps in product(range(q), repeat=5):
            levels = [1] + [0] * (q - 1)
            h = 0
            for x in gaps:
                h = (h + x) % q
                levels[h] += 1
            if unit(tuple(levels)):
                hits += 1
                profiles.add(tuple(levels))
        rows.append(
            dict(
                extremes=6,
                opposite_magnitude=q,
                assignments=q**5,
                units=hits,
                profiles=len(profiles),
            )
        )
    return rows


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
