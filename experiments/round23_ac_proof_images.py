"""Test period-six and period-twelve projections of all remaining six-extreme cells."""

from concurrent.futures import ThreadPoolExecutor
import argparse
import json
from pathlib import Path
import subprocess
from round23_ac_proof_phases import phases, check_case, mark

ROOT = Path(__file__).resolve().parents[1]
MARKINGS = [
    (
        [13, 0, 1, 10, 2, 15, 3, 5, 4, 6, 9, 7, 8, 14, 11, 12],
        [0, 7, 9, 1, 12, 2, 10, 3, 4, 5, 6, 13, 14, 8, 11, 15],
    ),
    ([0, 1, 3, 2], [1, 2, 3, 0]),
    (
        [7, 0, 1, 2, 9, 3, 5, 4, 13, 6, 8, 14, 10, 11, 12],
        [1, 12, 0, 10, 2, 13, 3, 14, 4, 5, 6, 7, 8, 9, 11],
    ),
    ([2, 6, 4, 7, 9, 0, 8, 3, 5, 1], [6, 2, 9, 1, 4, 7, 5, 0, 8, 3]),
    ([2, 6, 9, 0, 11, 7, 8, 3, 10, 5, 1, 4], [1, 7, 4, 5, 3, 2, 11, 6, 9, 8, 0, 10]),
]
MIXED = ([0, 1, 3, 4, 2], [1, 2, 0, 3, 4])


def project(s, z, d):
    out = []

    def push(a, k):
        if out and out[-1][0] == a:
            k += out.pop()[1]
        if a == "b":
            k %= d
        if k:
            out.append((a, k))

    for j, c in enumerate(s):
        push("a", 1 if c == "+" else -1)
        if j < len(s) - 1:
            push("b", z % 12)
            z //= 12
    lead = out.pop(0)[1] if out and out[0][0] == "b" else 0
    trail = out.pop()[1] if out and out[-1][0] == "b" else 0
    w = "".join(
        (
            (a if k > 0 else a.upper()) * abs(k)
            if a == "a" or k <= d // 2
            else "B" * (d - k)
        )
        for a, k in out
    )
    return w, lead, trail


def words():
    stages = json.loads((ROOT / "results/round23_ac_proof_low.json").read_text())
    cells = {}
    for stage in stages:
        for k, cs in stage["remaining"]:
            cells.setdefault(tuple(k), set()).update(cs)
    return cells


def case_list(cells):
    return sorted(
        {(d, o, project(s, r, d)[0]) for s, _, r, o in cells for d in (6, 12)}
    )


def solve(exe, sym, folder, workers):
    folder.mkdir(parents=True, exist_ok=True)
    cells = words()
    marks = [mark(*pair) for pair in MARKINGS]

    def one(job):
        d, o, X = job
        base = folder / f"{d}_{o}_{X}.json"
        if not base.exists():
            out = subprocess.check_output([exe, str(d), str(o), X])
            tmp = base.with_suffix(".tmp")
            tmp.write_bytes(out)
            tmp.replace(base)
        result = json.loads(base.read_text())
        ind = base.with_suffix(".check")
        if not ind.exists():
            script = Path(__file__).with_name("round23_ac_proof_verify_images.py")
            out = subprocess.check_output(["python3", "-B", script, str(o), X, str(d)])
            tmp = ind.with_suffix(".verifytmp")
            tmp.write_bytes(out)
            tmp.replace(ind)
        checker = json.loads(ind.read_text())
        assert result["rows"] == checker["rows"]
        passing = []
        for row in result["rows"]:
            if row["passing"]:
                C = row["charge"]
                assert abs(C) == 1
                assert row["passing"] == [["", chr(48 + C % d)]]
                passing.append(C)
        decisions = []
        for C, E, p in phases(d, X, o, passing):
            hit = check_case(X, o, C, E, p, d, marks)
            if not hit:
                args = [sym, "--one", str(d), str(o), X, str(C), str(E), str(p)]
                if subprocess.check_output(args, text=True).strip() == "excluded":
                    hit = {"mixed": True}
            decisions.append(dict(C=C, E=E, p=p, **hit))
        return dict(
            order=d,
            orientation=o,
            X=X,
            vertices=result["vertices"],
            independent_vertices=checker["vertices"],
            projected=result["rows"],
            phases=decisions,
        )

    with ThreadPoolExecutor(workers) as pool:
        tests = list(pool.map(one, case_list(cells)))
    possible = {
        (t["order"], t["orientation"], t["X"]): {
            (r["C"], r["E"], r["p"]) for r in t["phases"] if len(r) == 3
        }
        for t in tests
    }
    final = []
    for (s, _, z, o), cs in sorted(cells.items()):
        x, i, j = project(s, z, 12)
        v, k, l = project(s, z, 6)
        # p,E below refer to the RAW opposite word before normalizing the
        # extra b-ends of the fixed projection; they are residues modulo 12.
        keep = []
        for C in sorted(cs):
            for E in range(12):
                for p in range(12):
                    if (C, (E - i - j) % 12, (p - i) % 12) in possible[12, o, x] and (
                        C,
                        (E - k - l) % 6,
                        (p - k) % 6,
                    ) in possible[6, o, v]:
                        keep.append([C, E, p])
        if keep:
            final.append(dict(signs=s, residue=z, orientation=o, raw_right_phases=keep))
    return dict(
        markings=marks,
        mixed=MIXED,
        tests=tests,
        cells_tested=len(cells),
        remaining=final,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("graph")
    p.add_argument("mixed")
    p.add_argument("scratch", type=Path)
    p.add_argument("workers", type=int)
    a = p.parse_args()
    print(json.dumps(solve(a.graph, a.mixed, a.scratch, a.workers), indent=2))
