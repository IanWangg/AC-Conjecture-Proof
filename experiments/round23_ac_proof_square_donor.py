"""Finish the square-projection cases with explicit B markings and ring characters."""

from itertools import product
import json
from pathlib import Path
from round23_ac_proof_residual import system, separator

MARKS = [
    [(2, 5, 0, 1, 3, 6, 7, 4), (0, 1, 3, 4, 2, 6, 7, 5)],
    [
        (4, 0, 1, 10, 2, 3, 14, 6, 5, 7, 15, 8, 13, 9, 11, 12),
        (0, 10, 2, 1, 6, 12, 3, 4, 5, 11, 7, 13, 8, 9, 15, 14),
    ],
]


def cycles(p):
    points = set(range(len(p)))
    out = []
    while points:
        i = min(points)
        n = 0
        while i in points:
            points.remove(i)
            n += 1
            i = p[i]
        out.append(n)
    return sorted(out)


def calc(x, y):
    ident = tuple(range(len(x)))

    def mul(a, b):
        return tuple(a[j] for j in b)

    def powr(a, k):
        if k < 0:
            return powr(tuple(a.index(i) for i in ident), -k)
        out = ident
        for _ in range(k):
            out = mul(out, a)
        return out

    def word(w):
        out = ident
        for t in w:
            out = mul(out, powr(x if t.lower() == "x" else y, 1 if t.islower() else -1))
        return out

    A = word("XXYYxyyyxYY")
    assert word("XXYxyXyxYY") == ident and powr(y, 6) == ident
    a, b, c = word("XXyxx"), word("Xyx"), y
    rows = []
    for o, E, p in product(range(2), (2, 4), range(6)):
        h = (
            mul(powr(a, 2), mul(powr(b, p - E), mul(c, powr(b, -p))))
            if o == 0
            else mul(powr(b, p), mul(powr(a, -1), mul(powr(b, E - p), powr(c, -2))))
        )
        if cycles(A) != cycles(h):
            rows.append(dict(orientation=o, E=E, p=p, cycles=cycles(h)))
    return dict(x=x, y=y, A=cycles(A), excluded=rows)


def main():
    donors = [calc(*m) for m in MARKS]
    full = set(product(range(2), (2, 4), range(6)))
    for m in donors:
        for r in m["excluded"]:
            full.discard((r["orientation"], r["E"], r["p"]))
    ring = []
    for o, E, p in sorted(full):
        assert (o, E, p) == (1, 4, 3)
        a, b = system(p, E, o)
        ring.append(dict(orientation=o, E=E, p=p, **separator(a, b, 3, 2)))
    return dict(donors=donors, ring=ring)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
