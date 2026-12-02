"""Check the parity of b flow at each a residue on accepting regular paths."""

from collections import deque
from functools import lru_cache
import json, subprocess, sys


def image_function(graph, n):
    rev = [[] for row in graph]
    for i, row in enumerate(graph):
        for j, *_ in row:
            rev[j].append(i)

    @lru_cache(None)
    def values(target):
        ok = {target}
        queue = [target]
        for j in queue:
            for i in rev[j]:
                if i not in ok:
                    ok.add(i)
                    queue.append(i)
        q = deque([(0, 0, 0)])
        seen = set(q)
        result = set()
        while q:
            i, r, v = q.popleft()
            if i == target:
                result.add((r, v))
            for j, _, _, t in graph[i]:
                if j not in ok:
                    continue
                sig = (j, (r + (t == 0) - (t == 2)) % n, v ^ (1 << r if t % 2 else 0))
                if sig not in seen:
                    seen.add(sig)
                    q.append(sig)
        return result

    return values


def check(exe, signs, period, res, o, m=3, custom=None):
    A = 2 * signs.count("+") - len(signs)
    n = 4 if A in (0, 8) else abs(A)
    assert n in (2, 3, 4, 6) and A % 2 == 0
    doc = json.loads(
        subprocess.check_output(
            [exe, signs, str(period), str(res), str(o), str(m)]
            + ([custom] if custom else [])
        )
    )
    sv = image_function(doc["stem"], n)
    dv = image_function(doc["core"], n)
    allbits = (1 << n) - 1
    target = {((allbits if (A // n) % 2 else 0) ^ (1 << i)) for i in range(n)}

    def shift(mask, r):
        return ((mask << r) | (mask >> (n - r))) & allbits

    good = set()
    pairs = 0
    for i, j, C, *_ in doc["pairs"]:
        if any(
            (x ^ shift(x, s) ^ shift(y, r)) in target
            for r, x in sv(i)
            for s, y in dv(j)
        ):
            good.add(C)
            pairs += 1
    return dict(
        signs=signs,
        residue=res,
        orientation=o,
        initial_pairs=len(doc["pairs"]),
        passing_pairs=pairs,
        charges=sorted(good),
    )


if __name__ == "__main__":
    print(
        json.dumps(check(sys.argv[1], sys.argv[2], *map(int, sys.argv[3:])), indent=2)
    )
