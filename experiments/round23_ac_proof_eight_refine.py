"""Subdivide charge-four profiles and test each distinct marked graph."""

import argparse
import json
from pathlib import Path
from round23_ac_proof_low import grouped_stage, subdivide


def main(exe, receipt, folder, workers, independent):
    source = json.loads(receipt.read_bytes())["after_profile"]
    original = {
        (r["signs"], 2, r["residue"], r["orientation"]): r["passing"] for r in source
    }
    cells = subdivide(original, 4)
    passing = grouped_stage(exe, cells, folder, 11 if independent else 7, workers)
    return dict(
        period=4,
        base=len(original),
        tested=len(cells),
        remaining=[[list(k), v] for k, v in sorted(passing.items())],
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("exe")
    p.add_argument("receipt", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("workers", type=int)
    p.add_argument("--independent", action="store_true")
    args = p.parse_args()
    print(
        json.dumps(
            main(args.exe, args.receipt, args.folder, args.workers, args.independent),
            indent=2,
        )
    )
