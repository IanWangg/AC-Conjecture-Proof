"""Checkpoint the universal opposite-wing calculation, one prefix per file."""

from pathlib import Path
from itertools import product
import json, sys, subprocess, os
from concurrent.futures import ThreadPoolExecutor


def main():
    exe, n, folder, threads = sys.argv[1:5]
    mode = sys.argv[5] if len(sys.argv) > 5 else "--prefix"
    assert mode in ("--shell", "--prefix")
    p = Path(folder)
    p.mkdir(exist_ok=True, parents=True)
    prefixes = ["-"] + [
        "".join(w)
        for w in product("abAB", repeat=4)
        if w[0] in "aA" and all(x != y.swapcase() for x, y in zip(w, w[1:]))
    ]

    def run(task):
        orient, prefix = task
        dest = p / f"{orient}_{prefix}.json"
        if dest.exists():
            return json.loads(dest.read_text())
        args = [exe, n, str(orient), str(dest.with_suffix(".words")), mode, prefix]
        line = subprocess.check_output(args, env=dict(os.environ, OMP_NUM_THREADS="1"))
        data = dict(json.loads(line), orientation=orient, prefix=prefix)
        tmp = dest.with_suffix(".tmp")
        tmp.write_text(json.dumps(data))
        tmp.rename(dest)
        return data

    with ThreadPoolExecutor(max_workers=int(threads)) as pool:
        rows = list(pool.map(run, product(range(2), prefixes)))
    print(
        json.dumps(
            dict(
                radius=int(n),
                mode=mode,
                totals=[
                    dict(
                        fixed=sum(r["fixed"] for r in rows if r["orientation"] == o),
                        passing=sum(
                            r["passing"] for r in rows if r["orientation"] == o
                        ),
                    )
                    for o in range(2)
                ],
                shards=rows,
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
