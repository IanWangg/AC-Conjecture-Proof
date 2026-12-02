"""Integral one-variable units for the signed extreme skeleton."""

from itertools import product
from math import comb
import json
from round23_ac_proof_power import axis_pass


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for v in compositions(n - i, k - 1):
            yield (i, *v)


def multinomial(x):
    k = 0
    r = 1
    for v in x:
        r *= comb(k + v, v)
        k += v
    return r


def count_mono(n, q):
    # Positions of the five gaps are free. The first positive crossing is at 0.
    # Subsequent cumulative heights are independent residues.
    accepted = total = 0
    profiles = 0
    for tail in compositions(n - 1, q):
        v = (1 + tail[0], *tail[1:])
        m = multinomial(tail)
        total += m
        if axis_pass(dict(enumerate(v)), q):
            accepted += m
            profiles += 1
    assert total == q ** (n - 1)
    return dict(
        extremes=n,
        opposite_magnitude=q,
        assignments=total,
        units=accepted,
        profiles=profiles,
    )


def main():
    checks = []
    for q in (2, 3, 4, 6):
        for e in (-1, 1):
            for weights in product(range(-2, 3), repeat=q):
                if sum(weights) != e:
                    continue
                actual = axis_pass(dict(enumerate(weights)), q)
                expected = sum(n * n for n in weights) == 1
                assert actual == expected
            checks.append([q, e])
    return dict(
        small_order_parseval=checks, monotone_six=[count_mono(6, 5), count_mono(6, 7)]
    )


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
