"""Replay the five four-extreme projections with the independent automaton."""

import json
import subprocess
import sys


def main(exe):
    cases = [
        ("++-+", 41, 1),
        ("++-+", 181, 1),
        ("+-++", 146, 0),
        ("+-++", 41, 1),
        ("+-++", 181, 1),
    ]
    return [
        json.loads(
            subprocess.check_output(
                [exe, s, "6", str(z), str(o), "3", "6", "projection"]
            )
        )
        for s, z, o in cases
    ]


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1]), indent=2))
