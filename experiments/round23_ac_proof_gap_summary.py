"""Verify the complete residue sets and their integer gap consequences."""

from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / "results"


def receipt(part):
    return json.loads((ROOT / ("round23_ac_proof_" + part + ".json")).read_bytes())


def main():
    reports = []
    for who in ("primary", "independent"):
        rows = {}
        for stage in receipt("odd_" + who)["stages"]:
            d = stage["period"]
            rows[d] = {(s, z % d, z // d, o) for s, z, o in stage["passing"]}
        for key in ("gap_", "gap_large_"):
            for stage in receipt(key + who):
                rows[stage["period"]] = set(
                    map(tuple, stage["collapsing"] + stage["exceptional"])
                )
        retest = receipt("gap_charge_" + who)
        assert {r["period"] for r in retest["controls"]} == set(rows)
        for r in retest["exceptional"]:
            assert r["charge"] == -2
            if not r["passing"]:
                rows[r["period"]].discard(("++-", r["first"], r["second"], 1))
        counts = []
        for d, cells in sorted(rows.items()):
            expected = {
                (s, x, y, o)
                for s in ("++-", "+-+", "-++")
                for x, y, o in product(range(d), range(d), range(2))
                if (s[0] != s[1] and x == 0) or (s[1] != s[2] and y == 0)
            }
            assert cells == expected and len(cells) == 8 * d - 2
            counts.append([d, 6 * d * d, len(cells)])
        reports.append(counts)
    assert reports[0] == reports[1]
    factors = [12, 5, 7, 11, 13, 17, 19]
    assert all(gcd(x, y) == 1 for i, x in enumerate(factors) for y in factors[:i])
    assert all(any(a % d == 0 for a in factors) for d, _, _ in reports[0])
    assert all(a in {r[0] for r in reports[0]} for a in factors)
    M = prod(factors)
    partitions = [
        prod(a for a, yes in zip(factors, mask) if yes)
        for mask in product((0, 1), repeat=len(factors))
    ]
    assigned = min((v + M // v, min(v, M // v), max(v, M // v)) for v in partitions)
    bounds = min(
        (v + M // v, v, M // v)
        for v in range(1, isqrt(M) + 1)
        if M % v == 0 and all(v % d == 0 or (M // v) % d == 0 for d, _, _ in reports[0])
    )
    assert bounds == assigned
    return dict(
        period_full_and_admissible_counts=reports[0],
        single_gap_multiple=M,
        alternating_minimum_absolute_gap_sum=bounds[0],
        arithmetic_attaining_pair=list(bounds[1:]),
        alternating_minimum_radius=bounds[0] + 3,
        single_sign_change_radius_lower_bound=(M + 5) // 2,
    )


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
