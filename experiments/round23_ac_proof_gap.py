"""Odd-period gap restrictions for a mixed three-extreme fixed wing."""

from pathlib import Path
import argparse
import json
from round23_ac_proof_low import grouped_stage


def main(exe, folder, workers, independent, large):
    ans = []
    for d in ((13, 17, 19) if large else (3, 5, 7, 11)):
        cells = {
            (s, d, z, o): [-2]
            for s in ("++-", "+-+", "-++")
            for z in range(d * d)
            for o in range(2)
        }
        passing = grouped_stage(
            exe,
            cells,
            folder / str(d),
            11 if independent else 7,
            workers,
            min_extremes=8,
        )
        usual = []
        exceptional = []
        for s, _, z, o in sorted(passing):
            x, y = z % d, z // d
            if (s[0] != s[1] and not x) or (s[1] != s[2] and not y):
                usual.append([s, x, y, o])
            else:
                exceptional.append([s, x, y, o])
        ans.append(
            dict(period=d, tested=len(cells), collapsing=usual, exceptional=exceptional)
        )
    return ans


if __name__ == "__main__":
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("exe")
    p.add_argument("folder", type=Path)
    p.add_argument("workers", type=int)
    p.add_argument("--independent", action="store_true")
    p.add_argument("--large", action="store_true")
    a = p.parse_args()
    print(
        json.dumps(main(a.exe, a.folder, a.workers, a.independent, a.large), indent=2)
    )
