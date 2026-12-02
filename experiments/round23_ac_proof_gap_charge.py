"""Retest exceptional gap cells with the exact gap-period charge modulus."""

import json
import subprocess
import sys
from round23_ac_proof_controls import inverse, reduce, value


def ordered_charges(exe, d, y, custom=None):
    args = [exe, "++-", str(d), str(y * d), "1", "8", str(d)]
    if custom is not None:
        # The extra argument enables signed-letter counters. These counters
        # implement an additional necessary condition on pure-power cores.
        args.extend(["counts", "custom=" + custom])
    return [z[0] for z in json.loads(subprocess.check_output(args))["passing"]]


def main(exe):
    rows = []
    controls = []
    for d in (3, 4, 5, 7, 11, 12, 13, 17, 19):
        for y in sorted({d - 2} | ({2} if d == 3 else set())):
            rows.append(
                dict(
                    period=d,
                    first=0,
                    second=y,
                    charge=-2,
                    passing=-2 in ordered_charges(exe, d, y),
                )
            )
        # X has two internal gaps 0,-2 at every period. The opposite
        # word has eight extreme letters and signed charge -2.
        X, Y, P = "aaBBA", "babab" + "aB" * 5, "aaBAb"
        L, R = inverse(value("b", X)), inverse(value("a", Y))
        Q = reduce(inverse(L) + P + R)
        assert -2 in ordered_charges(exe, d, d - 2, Q)
        controls.append(dict(period=d, Q=Q))
    return dict(exceptional=rows, controls=controls)


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1]), indent=2))
