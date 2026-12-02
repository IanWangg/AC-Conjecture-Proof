"""Construct and replay projective matrix markings for the ten last phase cases."""

import gzip
import json
from math import isqrt
from pathlib import Path
from round23_ac_proof_phases import donor_word

ROOT = Path(__file__).resolve().parents[1]
SEEDS = [
    ["aaBAA", 1, 9, 10, 13, 14, [2, 0, 4, 7], [3, 5, 3, 1]],
    ["aaBBBBBAA", -1, 9, 7, 13, 14, [2, 0, 4, 7], [3, 5, 3, 1]],
    ["aabAA", -1, 3, 1, 13, 14, [2, 0, 4, 7], [3, 5, 3, 1]],
    ["aabbbbbAA", 1, 3, 10, 13, 14, [2, 0, 4, 7], [3, 5, 3, 1]],
    ["aBabbAA", -1, 3, 0, 193, 64, [37, 93, 182, 108], [76, 11, 17, 165]],
    ["aaBBAbA", 1, 9, 9, 193, 64, [39, 102, 190, 106], [37, 93, 182, 108]],
    ["aBabbAA", 1, 1, 1, 241, 242, [98, 138, 154, 239], [87, 26, 234, 9]],
    ["aaBBAbA", -1, 11, 0, 241, 242, [56, 56, 231, 89], [98, 138, 154, 239]],
    ["aBabbAA", -1, 3, 8, 47, 8, [2, 16, 10, 10], [11, 26, 30, 24]],
    ["aaBBAbA", 1, 9, 5, 47, 8, [2, 16, 10, 10], [11, 26, 30, 24]],
]
B = "XXYxyXyxYY"
CWORD = "XXYYxyXyyxYY"


def one(X, C, E, p, q, period, first, second):
    assert all(q % k for k in range(2, isqrt(q) + 1))

    def mul(a, b):
        return (
            (a[0] * b[0] + a[1] * b[2]) % q,
            (a[0] * b[1] + a[1] * b[3]) % q,
            (a[2] * b[0] + a[3] * b[2]) % q,
            (a[2] * b[1] + a[3] * b[3]) % q,
        )

    def inv(a):
        return a[3], -a[1] % q, -a[2] % q, a[0]

    def norm(a):
        return min(a, tuple(-k % q for k in a))

    ident = (1, 0, 0, 1)

    def power(a, k):
        if k < 0:
            return power(inv(a), -k)
        z = ident
        for _ in range(k):
            z = mul(z, a)
        return z

    def ev(w, a, b):
        tab = dict(a=a, A=inv(a), b=b, B=inv(b))
        z = ident
        for c in w:
            z = mul(z, tab[c])
        return z

    z = []
    a, b = tuple(first), tuple(second)
    for _ in range(period):
        assert (
            norm(power(a, 12)) == norm(ident) and (a[0] * a[3] - a[1] * a[2]) % q == 1
        )
        z.append(a)
        v = mul(power(b, -p), mul(ev(X, a, b), power(b, p - E)))
        a, b = b, norm(power(v, C))
    assert (a, b) == (tuple(first), tuple(second))

    def follow(w, i):
        m = ident
        for c in reversed(w):
            if c == "x":
                i = (i + 1) % period
            elif c == "X":
                i = (i - 1) % period
            else:
                m = mul(z[i] if c == "y" else inv(z[i]), m)
        return i, norm(m)

    h = donor_word(X, 1, C, E, p)
    for i in range(period):
        assert follow(h, i) == (i, norm(ident))

    def trace(w):
        i, m = follow(w * period, 0)
        assert i == 0
        return (m[0] + m[3]) ** 2 % q

    btrace, ctrace = trace(B), trace(CWORD)
    assert btrace != ctrace
    assert trace("xy" + B + "YX") == btrace
    return (
        dict(
            X=X,
            orientation=1,
            C=C,
            E=E,
            p=p,
            prime=q,
            period=period,
            B_trace_squared=btrace,
            C_trace_squared=ctrace,
        ),
        z,
    )


def main():
    rows = []
    blocks = []
    for seed in SEEDS:
        r, z = one(*seed)
        rows.append(r)
        blocks.append(z)
    cert = ROOT / "certificates/round23_ac_proof_projective.json.gz"
    cert.write_bytes(
        gzip.compress(json.dumps(blocks, separators=(",", ":")).encode(), mtime=0)
    )
    data = json.loads((ROOT / "results/round23_ac_proof_images.json").read_text())
    remaining = {
        (r["X"], p["C"], p["E"], p["p"])
        for r in data["tests"]
        if r["order"] == 12
        for p in r["phases"]
        if len(p) == 3
    }
    assert remaining == {(r["X"], r["C"], r["E"], r["p"]) for r in rows}
    return dict(markings=rows, uncovered_period_twelve_phases=0)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
