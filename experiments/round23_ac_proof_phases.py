"""Fox characters and donor cycle tests for a projected wing and a pure opposite."""

from itertools import product
from pathlib import Path
import json
import numpy as np
from round23_ac_proof_square_donor import cycles


def power(w, k):
    return w * k if k >= 0 else w[::-1].swapcase() * -k


def subst(w, a, b):
    images = dict(a=a, b=b, A=power(a, -1), B=power(b, -1))
    return "".join(images[t] for t in w)


def evaluate(w, x, y):
    identity = tuple(range(len(x)))
    images = dict(
        x=x,
        y=y,
        X=tuple(x.index(i) for i in identity),
        Y=tuple(y.index(i) for i in identity),
    )
    z = identity
    for c in w:
        z = tuple(z[i] for i in images[c])
    return z


def donor_word(X, o, C, E, p):
    a, b, c = "XXyxx", "Xyx", "y"
    Y = power("a", p) + power("b", C) + power("a", E - p)
    return (
        subst(X, a, b) + power(subst(Y, b, c), -1)
        if not o
        else subst(Y, b, a) + power(subst(X, c, b), -1)
    )


def system(X, o, C, E, p, d):
    def vec(terms):
        z = [0] * (d * (d - 1))
        for i, j, k in terms:
            i %= d
            j %= d
            base = i * (d - 1)
            if j == d - 1:
                for h in range(d - 1):
                    z[base + h] -= k
            else:
                z[base + j] += k
        return z

    A = D = 0
    derivative = []
    for t in X:
        if t == "a":
            derivative.append((A, D, -1))
            A += 1
        elif t == "A":
            A -= 1
            derivative.append((A, D, 1))
        else:
            D += 1 if t == "b" else -1
    columns = []
    for i, j in product(range(d), repeat=2):
        terms = [(a + j * A, b + i + j * D, k) for a, b, k in derivative]
        for k in (range(C) if C > 0 else range(C, 0)):
            terms.append((i + E * j + p + o, j * C + k - (1 - o), -1 if C > 0 else 1))
        columns.append(vec(terms) + [1])
    target = vec([(1, -2, 1)] if o else [(-2, 0, 1)]) + [-A - C]
    return np.array(columns, dtype=np.int64).T, np.array(target, dtype=np.int64)


def character(A, b, prime, exp):
    # Local diagonal reduction. Keep every row operation as a potential
    # separating character on the original integral coefficient system.
    m = prime**exp
    n, d = A.shape
    rows = np.column_stack([A, np.eye(n, dtype=np.int64)]) % m
    for k in range(min(n, d)):
        block = rows[k:, k:d]
        factor = 1
        while factor < m and not np.any(block % (factor * prime)):
            factor *= prime
        if factor == m:
            break
        ii, jj = np.nonzero(block % (factor * prime))
        i = k + ii[0]
        j = k + jj[0]
        rows[[k, i]] = rows[[i, k]]
        rows[:, [k, j]] = rows[:, [j, k]]
        rows[k] = rows[k] * pow(int(rows[k, k]) // factor, -1, m) % m
        sub = rows[k + 1 :]
        sub[:] = (sub - (sub[:, k : k + 1] // factor) * rows[k]) % m
        # Eliminate all other coefficients in this pivot row by column
        # operations. Below it the pivot column is now identically zero.
        rows[k, k + 1 : d] = 0
    for r in rows:
        f = int(np.gcd.reduce(r[:d], initial=m))
        v = r[d:] % f
        if int(v @ b) % f:
            assert not np.any(v @ A % f)
            return dict(modulus=f, character=v.tolist())
    return None


def check_case(X, o, C, E, p, d, marks):
    h = donor_word(X, o, C, E, p)
    for j, r in enumerate(marks):
        x, y = r["x"], r["y"]
        if any(d % v for v in cycles(y)):
            continue
        if cycles(evaluate(h, x, y)) != r["A_cycles"]:
            return dict(donor=j)
    A, b = system(X, o, C, E, p, d)
    for prime, exp in [(3, 2), (2, 3), (5, 1), (7, 1)]:
        char = character(A, b, prime, exp)
        if char:
            return char
    return {}


def phases(d, X, o, charges):
    A = X.count("a") - X.count("A")
    D = X.count("b") - X.count("B")
    return [
        (C, E, p)
        for C in sorted(charges)
        for E in sorted({(A + D - C + r) % d for r in (-1, 1)})
        for p in range(d)
    ]


def mark(x, y):
    I = list(range(len(x)))
    B = "XXYxyXyxYY"
    C = "XXYYxyXyyxYY"
    fixed = []
    for name, w in [("B", B), ("C", C)]:
        if list(evaluate(w, x, y)) == I:
            fixed.append(name)
    assert fixed
    return dict(
        x=list(x),
        y=list(y),
        fixed=fixed,
        A_cycles=cycles(evaluate("XXYYxyyyxYY", x, y)),
    )
