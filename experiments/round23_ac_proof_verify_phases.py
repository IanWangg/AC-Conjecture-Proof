"""Independent checks of donor partitions, Fox duals, finite orbits and coverage."""

from collections import Counter, deque
from itertools import product, permutations
import json
from pathlib import Path
from round23_ac_proof_verify_residual import inv, power, conjugate, subst

ROOT = Path(__file__).resolve().parents[1]


def eval_perm(w, a, b, letters):
    left, right = letters
    return tuple(point(w, k, a, b, left, right) for k in range(len(a)))


def point(w, k, a, b, left, right):
    for t in reversed(w):
        g = a if t.lower() == left else b
        k = g[k] if t.islower() else g.index(k)
    return k


def partition(w, x, y):
    image = eval_perm(w, x, y, "xy")
    counts = Counter()
    for i in range(len(x)):
        j = image[i]
        length = 1
        while j != i:
            j = image[j]
            length += 1
        counts[length] += 1
    return sorted(k for k, v in counts.items() for _ in range(v // k))


def word_h(X, o, C, E, p):
    a = "XXyxx"
    b = "Xyx"
    c = "y"
    Y = power("a", p) + power("b", C) + power("a", E - p)

    def replace(w, x, y):
        return "".join({"a": x, "b": y, "A": inv(x), "B": inv(y)}[v] for v in w)

    if o:
        return replace(Y, b, a) + inv(replace(X, c, b))
    return replace(X, a, b) + inv(replace(Y, b, c))


def mixed(o, X, Y, A, C):
    # Walk the entire small point orbit augmented by the Heisenberg tag.
    a = (0, 1, 3, 4, 2)
    b = (1, 2, 0, 3, 4)
    P, Q = offsets(o)
    L = [b, eval_perm(X, a, b, "ab")]
    R = [a, eval_perm(Y, a, b, "ab")]

    def image(v, l, r):
        return tuple(l[v[r.index(i)]] for i in range(5))

    p = eval_perm(P, a, b, "ab")
    q = eval_perm(Q, a, b, "ab")
    wanted = (p, 0, 0, (-A - C) % 6)
    todo = deque([(q, 0, 0, 0)])
    seen = set(todo)

    # The orbit must include the made-to-order area -(A+C) commutator target.
    def gen(v, k, neg):
        lf, rf = L[k], R[k]
        if neg:
            lf = tuple(lf.index(i) for i in range(5))
            rf = tuple(rf.index(i) for i in range(5))
        return image(v, lf, rf)

    manufacture = q
    w = power("utUT", -(A + C))
    for t in reversed(w):
        manufacture = gen(manufacture, int(t.lower() == "t"), t.isupper())
    control = (manufacture, 0, 0, (-A - C) % 6)
    while todo:
        z, u, t, c = todo.popleft()
        for k in range(2):
            key = (
                gen(z, k, False),
                (u + (k == 0)) % 6,
                (t + (k == 1)) % 6,
                (c + (t if k == 0 else 0)) % 6,
            )
            if key not in seen:
                seen.add(key)
                todo.append(key)
    assert control in seen and wanted not in seen


def offsets(o):
    return [("AbaBB", "AAbaaBB"), ("aaBAb", "aaBBAbb")][o]


def weighted(w, d, wt, charge, m):
    x = y = 0
    value = charge * wt[-1]
    for t in w:
        if t in "aA":
            x += 1 if t == "a" else -1
        else:
            k = 1 if t == "b" else -1
            idx = (y + min(k, 0)) % d
            for i in range(min(0, x), max(0, x)):
                start = i % d * (d - 1)
                score = (
                    wt[start + idx] if idx < d - 1 else -sum(wt[start : start + d - 1])
                )
                value += k * (1 if x > 0 else -1) * score
            y += k
    assert x == y == 0
    return value % m


def check():
    data = json.loads((ROOT / "results/round23_ac_proof_images.json").read_text())
    B = "XXYxyXyxYY"
    D = "XXYYxyXyyxYY"
    Aword = "XXYYxyyyxYY"
    for r in data["markings"]:
        x, y = r["x"], r["y"]
        assert (
            partition(Aword, x, y)
            == partition("xy" + inv(Aword) + "YX", x, y)
            == r["A_cycles"]
        )
        for v in r["fixed"]:
            assert partition(B if v == "B" else D, x, y) == [1] * len(x)
    counts = Counter()
    columns = 0
    for row in data["tests"]:
        X, o, d = row["X"], row["orientation"], row["order"]
        A = X.count("a") - X.count("A")
        D0 = X.count("b") - X.count("B")
        P, Q = offsets(o)
        domain = set()
        for t in row["projected"]:
            if not t["passing"]:
                continue
            C = t["charge"]
            assert t["passing"] == [["", chr(48 + C % d)]]
            for E, p in product(range(d), repeat=2):
                if (A + D0 - C - E) % d in (1, d - 1):
                    domain.add((C, E, p))
        actual = []
        for r in row["phases"]:
            C, E, p = r["C"], r["E"], r["p"]
            Y = power("a", p) + power("b", C) + power("a", E - p)
            actual.append((C, E, p))
            if "donor" in r:
                mark = data["markings"][r["donor"]]
                x, y = mark["x"], mark["y"]
                assert partition("y" * d, x, y) == [1] * len(x)
                assert partition(word_h(X, o, C, E, p), x, y) != mark["A_cycles"]
                counts["donor"] += 1
            elif "mixed" in r:
                mixed(o, X, Y, A, C)
                counts["mixed"] += 1
            elif "character" in r:
                wt = r["character"]
                m = r["modulus"]
                for i, j in product(range(d), repeat=2):
                    w = conjugate("u" * i + "t" * j, "utUT")
                    l = subst(w, "b", X)
                    v = subst(w, "a", Y)
                    delta = l + P + inv(v) + inv(P)
                    assert weighted(delta, d, wt, 1, m) == 0
                    if i == j == 0:
                        assert weighted(inv(delta), d, wt, -1, m) == 0
                    columns += 1
                assert weighted(P + inv(Q), d, wt, -(A + C), m) != 0
                counts["character"] += 1
            else:
                counts[f"open_{d}"] += 1
        assert sorted(actual) == sorted(domain)
    return dict(
        phase_checks=dict(counts),
        column_checks=columns,
        manufactured_target_controls=counts["character"] + counts["mixed"],
        donor_conjugacy_controls=len(data["markings"]),
    )


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
