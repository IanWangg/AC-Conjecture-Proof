"""Check both orientations and every reduced short stem."""

from round23_ac_proof_wild import fixed
from round23_ac_proof_free import P, Q, inv
import json


def swap(w):
    return w.translate(str.maketrans("abAB", "baBA"))


def stems(n):
    def gen(w):
        if w and w[-1].lower() == "a":
            yield w
        if len(w) < n:
            for t in ("aA" if not w else "abAB"):
                if not w.endswith(t.swapcase()):
                    yield from gen(w + t)

    yield from gen("")


def main(n):
    rows = []
    for p, q in [(P, Q), (swap(inv(P)), swap(inv(Q)))]:
        counts = [0] * (n + 1)
        passing = []
        for w in stems(n):
            counts[len(w)] += 1
            if fixed(w, p, q):
                passing.append(w)
        rows.append(dict(P=p, Q=q, counts=counts, passing=passing))
    return rows


if __name__ == "__main__":
    print(json.dumps(main(7), indent=2))
