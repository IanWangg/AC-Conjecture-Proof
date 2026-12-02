"""High signed charges with eight extreme letters, checkpointed by gap cell."""

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse
import json
import subprocess
from round23_ac_proof_distribution import check
from round23_ac_proof_families import cases, run, lift, summarize


def base(exe, folder, workers):
    jobs = [r for r in cases(8, 2) if r[0].count("+") >= 7]
    return run(exe, folder, jobs, 2, 8, 6, workers)


def test_profiles(exe, flow, folder, rows, workers, independent):
    folder.mkdir(parents=True, exist_ok=True)

    def task(r):
        s, z, o = r["signs"], r["residue"], r["orientation"]
        f = folder / f"{s}_{z}_{o}.json"
        if f.exists():
            return json.loads(f.read_bytes())
        if independent:
            data = json.loads(
                subprocess.check_output(
                    [exe, s, "2", str(z), str(o), "3", "6", "distribution"]
                )
            )
            charges = sorted(v[0] for v in data["passing"])
        else:
            charges = check(flow, s, 2, z, o)["charges"]
        result = dict(signs=s, period=2, residue=z, orientation=o, passing=charges)
        tmp = f.with_suffix(".tmp")
        tmp.write_text(json.dumps(result))
        tmp.replace(f)
        return result

    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(task, [r for r in rows if r["passing"]]))


def summary(rows, profs, refined):
    return [
        dict(
            charge=A,
            tested=sum(r["signs"].count("+") * 2 - 8 == A for r in rows),
            base_pass=sum(
                r["signs"].count("+") * 2 - 8 == A and bool(r["passing"]) for r in rows
            ),
            after_profile=[
                [r["signs"], r["residue"], r["orientation"], r["passing"]]
                for r in profs
                if r["signs"].count("+") * 2 - 8 == A and r["passing"]
            ],
            period_four=summarize(
                [r for r in refined if r["signs"].count("+") * 2 - 8 == A]
            ),
        )
        for A in (6, 8)
    ]


def main():
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("exe")
    p.add_argument("flow")
    p.add_argument("folder", type=Path)
    p.add_argument("--mode", choices=["high", "three", "four"], default="high")
    p.add_argument("workers", type=int)
    p.add_argument("--independent", action="store_true")
    args = p.parse_args()
    f = args.folder
    if args.mode == "three":
        jobs = [("++++++++", z, o) for z in range(3**7) for o in range(2)]
        rows = run(
            args.exe,
            f / "three",
            jobs,
            3,
            8,
            11 if args.independent else 7,
            args.workers,
        )
        print(json.dumps(summarize(rows), indent=2))
        return
    if args.mode == "four":
        jobs = [r for r in cases(8, 2) if r[0].count("+") == 6]
        rows = run(args.exe, f / "fourbase", jobs, 2, 8, 6, args.workers)
        profs = test_profiles(
            args.exe,
            args.flow,
            f / "fourprofiles",
            rows,
            args.workers,
            args.independent,
        )
        print(
            json.dumps(
                dict(
                    base=summarize(rows),
                    after_profile=[r for r in profs if r["passing"]],
                ),
                indent=2,
            )
        )
        return
    rows = base(args.exe, f / "2", args.workers)
    profs = test_profiles(
        args.exe, args.flow, f / "profiles", rows, args.workers, args.independent
    )
    refined = run(
        args.exe,
        f / "4",
        lift(profs, 4),
        4,
        8,
        11 if args.independent else 7,
        args.workers,
    )
    print(json.dumps(summary(rows, profs, refined), indent=2))


if __name__ == "__main__":
    main()
