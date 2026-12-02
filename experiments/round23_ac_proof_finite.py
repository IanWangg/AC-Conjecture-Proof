"""Reconstruct two degree-six lifts selected after the integral Fox join."""

import json, gzip
from pathlib import Path
from round23_ac_proof_couple import solve
from round23_ac_proof_select import coord

ROOT = Path(__file__).resolve().parents[1]


def main():
    rows = [
        [1, "BAABabABAbaabb", "AbAABaBAbabb"],
        [1, "AbaBBAbabABaBa", "AAbbaBABabaB"],
    ]
    docs = []
    for i, row in enumerate(rows):
        d = solve(row, 6, True)
        ops = d.pop("program")
        name = f"round23_ac_proof_degree6_{i+1}.json.gz"
        (ROOT / "certificates" / name).write_bytes(
            gzip.compress(json.dumps(ops, separators=(",", ":")).encode(), mtime=0)
        )
        docs.append(
            dict(
                row=row,
                degree=6,
                coordinate=coord(row),
                nodes=len(ops),
                certificate=name,
            )
        )
    print(json.dumps(docs, indent=2))


if __name__ == "__main__":
    main()
