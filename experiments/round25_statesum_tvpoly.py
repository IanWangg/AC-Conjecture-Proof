#!/usr/bin/env python3
"""Write state-sum polynomials of test polyhedra as Singular polynomials.
usage: round25_statesum_tvpoly.py m out.sing [--E]"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import ABALONE, BING, Y7, Labels, Poly, statesum_poly
from round25_statesum_fqwdata import disks_of, rows
from round25_statesum_singular import fmt


def test_polyhedra(maxn=5):
    out = [("abalone", ABALONE), ("Bing", BING), ("Y7", Y7())]
    want = {"1.1.2", "2.1.1", "2.1.13", "3.1.1", "3.4.14", "4.1.1", "4.9.35", "5.28.136", "5.1.1"}
    for n in range(1, maxn + 1):
        for r in rows(n):
            if r["surface"] in want:
                out.append((r["surface"] + ("" if r["contractible"] == "Y" else "_NONCONTR"), disks_of(r)))
    return out


if __name__ == "__main__":
    m = int(sys.argv[1])
    with_E = "--E" in sys.argv
    lab = Labels(m, with_E=with_E)
    with open(sys.argv[2], "w") as f:
        names = []
        for name, d in test_polyhedra():
            P = Poly(d)
            pol = statesum_poly(P, lab)
            nm = "TV_" + name.replace(".", "_")
            names.append(nm)
            f.write(f"poly {nm} = {fmt(pol, lab.names)};\n")
        f.write("list TVNAMES = " + ",".join(f'"{n}"' for n in names) + ";\n")
        f.write("list TVS = " + ",".join(names) + ";\n")
    print(names)
