"""Prove singleton quotient images of the regular languages reaching a state."""

import json, subprocess, sys
from collections import defaultdict
from functools import lru_cache

LETTERS = "abAB"


def mul(x, y, order):
    z = list(x)
    for typ, k in y:
        if z and z[-1][0] == typ:
            k += z.pop()[1]
        if typ:
            k %= order
        if k:
            z.append((typ, k))
    return tuple(z)


def singleton(arcs, goal, order):
    rev = [[] for _ in arcs]
    for i, row in enumerate(arcs):
        for j, *_ in row:
            rev[j].append(i)
    needed = {goal}
    stack = [goal]
    for j in stack:
        for i in rev[j]:
            if i not in needed:
                stack.append(i)
                needed.add(i)
    assert 0 in needed
    q = [0]
    value = {0: ()}
    for i in q:
        for j, _, _, t in arcs[i]:
            if j not in needed:
                continue
            z = mul(value[i], ((t % 2, 1 if t < 2 else -1),), order)
            if j in value:
                assert value[j] == z
            else:
                q.append(j)
                value[j] = z
    return value[goal]


def main(exe):
    rows = []
    for s, r, o in [
        ("++-+", 41, 1),
        ("++-+", 181, 1),
        ("+-++", 146, 0),
        ("+-++", 41, 1),
        ("+-++", 181, 1),
    ]:
        doc = json.loads(subprocess.check_output([exe, s, "6", str(r), str(o), "3"]))
        stem = lru_cache(None)(lambda i: singleton(doc["stem"], i, 6))
        core = lru_cache(None)(lambda j: singleton(doc["core"], j, 6))
        result = set()
        for i, j, C, *_ in doc["pairs"]:
            v = stem(i)
            w = list(mul(mul(v, core(j), 6), tuple((k, -n) for k, n in reversed(v)), 6))
            if w and not w[0][0]:
                w.pop(0)
            if w and not w[-1][0]:
                w.pop()
            result.add((C, tuple(w)))
        rows.append(
            dict(
                signs=s,
                residue=r,
                orientation=o,
                action_pairs=len(doc["pairs"]),
                projected=sorted(result),
            )
        )
    return rows


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1]), indent=2))
