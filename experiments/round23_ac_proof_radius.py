"""Reconcile both streamed censuses and independently count their domains."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


def counts(radius):
    # paths[n][i][j] counts n-letter reduced words beginning i and ending j.
    paths = [None, [[int(i == j) for j in range(4)] for i in range(4)]]
    for size in range(2, radius + 1):
        paths.append(
            [
                [sum(paths[-1][i][k] for k in range(4) if k != j ^ 2) for j in range(4)]
                for i in range(4)
            ]
        )
    total = 0
    for split in range(radius):
        core = paths[radius - split]
        for i in range(4):
            for j in range(4):
                if i == j ^ 2:
                    continue
                if split:
                    stems = sum(
                        paths[split][k][l]
                        for k in (0, 2)
                        for l in range(4)
                        if l != i ^ 2 and l != j
                    )
                else:
                    stems = int(i % 2 == j % 2 == 0 and radius > 1)
                total += stems * core[i][j]
    assert total % 2 == 0
    return total // 2


def census(exe, root, radius, label, workers):
    shell = radius >= 15
    folder = root / f"{label}s{radius}"
    driver = Path(__file__).with_name("round23_ac_proof_shards.py")
    report = json.loads(
        subprocess.check_output(
            [
                sys.executable,
                "-B",
                driver,
                exe,
                str(radius),
                folder,
                str(workers),
                "--shell" if shell else "--prefix",
            ]
        )
    )
    totals = report["totals"]
    expected = counts(radius) if shell else sum(counts(i) for i in range(1, radius + 1))
    assert all(row["fixed"] == expected for row in totals)
    surviving = []
    for r in report["shards"]:
        words = (
            (folder / f"{r['orientation']}_{r['prefix']}.words")
            .read_text()
            .splitlines()
        )
        assert r["passing"] == len(words)
        surviving.extend((r["orientation"], w) for w in words)
    assert len(set(surviving)) == len(surviving)
    source = root / f"{label}{radius}_passing.txt"
    source.write_text("".join(f"{i} {w}\n" for i, w in sorted(surviving)))
    # At radius ten the same pass is used as the base case, without refinement.
    if radius > 10:
        refined = subprocess.check_output([exe, "--refine", "10", source], text=True)
    else:
        refined = source.read_text()
    return dict(
        radius=radius,
        shell=shell,
        fixed_per_orientation=expected,
        preliminary=sorted(surviving),
        refined=sorted(refined.splitlines()),
    )


def main():
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("primary")
    p.add_argument("independent")
    p.add_argument("scratch", type=Path)
    p.add_argument("workers", type=int)
    p.add_argument("radii", type=int, nargs="+")
    args = p.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=True)
    os.environ["OMP_NUM_THREADS"] = "1"
    rows = []
    for radius in args.radii:
        a = census(args.primary, args.scratch, radius, "p", args.workers)
        b = census(args.independent, args.scratch, radius, "v", args.workers)
        assert a == b, (a, b)
        rows.append(a)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
