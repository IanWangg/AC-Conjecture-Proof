#!/usr/bin/env python3
"""Round 33 `stable`: cross-check of the C++ engine round33_stable_mm against Round 32's Python move code.

For each test polyhedron: the canonical code and, for every move kind (T, N, L, Tinv, Ninv, Linv), the set of
canonical codes of all neighbours are computed by round32_stable_moves (forward_moves / inverse_moves / canon)
and by the C++ binary (mode `neigh`); the sets must be identical.  Also run on random polyhedra obtained by
random move sequences.

  python3 -B round33_stable_mmcheck.py MMBINARY SCRATCHDIR [--random 30]
"""
import json
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from round32_stable_moves import (poly_from_faces, canon, forward_moves, inverse_moves)  # noqa: E402
from round33_stable_export import write_poly  # noqa: E402


def flat(c):
    out = [c[0]]
    k = 1
    while isinstance(c[k], tuple):
        out += list(c[k])
        k += 1
    return out + list(c[k:])


def py_neigh(P):
    res = {}
    for k in ('T', 'N', 'L'):
        res[k] = set(tuple(flat(canon(Q))) for _, Q in forward_moves(P, k))
    for k in ('Tinv', 'Ninv', 'Linv'):
        res[k] = set(tuple(flat(canon(Q))) for _, Q in inverse_moves(P, k))
    return res


def cpp_neigh(mm, fn, name):
    out = subprocess.run([mm, "neigh", fn, name], capture_output=True, text=True, check=True).stdout.split("\n")
    res = {}
    i = 0
    while i < len(out) and out[i].strip():
        k, n, d = out[i].split()
        d = int(d)
        res[k] = set(tuple(map(int, out[i + 1 + j].split())) for j in range(d))
        i += 1 + d
    return res


def main():
    mm, scr = sys.argv[1], sys.argv[2]
    nrand = int(sys.argv[sys.argv.index("--random") + 1]) if "--random" in sys.argv else 20
    from round25_statesum_core import ABALONE, BING
    from round25_kingtv_data import FM_Y7
    small = json.load(open(os.path.join(ROOT, "results", "round25_kingtv_small_polyhedra.json")))
    r31 = json.load(open(os.path.join(ROOT, "results", "round31_spines_spines.json")))
    r107s = json.load(open(os.path.join(ROOT, "results", "round32_stable_spines_R107small.json")))["R107small"]["faces"]
    tests = [("abalone", ABALONE), ("Bing", BING), ("V2_2_thick", small[2]["matveev"]), ("Y7", FM_Y7),
             ("C4", r31["C4"]["faces"]), ("R107small", r107s), ("R107", r31["R107"]["faces"])]
    polys = [(nm, poly_from_faces(f)) for nm, f in tests]
    rnd = random.Random(33)
    base = [P for _, P in polys]
    for i in range(nrand):
        P = rnd.choice(base[:6])
        for _ in range(rnd.randint(1, 4)):
            k = rnd.choice(['T', 'N', 'L', 'Tinv', 'Ninv', 'Linv'])
            nb = forward_moves(P, k) if k in ('T', 'N', 'L') else inverse_moves(P, k)
            if nb:
                P = rnd.choice(nb)[1]
            if P.V > 11:
                break
        polys.append(("rand%d" % i, P))
    fn = os.path.join(scr, "mmcheck_polys.txt")
    with open(fn, "w") as f:
        for nm, P in polys:
            write_poly(f, nm, P)
    nbad = 0
    for nm, P in polys:
        c_py = tuple(flat(canon(P)))
        c_cpp = tuple(map(int, subprocess.run([mm, "canon", fn, nm], capture_output=True, text=True,
                                               check=True).stdout.split()))
        a, b = py_neigh(P), cpp_neigh(mm, fn, nm)
        ok = c_py == c_cpp and all(a[k] == b[k] for k in a)
        nbad += not ok
        print("%-11s V=%2d canon %s  %s  %s" % (nm, P.V, "=" if c_py == c_cpp else "DIFFER",
              " ".join("%s:%d/%d%s" % (k, len(a[k]), len(b[k]), "" if a[k] == b[k] else "!") for k in a),
              "OK" if ok else "MISMATCH"), flush=True)
    print("polyhedra checked: %d, mismatches: %d" % (len(polys), nbad))


if __name__ == "__main__":
    main()
