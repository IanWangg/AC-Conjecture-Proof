"""Read separating characters on literal area paths; replay donor point cycles."""

import json
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]


def inv(w):
    return w[::-1].swapcase()


def power(w, k):
    return (w if k >= 0 else inv(w)) * abs(k)


def conjugate(w, v):
    return w + v + inv(w)


def subst(w, u, t):
    table = {"u": u, "U": inv(u), "t": t, "T": inv(t)}
    return "".join(table[c] for c in w)


def weighted_path(w, weights, charge, mod):
    x = y = 0
    value = charge * weights[-1]
    for c in w:
        if c in "aA":
            x += 1 if c == "a" else -1
            continue
        dy = 1 if c == "b" else -1
        level = (y + min(0, dy)) % 6
        for i in range(min(0, x), max(0, x)):
            row = weights[(i % 6) * 5 : (i % 6) * 5 + 5]
            value += (
                dy * (1 if x > 0 else -1) * (row[level] if level < 5 else -sum(row))
            )
        y += dy
    assert x == y == 0
    return value % mod


def donor(p):
    x, y = "25013674", "01342675"

    def image(w):
        vals = []
        for k in range(8):
            for t in reversed(w):
                g = x if t.lower() == "x" else y
                k = int(g[k]) if t.islower() else g.index(str(k))
            vals.append(k)
        return vals

    def sig(w):
        perm = image(w)
        ct = Counter()
        for start in range(8):
            k = perm[start]
            length = 1
            while k != start:
                k = perm[k]
                length += 1
            ct[length] += 1
        return sorted(n for n in ct for _ in range(ct[n] // n))

    assert image("XXYxyXyxYY") == list(range(8)) and image("yyyyyy") == list(range(8))
    A = "XXYYxyyyxYY"
    a = "XXyxx"
    b = "Xyx"
    h = power(b, p) + inv(a) + power(b, 2 - p) + "YY"
    assert sig(conjugate("xy", A)) == sig(A)
    assert sig(A) != sig(h)
    return sig(h)


def main():
    data = json.loads((root / "results/round23_ac_proof_residual.json").read_text())
    counts = Counter()
    control = 0
    for r in data["ring"]:
        o, p, E, n, w = [
            r[k] for k in ("orientation", "p", "E", "modulus", "character")
        ]
        P, Q = ("aaBAb", "aaBBAbb") if o else ("AbaBB", "AAbaaBB")
        W = "B" if o else "bbABaBB"
        Y = power("a", p) + W + power("a", E - p)
        for i in range(6):
            for j in range(6):
                e = conjugate("u" * i + "t" * j, "utUT")
                l = subst(e, "b", "aa")
                v = subst(e, "a", Y)
                delta = l + P + inv(v) + inv(P)
                assert weighted_path(delta, w, 1, n) == 0
                if i == j == 0:
                    assert weighted_path(inv(delta), w, -1, n) == 0
                    control += 1
        assert weighted_path(P + inv(Q), w, -1, n) != 0
        counts[n] += 1
    checks = [donor(i) for i in range(6)]
    assert checks == [r["h_cycles"] for r in data["donor"]]
    return dict(
        moduli=counts,
        column_paths=36 * sum(counts.values()),
        manufactured_targets=control,
        outer_point_cycles=checks,
    )


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
