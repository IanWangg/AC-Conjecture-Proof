"""Follow the images of individual points under literal donor words."""

import json
from itertools import product
from pathlib import Path


def inv(w):
    return w[::-1].swapcase()


def power(w, k):
    return w * k if k >= 0 else inv(w) * -k


def check():
    root = Path(__file__).resolve().parents[1] / "results"
    data = json.loads((root / "round23_ac_proof_square_donor.json").read_text())
    done = set()
    controls = 0
    for marking in data["donors"]:
        x, y = marking["x"], marking["y"]

        def image(w, i):
            for t in reversed(w):
                f = x if t.lower() == "x" else y
                i = f[i] if t.islower() else f.index(i)
            return i

        def partition(w):
            seen = set()
            out = []
            for i in range(len(x)):
                if i in seen:
                    continue
                j = i
                size = 0
                while j not in seen:
                    seen.add(j)
                    size += 1
                    j = image(w, j)
                assert j == i
                out.append(size)
            return sorted(out)

        I = [1] * len(x)
        assert partition("yyyyyy") == partition("XXYxyXyxYY") == I
        A = "XXYYxyyyxYY"
        assert partition(A) == marking["A"] == partition("yx" + inv(A) + "XY")
        controls += 1
        a, b, c = "XXyxx", "Xyx", "y"
        for r in marking["excluded"]:
            o, p, E = r["orientation"], r["p"], r["E"]
            h = (
                a + a + power(b, p - E) + c + power(b, -p)
                if o == 0
                else power(b, p) + inv(a) + power(b, E - p) + inv(c + c)
            )
            assert partition(h) == r["cycles"] and partition(h) != partition(A)
            done.add((o, E, p))
    # This character is also replayed against all literal translated
    # commutator columns in verify_residual.py, independently of HNF.
    earlier = json.loads((root / "round23_ac_proof_residual.json").read_text())["ring"]
    for r in data["ring"]:
        assert r in earlier
        done.add((r["orientation"], r["E"], r["p"]))
    assert done == set(product(range(2), (2, 4), range(6)))
    return dict(
        cases=len(done),
        conjugate_inverse_controls=controls,
        donor_degrees=[len(m["x"]) for m in data["donors"]],
    )


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
