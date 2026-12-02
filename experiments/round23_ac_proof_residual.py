"""Integral Fourier-lattice and outer-donor decisions for four extreme letters."""

import sys, json
from pathlib import Path
from itertools import product
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form


def system(p, E, o):
    n = 6

    def vector(terms):
        v = [0] * 30
        for i, j, c in terms:
            i %= n
            j %= n
            for h in (range(5) if j == 5 else [j]):
                v[5 * i + h] += -c if j == 5 else c
        return v

    cols = []
    for i, j in product(range(6), repeat=2):
        h = i + E * j + p
        right = (
            [(h + 1, -j - 1, 1)] if o else [(h, -j, -1), (h, -j - 2, 1), (h - 1, -j, 1)]
        )
        cols.append(vector([(2 * j, i, -1), (2 * j + 1, i, -1)] + right) + [1])
    return Matrix(cols).T, Matrix(vector([(1, -2, 1)] if o else [(-2, 0, 1)]) + [-1])


def separator(a, b, p, k):
    mod = p**k
    n, d = a.shape

    def order(x):
        v = 0
        while x and x % p == 0:
            v += 1
            x //= p
        return v if x else k

    rows = [
        [int(x) % mod for x in row] + [int(i == j) for j in range(n)]
        for i, row in enumerate(a.tolist())
    ]
    for i in range(min(n, d)):
        val, j, l = min(
            (order(rows[j][l]), j, l) for j in range(i, n) for l in range(i, d)
        )
        if val == k:
            break
        rows[i], rows[j] = rows[j], rows[i]
        for row in rows:
            row[i], row[l] = row[l], row[i]
        divisor = p**val
        unit = pow(rows[i][i] // divisor, -1, mod)
        rows[i] = [x * unit % mod for x in rows[i]]
        for j in range(n):
            if j == i or rows[j][i] % divisor:
                continue
            coeff = rows[j][i] // divisor
            rows[j] = [(x - coeff * y) % mod for x, y in zip(rows[j], rows[i])]
        for l in range(i + 1, d):
            coeff = rows[i][l] // divisor
            for row in rows:
                row[l] = (row[l] - coeff * row[i]) % mod
    for row in rows:
        div = p ** min(order(x) for x in row[:d])
        z = [v % div for v in row[d:]]
        if sum(v * int(x) for v, x in zip(z, b)) % div:
            assert all(
                sum(z[i] * int(a[i, j]) for i in range(n)) % div == 0 for j in range(d)
            )
            return dict(modulus=div, character=z)
    raise ValueError("expected a separating character")


def outer(p):
    x = (2, 5, 0, 1, 3, 6, 7, 4)
    y = (0, 1, 3, 4, 2, 6, 7, 5)
    identity = tuple(range(8))

    def m(a, b):
        return tuple(a[i] for i in b)

    def power(a, k):
        if k < 0:
            return power(tuple(a.index(i) for i in identity), -k)
        z = identity
        for _ in range(k):
            z = m(z, a)
        return z

    def eval(w):
        z = identity
        for c in w:
            z = m(z, power(x if c.lower() == "x" else y, 1 if c.islower() else -1))
        return z

    def cycles(a):
        unseen = set(identity)
        out = []
        while unseen:
            i = next(iter(unseen))
            n = 0
            while i in unseen:
                unseen.remove(i)
                n += 1
                i = a[i]
            out.append(n)
        return sorted(out)

    a = eval("XXyxx")
    b = eval("Xyx")
    h = m(power(b, p), m(power(a, -1), m(power(b, 2 - p), power(y, -2))))
    A = eval("XXYYxyyyxYY")
    assert eval("XXYxyXyxYY") == identity and power(y, 6) == identity
    assert cycles(A) != cycles(h)
    return dict(p=p, h_cycles=cycles(h), A_cycles=cycles(A))


def main():
    rows = []
    for o, Es in [(0, [2, 4]), (1, [4])]:
        for E, p in product(Es, range(6)):
            a, b = system(p, E, o)
            assert hermite_normal_form(a) != hermite_normal_form(a.row_join(b))
            rows.append(
                dict(
                    orientation=o,
                    E=E,
                    p=p,
                    **separator(a, b, 3 if o else 2, 2 if o else 1)
                )
            )
    return dict(ring=rows, donor=[outer(p) for p in range(6)])


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
