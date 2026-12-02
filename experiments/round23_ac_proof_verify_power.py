"""Independent checks using modular angle arithmetic, resultants and PSL_2."""

from itertools import product
from math import gcd, lcm
import json
import sympy as sp


def torus():
    # Work in Z/L with L a multiple of |det| times lcm(m,n).
    two = parallel = 0
    for m, n in product(range(2, 7), repeat=2):
        for a, c in product(range(-4, 5), repeat=2):
            if abs(m * a + n * c) != 1:
                continue
            for b, e in product(range(-4, 5), repeat=2):
                det = a * c - e * b
                if det:
                    size = abs(det) * lcm(m, n)
                    i = (c * (size // m) - b * (size // n)) // det
                    j = (a * (size // n) - e * (size // m)) // det
                    assert (a * i + b * j) % size == size // m and (
                        e * i + c * j
                    ) % size == size // n
                    two += 1
                else:
                    assert a and c
                    u, v = a // gcd(a, b), b // gcd(a, b)
                    if abs(u) > 1:
                        assert (m * a) % u == 0 and e % u == 0
                    elif abs(v) > 1:
                        assert (n * c) % v == 0 and b % v == 0
                    else:
                        assert abs(m * (a + b) - n * (e + c)) != 1
                    parallel += 1
    return [two, parallel]


def matrices(x, y):
    a, b, c, d = x
    e, f, g, h = y
    z = (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    return z if next(n for n in z if n) > 0 else tuple(-n for n in z)


id2 = (1, 0, 0, 1)
a = (0, 1, -1, 0)
b = (1, 3, 0, 1)


def inverse(m):
    x, y, z, t = m
    return matrices(id2, (t, -y, -z, x))


def evaluate(w, u, t):
    m = id2
    ls = {"a": u, "A": inverse(u), "b": t, "B": inverse(t)}
    for c in w:
        m = matrices(m, ls[c])
    return m


def words(k):
    v = [""]
    allwords = v.copy()
    for _ in range(k):
        v = [
            w + c
            for w in v
            for c in "abB"
            if not w or (w[-1], c) not in [("a", "a"), ("b", "B"), ("B", "b")]
        ]
        allwords += v
    return allwords


def projected():
    out = []
    ws = words(6)

    def solve(target):
        rows = []
        for v in ws:
            if not v or "a" in (v[0], v[-1]) or abs(v.count("b") - v.count("B")) != 1:
                continue
            t = evaluate(v, a, b)
            for q in ws:
                if evaluate(q, a, t) == target:
                    rows.append([v, q])
        return sorted(rows)

    for p, q in [("AbaBB", "AAbaaBB"), ("aaBAb", "aaBBAbb")]:
        out.append(solve(matrices(inverse(evaluate(p, a, b)), evaluate(q, a, b))))
    control = solve(evaluate("baB", a, evaluate("bab", a, b)))
    # A nontrivial conjugate with signed b exponent one.
    control2 = solve(evaluate("ba", a, evaluate("bbaB", a, b)))
    assert ["bbaB", "ba"] in control2
    return out


def main():
    x = sp.symbols("x")
    for m in range(2, 19):
        for c in (1 - m, -1 - m):
            n = abs(c)
            p = sum(x**i for i in range(n))
            for h in (0, 1, 4):
                assert abs(sp.resultant(p, m * x**h, x)) == m ** (n - 1)
                assert abs(sp.resultant(p, -(x**h), x)) == 1
    return dict(
        characters=torus(), matrix_projections=projected(), resultant_magnitudes=[2, 18]
    )


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
