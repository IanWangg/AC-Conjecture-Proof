"""Free middle coset test via a folded graph with a marked path."""

from round23_ac_proof_wings import *

P = "Ab aBB".replace(" ", "")
Q = "AAb aaBB".replace(" ", "")


def graph(paths):
    edges = []
    n = 1
    ends = []
    for word, loop in paths:
        p = 0
        for t in word:
            q = n
            n += 1
            edges.extend([(p, t, q), (q, t.swapcase(), p)])
            p = q
        ends.append(p)
    parent = list(range(n))

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (_, loop), end in zip(paths, ends):
        if loop:
            parent[end] = 0
    while True:
        table = {}
        change = False
        for p, t, q in edges:
            k = root(p), t
            if k in table and root(table[k]) != root(q):
                parent[root(q)] = root(table[k])
                change = True
            else:
                table[k] = root(q)
        if not change:
            break
    return table, root(0), root(ends[-1])


def free(x, y, target=Q):
    # H P intersects Q K iff P^-1 H Q intersects K.
    # Read labels of paths P endpoint -> Q endpoint in H graph.
    h, start, end = graph([("b", 1), (comm(x, "b"), 1), (P, 0), (target, 0)])
    # Obtain the P endpoint from the root.
    p = start
    for t in P:
        p = h[p, t]
    k, o, _ = graph([("a", 1), (comm(y, "a"), 1)])
    queue = [(p, o)]
    seen = set(queue)
    for g, j in queue:
        if (g, j) == (end, o):
            return True
        for t in "abAB":
            if (g, t) in h and (j, t) in k:
                elt = h[g, t], k[j, t]
                if elt not in seen:
                    seen.add(elt)
                    queue.append(elt)
    return False


if __name__ == "__main__":
    from pathlib import Path

    data = json.loads(Path(sys.argv[1]).read_text())
    rows = []
    for s, x, y in data["survivors"]:
        ell = comm(x, "b")
        r = comm(y, "a")
        assert free(x, y, red(inv(ell) + P + r))
        if free(x, y):
            rows.append([s, x, y])
    print(json.dumps(dict(tested=len(data["survivors"]), pass_free=rows)))
