"""Meet the two integral Fox derivatives before expanding a wing into x,y."""

import sys, json
from collections import Counter, defaultdict
from itertools import permutations
from round22_ac_proof_middle import a, b, c, B, C, red, inv, comm


def walks(limit):
    def rec(w, i, j, da, db):
        if i + j == 0:
            yield w, da, db
        if len(w) == limit or len(w) + abs(i + j) > limit:
            return
        for t in "abAB":
            if w.endswith(t.swapcase()):
                continue
            dx = int(t == "a") - int(t == "A")
            dy = int(t == "b") - int(t == "B")
            h = da if dx else db
            k = i + min(dx, 0), j + min(dy, 0)
            h[k] += dx + dy
            yield from rec(w + t, i + dx, j + dy, da, db)
            h[k] -= dx + dy

    yield from rec("", 0, 0, Counter(), Counter())


def key(d):
    return tuple(sorted((i, j, v) for (i, j), v in d.items() if v))


def expand(w, p, q):
    m = {"a": p, "b": q, "A": inv(p), "B": inv(q)}
    return red("".join(m[t] for t in w))


class Mark:
    def __init__(self, x, y):
        ps = list(permutations(range(len(x))))
        ids = {p: i for i, p in enumerate(ps)}
        self.m = m = [[ids[tuple(p[i] for i in q)] for q in ps] for p in ps]
        self.iv = [r.index(0) for r in m]
        k, l = ids[tuple(x)], ids[tuple(y)]
        self.val = dict(x=k, y=l, X=self.iv[k], Y=self.iv[l])
        self.b, self.B, self.C = map(self.ev, (b, B, C))

    def ev(self, w):
        v = 0
        for t in w:
            v = self.m[v][self.val[t]]
        return v

    def orbit(self, l, r):
        m, iv = self.m, self.iv
        gens = []
        p = l, r
        while p not in gens:
            gens.append(p)
            p = tuple(m[iv[self.b]][m[z][self.b]] for z in p)
        seen = {self.C}
        stack = [self.C]
        for z in stack:
            if z == self.B:
                return True
            for u, v in gens:
                t = m[u][m[z][iv[v]]]
                if t not in seen:
                    seen.add(t)
                    stack.append(t)
        return False


def search(n):
    right = defaultdict(list)
    for y, _, db in walks(n):
        right[key({(i, j - 1): v for (i, j), v in db.items()})].append(y)
    m = Mark((0, 1, 3, 2), (1, 2, 0, 3))
    f = Mark((0, 1, 3, 4, 2), (2, 3, 1, 0, 4))
    counts = Counter()
    survivors = []
    for x, da, _ in walks(n):
        for s in (1, -1):
            d = Counter({k: -v for k, v in da.items()})
            d[-2, 0] += s
            for y in right.get(key(d), []):
                counts["fox"] += 1
                X, Z = expand(x, a, b), expand(y, b, c)
                l, r = [comm(w, b) for w in (X, Z)]
                if m.m[m.ev(l)][m.C] != m.m[m.B][m.ev(r)]:
                    continue
                counts["four"] += 1
                if f.orbit(f.ev(l), f.ev(r)):
                    survivors.append([s, x, y])
    return dict(limit=n, counts=counts, survivors=survivors)


if __name__ == "__main__":
    print(json.dumps(search(int(sys.argv[1]))))
