"""Manufacture a shared word before testing the period-four and period-six flow masks."""

import json
import subprocess
import sys
from round23_ac_proof_distribution import check


def inverse(w):
    return w[::-1].swapcase()


def reduce(w):
    out = []
    for t in w:
        if out and t == out[-1].swapcase():
            out.pop()
        else:
            out.append(t)
    return "".join(out)


def value(u, t):
    return t + t + u + inverse(t) + inverse(u) + inverse(t)


def main(flow, exe):
    result = []
    for A in (2, 6, 8):
        X = "a" * A
        Y = "baBaB" if A == 2 else "Ba" * (A - 2) + "B"
        P = "AbaBB"
        Q = reduce(inverse(value("b", X)) + P + value("a", Y))
        canonical = "+" * A
        expected = 1 - A
        a = check(flow, canonical, 2, 0, 0, 3, Q)
        b = json.loads(
            subprocess.check_output(
                [exe, canonical, "2", "0", "0", "3", "6", "distribution", "custom=" + Q]
            )
        )
        assert expected in a["charges"] and expected in [x[0] for x in b["passing"]]
        result.append(
            dict(
                left=X,
                right=Y,
                abstract="ttuTUT",
                P=P,
                Q=Q,
                A=A,
                C=expected,
                primary=True,
                independent=True,
            )
        )
    return result


if __name__ == "__main__":
    print(json.dumps(main(*sys.argv[1:]), indent=2))
