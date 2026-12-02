"""Small exact replays of the integral cyclic-power obstructions."""

from fractions import Fraction
from itertools import product
from math import gcd
import json


def geometric_remainder(n, k):
    """[k]_z modulo 1+...+z^(n-1); negative exponents are allowed."""
    values = [0] * n
    for i in range(min(0, k), max(0, k)):
        values[i % n] += 1 if k > 0 else -1
    return tuple(x - values[-1] for x in values[:-1])


def card_zero(x, y, m, n):
    (a, b), (e, c) = x, y
    det = a * c - b * e
    if not det:
        return False
    h = (Fraction(c, m) - Fraction(b, n)) / det
    k = (Fraction(a, n) - Fraction(e, m)) / det
    assert (a * h + b * k) % 1 == Fraction(1, m) and (e * h + c * k) % 1 == Fraction(
        1, n
    )
    return True


def proof_test():
    records = {"rank_two": 0, "zero_vector": 0, "parallel": 0}
    for m, n in product(range(2, 7), repeat=2):
        for a, b, e, c in product(range(-4, 5), repeat=4):
            if abs(m * a + n * c) != 1:
                continue
            if card_zero((a, b), (e, c), m, n):
                records["rank_two"] += 1
                continue
            assert (a or b) and (e or c)
            g = gcd(a, b)
            i, j = a // g, b // g
            q = e // i if i else c // j
            assert (q * i, q * j) == (e, c)
            if abs(j) > 1:
                assert not any(geometric_remainder(abs(j), n * c))
            elif abs(i) > 1:
                assert not any(geometric_remainder(abs(i), m * a))
            else:
                assert abs(i) == abs(j) == 1
                assert abs((m * g - n * q) * (i + j)) != 1
            records["parallel"] += 1
    return records


def fox_axis(w, extreme):
    stable = "b" if extreme == "a" else "a"
    h = 0
    row = {}
    for t in w:
        sign = 1 if t.islower() else -1
        if t.lower() == stable:
            h += sign
        else:
            row[h] = row.get(h, 0) + sign
    return {k: x for k, x in row.items() if x}


def determinant(a):
    if not a:
        return 1
    a = [r.copy() for r in a]
    sgn = 1
    den = 1
    for i in range(len(a) - 1):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            sgn = -sgn
        for j in range(i + 1, len(a)):
            for k in range(i + 1, len(a)):
                v = a[j][k] * a[i][i] - a[j][i] * a[i][k]
                assert v % den == 0
                a[j][k] = v // den
        den = a[i][i]
    return sgn * a[-1][-1]


def axis_pass(poly, c):
    n = abs(c)
    if not n:
        return len(poly) == 1 and abs(next(iter(poly.values()))) == 1
    cols = []
    for i in range(n - 1):
        row = [0] * n
        for k, v in poly.items():
            row[(i + k) % n] += v
        cols.append([v - row[-1] for v in row[:-1]])
    return abs(determinant(cols)) == 1


def main():
    cases = proof_test()
    controls = []
    for s in ("", "bAbaBab", "abAAB", "BAba"):
        for m in range(2, 19):
            w = "bbb" + s + "a" * m + s[::-1].swapcase() + "B"
            poly = fox_axis(w, "a")
            assert list(poly.values()) == [m]
            for C in (1 - m, -1 - m):
                assert axis_pass(poly, C) == (abs(C) == 1)
        # A monomial unit passes this test at every opposite charge.
        for c in range(-9, 10):
            assert axis_pass(fox_axis(s + "a" + s[::-1].swapcase(), "a"), c)
        controls.append(s)
    return dict(power_pairs=cases, pure_core_magnitudes=[2, 18], unit_controls=controls)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
