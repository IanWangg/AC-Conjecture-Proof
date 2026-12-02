"""Build exact shared deletion words and the proof of the common quotient."""

import gzip, json, sys
from pathlib import Path
from round23_ac_proof_lift import Programs, prepare, mixed, expanded_program
from round23_ac_proof_coset import section

root = Path(__file__).resolve().parents[1]


def save(name, d):
    with open(
        root / "certificates" / ("round23_ac_proof_" + name + ".json.gz"), "wb"
    ) as f:
        f.write(gzip.compress(json.dumps(d, separators=(",", ":")).encode(), mtime=0))


def main():
    p = Programs()
    a, n = section(p)
    ops, ends = p.compact([a])
    cert = dict(cosets=n, program=ops, ends=ends)
    save("section", cert)
    rows = prepare()
    patch = mixed(rows, cert)
    w, e = expanded_program(rows, cert, patch)
    save("wings", dict(program=w, ends=e))
    lens = []
    for t, *args in w:
        lens.append(
            len(args[0])
            if t == "w"
            else lens[args[0]] if t == "i" else sum(lens[j] for j in args)
        )
    print(
        json.dumps(
            dict(
                section_cosets=n,
                section_nodes=len(ops),
                wing_nodes=len(w),
                literal_lengths=[lens[j] for j in e],
                eta="S",
                s=1,
                records=rows,
                mixed_corrections=patch,
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
