"""Mixed three-extreme fixed wing opposite eight or more individual extremes."""

import argparse
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from round23_ac_proof_controls import inverse, reduce, value


def evaluate(exe, folder, jobs, d, modulus, workers):
    folder.mkdir(parents=True, exist_ok=True)

    def test(job):
        signs, gaps, orientation = job
        path = folder / f"{signs}_{gaps}_{orientation}.json"
        if not path.exists():
            row = subprocess.check_output(
                [exe, signs, str(d), str(gaps), str(orientation), "8", str(modulus)]
            )
            json.loads(row)
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(row)
            tmp.replace(path)
        return json.loads(path.read_bytes())

    with ThreadPoolExecutor(workers) as pool:
        return [r for r in pool.map(test, jobs) if -2 in [x[0] for x in r["passing"]]]


def profile(signs, first, second):
    return (
        abs(
            sum(
                (1 if s == "+" else -1) * (-1) ** h
                for s, h in zip(signs, (0, first, first + second))
            )
        )
        == 1
    )


def main(exe, folder, workers, independent):
    modulus = 11 if independent else 7
    P = "AbaBB"
    X = "aabA"
    # Three positive steps, five negative steps, separated to avoid cancellation.
    Y = "babab" + "aB" * 5
    assert Y.count("B") - Y.count("b") == 2
    # value() has area -1; inversion gives the required area +1.
    L, R = inverse(value("b", X)), inverse(value("a", Y))
    Q = reduce(inverse(L) + P + R)
    control = json.loads(
        subprocess.check_output(
            [exe, "++-", "4", "4", "0", "8", str(modulus), "counts", "custom=" + Q]
        )
    )
    assert -2 in [x[0] for x in control["passing"]]
    ans = dict(control=dict(X=X, Y=Y, P=P, Q=Q, eta=inverse("ttuTUT")), stages=[])
    previous = None
    for d in [4, 12]:
        jobs = [
            (s, i + d * j, o)
            for s in ("++-", "+-+", "-++")
            for i in range(d)
            for j in range(d)
            for o in range(2)
            if profile(s, i, j)
            and (previous is None or (s, (i % 4) + 4 * (j % 4), o) in previous)
        ]
        rows = evaluate(exe, folder / str(d), jobs, d, modulus, workers)
        previous = {(r["signs"], r["residue"], r["orientation"]) for r in rows}
        ans["stages"].append(dict(period=d, tested=len(jobs), passing=sorted(previous)))
    return ans


if __name__ == "__main__":
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("exe")
    p.add_argument("folder", type=Path)
    p.add_argument("workers", type=int)
    p.add_argument("--independent", action="store_true")
    a = p.parse_args()
    print(json.dumps(main(a.exe, a.folder, a.workers, a.independent), indent=2))
