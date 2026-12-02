"""Replay ordinary words as fractional-linear transformations on three labelled points."""

import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def power(w, k):
    return (w if k >= 0 else w[::-1].swapcase()) * abs(k)


def verify(r, blocks):
    X, C, E, p, prime, size = [
        r[key] for key in ("X", "C", "E", "p", "prime", "period")
    ]
    assert len(blocks) == size

    # Use homogeneous point coordinates (top,bottom), with infinity (1,0).
    def same(a, b):
        return (a[0] * b[1] - a[1] * b[0]) % prime == 0

    def move(w, i, point):
        u, v = point
        for t in w[::-1]:
            if t == "x":
                i = (i + 1) % size
            elif t == "X":
                i = (i - 1) % size
            else:
                a, b, c, d = blocks[i]
                if t == "Y":
                    a, b, c, d = d, -b, -c, a
                u, v = (a * u + b * v) % prime, (c * u + d * v) % prime
        return i, (u, v)

    assert all((a * d - b * c) % prime == 1 for a, b, c, d in blocks)
    a = "XXyxx"
    b = "Xyx"
    c = "y"
    tab = dict(a=c, A=power(c, -1), b=b, B=power(b, -1))
    left = "".join(tab[t] for t in X)
    right = power(b, p) + power(a, C) + power(b, E - p)
    h = right + power(left, -1)
    probes = [(0, 1), (1, 1), (1, 0)]
    for i in range(size):
        for w in ("y" * 12, h):
            for u in probes:
                j, v = move(w, i, u)
                assert j == i and same(u, v)

    def ratio(w):
        v0, v1, vI = [move(w * size, 0, u)[1] for u in probes]

        def det(a, b):
            return (a[0] * b[1] - b[0] * a[1]) % prime

        c1, c2 = det(v1, v0), det(vI, v1)
        return (
            (c1 * vI[0] + c2 * v0[1]) ** 2
            * pow(c1 * c2 * det(vI, v0) % prime, -1, prime)
        ) % prime

    B = "XXYxyXyxYY"
    cw = "XXYYxyXyyxYY"
    assert ratio(B) == ratio("y" + power(B, -1) + "Y") == r["B_trace_squared"]
    assert ratio(cw) == r["C_trace_squared"] != r["B_trace_squared"]
    return size


def main():
    rows = json.loads((ROOT / "results/round23_ac_proof_periodic.json").read_text())[
        "markings"
    ]
    blocks = json.loads(
        gzip.decompress(
            (ROOT / "certificates/round23_ac_proof_projective.json.gz").read_bytes()
        )
    )
    n = sum(verify(r, z) for r, z in zip(rows, blocks, strict=True))
    return dict(
        markings=len(rows),
        blocks=n,
        pointwise_identity_checks=6 * n,
        conjugate_inverse_controls=len(rows),
    )


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
