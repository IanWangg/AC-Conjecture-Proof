"""Independent finite verification using literal stems and two-sheeted covers."""

import json
from itertools import product


def inv(w):
    return w[::-1].swapcase()


def red(w):
    v = []
    for t in w:
        if v and v[-1] == t.swapcase():
            v.pop()
        else:
            v.append(t)
    return "".join(v)


def graph(stem, letter, paths):
    # Two copies of the segment. Only its far loop changes sheets.
    n = len(stem) + 1
    g = [{} for _ in range(2 * n)]

    def edge(i, t, j):
        g[i][t] = j
        g[j][t.swapcase()] = i

    for off in (0, n):
        for j, t in enumerate(stem):
            edge(off + j, t, off + j + 1)
        edge(off, letter, off)
        edge(off + n - 1, letter, (n - 1 if off else 2 * n - 1))

    def read(i, w):
        for t in w:
            if t not in g[i]:
                j = len(g)
                g.append({})
                edge(i, t, j)
            i = g[i][t]
        return i

    return g, [read(off, w) for off, w in paths]


def meet(g, h, start, target):
    q = [start]
    seen = set(q)
    for i, j in q:
        if (i, j) == target:
            return True
        for t, k in g[i].items():
            if t in h[j]:
                p = k, h[j][t]
                if p not in seen:
                    seen.add(p)
                    q.append(p)
    return False


def literal(u, v, p, q):
    g, (s, t) = graph(u, "b", [(0, p), (len(u) + 1, q)])
    h, _ = graph(v, "a", [])
    return meet(g, h, (s, 0), (t, len(v) + 1))


def fixed(u, p, q):
    g, (s, t) = graph(u, "b", [(0, p), (len(u) + 1, q)])
    checks = 0

    # Any successful reduced K-loop with odd far winding contains its
    # stem as an actual subpath. Enumerate all such readable prefixes.
    def dfs(w, image):
        nonlocal checks
        if w and w[-1].lower() == "b":
            h, _ = graph(w, "a", [])
            checks += 1
            if meet(g, h, (s, 0), (t, len(w) + 1)):
                raise ValueError((u, w, p, q))
        if len(w) == 13:
            return
        for c in ("abAB" if w else "bB"):
            if w.endswith(c.swapcase()):
                continue
            loc = {g[i][c] for i in image if c in g[i]}
            if loc:
                dfs(w + c, loc)

    dfs("", set(range(len(g))))
    return checks


def allstems():
    stack = ["a", "A"]
    for w in stack:
        if w[-1] in "aA":
            yield w
        if len(w) < 7:
            stack.extend(w + t for t in "abAB" if t != w[-1].swapcase())


def main():
    p, q = "AbaBB", "AAbaaBB"
    out = []
    for P, Q in [(p, q), ("aaBAb", "aaBBAbb")]:
        counts = 0
        for u in allstems():
            counts += fixed(u, P, Q)
        out.append(counts)
    ctrl = []
    for u, v in [("a", "b"), ("abba", "bAb"), ("AbA", "BaaB")]:
        L = red(u + "b" + inv(u) + "B")
        R = red(v + "a" + inv(v) + "A")
        ctrl.append(literal(u, v, p, red(inv(L) + p + R)))
    assert all(ctrl)
    # m=1 obstruction in the free group: prescribed opposite signs on
    # distinguished basis letters and inverse intervening halves.
    rotations = []
    for P, Q in ((p, q), (q, p)):
        w = red("B" + Q + "a" + inv(P))
        while w and w[0] == w[-1].swapcase():
            w = w[1:-1]
        n = len(w) // 2
        assert len(w) == 14
        rows = []
        for i in range(len(w)):
            r = w[i:] + w[:i]
            if r[0] == "B" and r[n] == "a":
                rows.append(r[1:n] == inv(r[n + 1 :]))
        assert not any(rows)
        rotations.append(rows)
    print(
        json.dumps(
            dict(
                readable_literal_checks=out,
                positive_controls=ctrl,
                rotation_checks=rotations,
            )
        )
    )


if __name__ == "__main__":
    main()
