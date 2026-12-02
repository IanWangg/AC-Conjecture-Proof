"""Exhaust the two untrimmed prefixes in the four-zero-end argument."""

from itertools import product
from collections import Counter
import json
from round23_ac_proof_verify_exact import I, R, K
from round23_ac_proof_wild import fixed

P = "AbaBB"
Q = "AAbaaBB"


def overlap(p, w):
    return next(
        (i for i, (x, y) in enumerate(zip(p, w)) if x != y), min(len(p), len(w))
    )


def main():
    seen = Counter()
    examples = {}
    for c in "bB":
        for v in product("abAB", repeat=7):
            w = c + "".join(v)
            if R(w) != w:
                continue
            a, b = R(P + w), R(Q + w)
            if a[:2] != b[:2]:
                continue
            i, j = overlap(I(P), w), overlap(I(Q), w)
            seen[i, j] += 1
            examples[i, j] = w
    assert set(seen) == {(3, 6), (4, 3)}
    large = []
    for i, j in sorted(seen):
        half = (len(P) + len(Q)) // 2 - i - j
        for m in range(2, abs(half) + 1):
            if half % m:
                continue
            diff = half // m
            assert diff == len(P) - 2 * i
            large.append(
                dict(
                    P_overlap=i,
                    Q_overlap=j,
                    excursions=m,
                    stem_difference=diff,
                    successor_labels=["b", "a"],
                )
            )
    ctrl = []
    for u, v in [("a", "b"), ("abba", "bAb"), ("AbA", "BaaB")]:
        l, r = K(u, "b"), K(v, "a")
        q = R(I(l) + P + r)
        ctrl.append(fixed(u, P, q))
    assert all(ctrl)
    return dict(
        eight_letter_prefixes=[
            dict(i=i, j=j, count=n, example=examples[i, j])
            for (i, j), n in sorted(seen.items())
        ],
        remaining_m_above_one=large,
        positive_controls=ctrl,
    )


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
