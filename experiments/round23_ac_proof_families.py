"""Checkpoint residue families, with a second graph builder and test executable."""

from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import argparse, json, subprocess


def patterns(n):
    for letters in product("+-", repeat=n):
        s = "".join(letters)
        rev = "".join("+" if c == "-" else "-" for c in s[::-1])
        if s.count("+") * 2 > n or (s.count("+") * 2 == n and s <= rev):
            yield s


def cases(n, d):
    return list(product(patterns(n), range(d ** (n - 1)), range(2)))


def lift(previous, d):
    rows = []
    for r in previous:
        if not r["passing"]:
            continue
        s = r["signs"]
        base = r["period"]
        div = d // base
        assert d == base * div
        v = r["residue"]
        coords = []
        for _ in s[1:]:
            coords.append(v % base)
            v //= base
        for inc in product(range(div), repeat=len(coords)):
            z = sum((a + b * base) * d**i for i, (a, b) in enumerate(zip(coords, inc)))
            rows.append((s, z, r["orientation"]))
    return rows


def run(exe, folder, jobs, d, n, mod, threads, mode=None):
    folder.mkdir(parents=True, exist_ok=True)

    def one(job):
        s, r, o = job
        name = f"{s}_{r}_{o}.json"
        path = folder / name
        if path.exists():
            return json.loads(path.read_bytes())
        args = [exe, s, str(d), str(r), str(o), str(min(n, 3)), str(mod)]
        if mode:
            args.append(mode)
        ans = json.loads(subprocess.check_output(args))
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(ans))
        tmp.replace(path)
        return ans

    with ThreadPoolExecutor(max_workers=threads) as pool:
        return list(pool.map(one, jobs))


def summarize(rows):
    return dict(
        tested=len(rows),
        passing=[
            {k: r[k] for k in ("signs", "residue", "orientation")}
            | {"charges": sorted(a[0] for a in r["passing"])}
            for r in rows
            if r["passing"]
        ],
    )


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument(
        "stage", choices=["two", "three", "four", "six", "six-monotone"]
    )
    parser.add_argument("exe")
    parser.add_argument("scratch", type=Path)
    parser.add_argument("workers", type=int)
    parser.add_argument("--independent", action="store_true")
    args = parser.parse_args()
    n = {"two": 2, "three": 3, "four": 4, "six": 6, "six-monotone": 6}[args.stage]
    period = {2: 4, 3: 4, 4: 3, 6: 2}[n]
    jobs = cases(n, period)
    if n == 2:
        jobs = [x for x in jobs if x[0] == "++"]
    if args.stage == "six-monotone":
        jobs = [x for x in jobs if x[0] == "++++++"]
    exe = args.exe
    impl = "independent" if args.independent else "primary"
    folder = args.scratch / f"{impl}_{n}"
    mod = 6 if n == 6 else 11 if args.independent else 7
    baseline = run(exe, folder / str(period), jobs, period, n, mod, args.workers)
    doc = {
        "stage": args.stage,
        "implementation": impl,
        "period": period,
        "base": summarize(baseline),
    }
    if n == 4 or args.stage == "six-monotone":
        d = period * 2
        mod = 11 if args.independent else 7
        # Use the union of initial survivors if different necessary filters
        # leave different cells. Here all published base charge decisions agree.
        todo = lift(baseline, d)
        extra = run(exe, folder / str(d), todo, d, n, mod, args.workers)
        doc["refined_period"] = d
        doc["refined"] = summarize(extra)
    print(json.dumps(doc, indent=2))


if __name__ == "__main__":
    main()
