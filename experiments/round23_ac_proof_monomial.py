"""Independent path tests for the two monomial-source specializations."""

from collections import Counter
import json


def inv(w):
    return w[::-1].swapcase()


def conj(w, z):
    return w + z + inv(w)


def area(w):
    v = Counter()
    x = y = 0
    for c in w:
        if c in "aA":
            x += 1 if c == "a" else -1
        else:
            d = 1 if c == "b" else -1
            for k in range(min(0, x), max(0, x)):
                v[k, y + min(0, d)] += d * (1 if x > 0 else -1)
            y += d
    assert x == y == 0
    return sorted([*k, n] for k, n in v.items() if n)


def ev(w, u, t):
    return "".join(dict(u=u, t=t, U=inv(u), T=inv(t))[c] for c in w)


def main():
    rows = []
    for X, z, P, Q in [
        ("BaBa", "UT", "AbaBB", "AAbaaBB"),
        ("aBaB", "U", "aaBAb", "aaBBAbb"),
    ]:
        eta = conj(z, inv("utUT"))
        L = ev(eta, "b", X)
        R = ev(eta, "a", "B")
        assert area(L + P + inv(R) + inv(P)) == area(P + inv(Q))
        assert area(ev(eta, "a", "b")) == (
            [[-1, -1, -1]] if X == "BaBa" else [[-1, 0, -1]]
        )
        rows.append(dict(left=X, right="B", eta=eta, target=area(P + inv(Q))))
    return rows


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
