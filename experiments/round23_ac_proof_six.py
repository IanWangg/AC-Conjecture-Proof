"""Check the six-letter high-charge cells with independent automata."""

from concurrent.futures import ThreadPoolExecutor
import argparse
import json
from pathlib import Path
import subprocess

from round23_ac_proof_distribution import check
from round23_ac_proof_families import cases, lift, run, summarize


def staged(primary, independent, flow, folder, workers):
    groups = []
    for label, exe in [("primary", primary), ("independent", independent)]:
        f = folder / label
        base = run(exe, f / "2", cases(6, 2), 2, 6, 6, workers)
        high = [r for r in base if r["signs"].count("+") >= 5 and r["passing"]]

        def profile(r):
            s, k, o = r["signs"], r["residue"], r["orientation"]
            if label == "primary":
                charges = check(flow, s, 2, k, o)["charges"]
            else:
                result = json.loads(
                    subprocess.check_output(
                        [exe, s, "2", str(k), str(o), "3", "6", "distribution"]
                    )
                )
                charges = sorted(x[0] for x in result["passing"])
            return dict(signs=s, period=2, residue=k, orientation=o, passing=charges)

        with ThreadPoolExecutor(workers) as threads:
            profiles = list(threads.map(profile, high))
        lifted = run(
            exe,
            f / "4",
            lift(profiles, 4),
            4,
            6,
            7 if label == "primary" else 11,
            workers,
        )
        groups.append(summary(label, base, profiles, lifted))
    assert groups[0]["profile_passes"] == groups[1]["profile_passes"]
    return groups


def summary(label, base, profiles, lifted):
    fields = ["signs", "residue", "orientation", "passing"]
    return dict(
        implementation=label,
        period_two=[
            dict(
                charge=A,
                tested=sum(2 * r["signs"].count("+") - 6 == A for r in base),
                passes=sum(
                    2 * r["signs"].count("+") - 6 == A and bool(r["passing"])
                    for r in base
                ),
            )
            for A in (0, 2, 4, 6)
        ],
        profile_tested=len(profiles),
        profile_passes=sorted(
            [{k: r[k] for k in fields} for r in profiles if r["passing"]],
            key=lambda r: (r["signs"], r["residue"], r["orientation"]),
        ),
        period_four=summarize(lifted),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("primary")
    p.add_argument("independent")
    p.add_argument("flow")
    p.add_argument("scratch", type=Path)
    p.add_argument("workers", type=int)
    args = p.parse_args()
    print(
        json.dumps(
            staged(
                args.primary, args.independent, args.flow, args.scratch, args.workers
            ),
            indent=2,
        )
    )
