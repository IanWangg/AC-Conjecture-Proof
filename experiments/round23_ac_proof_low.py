"""Checkpoint the low-charge six-extreme calculation through periods 2,3,4,6,12."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from itertools import product
import json
from math import lcm
from pathlib import Path
import subprocess

from round23_ac_proof_distribution import check
from round23_ac_proof_families import cases


def combine(left, right):
    if not left or not right:
        return {}
    d = next(iter(left))[1]
    e = next(iter(right))[1]
    full = lcm(d, e)
    digit = {(i % d, i % e): i for i in range(full)}
    grouped = defaultdict(list)
    for (s, _, v, o), charges in right.items():
        grouped[s, o].append((v, set(charges)))
    out = {}
    for (s, _, v, o), charges in left.items():
        for w, other in grouped[s, o]:
            common = sorted(other.intersection(charges))
            if not common:
                continue
            a, b, z = v, w, 0
            for i in range(len(s) - 1):
                term = digit.get((a % d, b % e))
                if term is None:
                    break
                z += term * full**i
                a //= d
                b //= e
            else:
                out[s, full, z, o] = common
    return out


def inverse_square(s, d, v):
    # Normal form of the left word in Z(a) * C_d(b), modulo stable ends.
    syllables = []

    def push(axis, k):
        if syllables and syllables[-1][0] == axis:
            k += syllables.pop()[1]
        if axis == "b":
            k %= d
        if k:
            syllables.append((axis, k))

    for i, c in enumerate(s):
        push("a", 1 if c == "+" else -1)
        if i < len(s) - 1:
            push("b", v % d)
            v //= d
    if syllables and syllables[0][0] == "b":
        syllables.pop(0)
    if syllables and syllables[-1][0] == "b":
        syllables.pop()
    return syllables == [("a", 2)]


def everyone(d):
    return {
        (s, d, r, o): [1 - (2 * s.count("+") - 6), -1 - (2 * s.count("+") - 6)]
        for s, r, o in cases(6, d)
        if s.count("+") < 5
    }


def subdivide(cells, target):
    out = {}
    for (s, d, r, o), charges in cells.items():
        choices = []
        for _ in s[1:]:
            choices.append(range(r % d, target, d))
            r //= d
        for xs in product(*choices):
            out[s, target, sum(j * target**i for i, j in enumerate(xs)), o] = charges
    return out


def grouped_stage(exe, cells, folder, mod, workers, min_extremes=3):
    if not cells:
        return {}
    keys = sorted(cells)
    text = "".join("%s %d %d %d\n" % k for k in keys)
    labels = subprocess.check_output(
        [exe, "--keys"], input=text, text=True
    ).splitlines()
    assert len(labels) == len(keys)
    by_graph = defaultdict(list)
    for k, label in zip(keys, labels):
        by_graph[(k[0].count("+"), label)].append(k)
    folder.mkdir(parents=True, exist_ok=True)

    def task(group):
        s, d, r, o = group[0]
        path = folder / f"{s}_{r}_{o}.json"
        if path.exists():
            a = json.loads(path.read_text())
        else:
            a = json.loads(
                subprocess.check_output(
                    [exe, s, str(d), str(r), str(o), str(min_extremes), str(mod)]
                )
            )
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(a))
            tmp.replace(path)
        charges = {p[0] for p in a["passing"]}
        return [(k, sorted(charges.intersection(cells[k]))) for k in group]

    with ThreadPoolExecutor(workers) as pool:
        return {
            k: cs
            for block in pool.map(task, by_graph.values())
            for k, cs in block
            if cs
        }


def charge_counts(cells):
    counts = Counter(2 * k[0].count("+") - 6 for k in cells)
    return [counts[0], counts[2]]


def row(
    impl, two, profile, three, four, six_input, six, nonsquare, twelve_input, twelve
):
    return dict(
        implementation=impl,
        charges=[0, 2],
        period_two=charge_counts(two),
        after_profile=charge_counts(profile),
        period_three=charge_counts(three),
        period_four=charge_counts(four),
        period_six_input=charge_counts(six_input),
        period_six=charge_counts(six),
        after_projected_square=charge_counts(nonsquare),
        period_twelve_input=charge_counts(twelve_input),
        period_twelve=charge_counts(twelve),
        remaining=[[list(k), v] for k, v in sorted(twelve.items())],
    )


def calculation(exe, flow, base, workers, independent):
    tag = "independent" if independent else "primary"
    path = base / tag
    mod = 11 if independent else 7

    def stage(v, d, m=mod):
        return grouped_stage(exe, v, path / str(d), m, workers)

    two = stage(everyone(2), 2, 6)
    if independent:
        profile = two
    else:

        def apply(k):
            s, d, r, o = k
            return k, check(flow, s, d, r, o)["charges"]

        with ThreadPoolExecutor(workers) as pool:
            profile = {k: v for k, v in pool.map(apply, two) if v}
    three = stage(everyone(3), 3)
    # Keep the modulo-four subgroup outcomes at the cell level. Charge
    # compatibility with period two is enforced separately in the CRT join.
    four = stage({k: everyone_charges(k[0]) for k in subdivide(profile, 4)}, 4)
    six_input = combine(profile, three)
    six = stage(six_input, 6)
    nonsquare = {k: v for k, v in six.items() if not inverse_square(k[0], 6, k[2])}
    twelve_input = combine(nonsquare, four)
    twelve = stage(twelve_input, 12)
    return row(
        tag, two, profile, three, four, six_input, six, nonsquare, twelve_input, twelve
    )


def everyone_charges(signs):
    A = 2 * signs.count("+") - len(signs)
    return [1 - A, -1 - A]


if __name__ == "__main__":
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("primary")
    p.add_argument("independent")
    p.add_argument("flow")
    p.add_argument("scratch", type=Path)
    p.add_argument("workers", type=int)
    a = p.parse_args()
    print(
        json.dumps(
            [
                calculation(exe, a.flow, a.scratch, a.workers, flag)
                for exe, flag in ((a.primary, False), (a.independent, True))
            ],
            indent=2,
        )
    )
