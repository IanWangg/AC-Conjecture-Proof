#!/usr/bin/env python3
"""Round 36 `orbifold`: T-classes among the classes of a given tw in a --dumptw file, with their members' vertex
counts and representatives (tests the orbifold Matveev conjecture: polyhedra with >= 2 vertices and homeomorphic
orbifolds O(P) are T-equivalent).  Uses round35_stable_mm (T,Tinv BFS with --dump) like round35_stable_tclasses.py.

  python3 -B round36_orbifold_tclass.py MM LT_FILE CAP --tw 1 [--scratch DIR] [--reps OUT]
"""
import argparse
import os
import subprocess
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round35_stable_tclasses import write_slot  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mm")
    ap.add_argument("lt")
    ap.add_argument("cap", type=int)
    ap.add_argument("--tw", type=int, default=1)
    ap.add_argument("--scratch", default=".")
    ap.add_argument("--reps", default=None)
    ap.add_argument("--members", default=None, help="write 'Tclass tw V code' for every listed class")
    ap.add_argument("--pass", dest="passf", default=None,
                    help="lt file of cascade passes (round36_orbifold_mm --out): report passes per T-class")
    a = ap.parse_args()
    codes, Vs = [], []
    for ln in open(a.lt):
        p = ln.split()
        if p and int(p[0]) == a.tw:
            codes.append(" ".join(p[2:]))
            Vs.append(int(p[1]))
    pos = {c: i for i, c in enumerate(codes)}
    comp = [-1] * len(codes)
    info = []
    slot = os.path.join(a.scratch, "tcl_start.txt")
    dump = os.path.join(a.scratch, "tcl_dump.txt")
    for i, c in enumerate(codes):
        if comp[i] >= 0:
            continue
        k = len(info)
        if Vs[i] < 2:  # no T or T^-1 move applies to a 1-vertex polyhedron at caps >= 2 only via T^-1 from 3
            pass
        write_slot(slot, "S", c)
        r = subprocess.run([a.mm, "search", slot, "S", str(a.cap), "T,Tinv", "--dump", dump],
                           capture_output=True, text=True, check=True)
        size = 0
        minV = 99
        for ln in open(dump):
            size += 1
            minV = min(minV, int(ln.split()[0]))
            j = pos.get(ln.strip())
            if j is not None:
                comp[j] = k
        assert comp[i] == k
        info.append((size, minV, c))
    groups = defaultdict(list)
    for j, k in enumerate(comp):
        groups[k].append(Vs[j])
    print("%s: %d classes with tw = %d fall into %d T-classes (T-cap %d)" % (a.lt, len(codes), a.tw, len(info), a.cap))
    for k in sorted(groups, key=lambda x: -len(groups[x])):
        size, minV, c = info[k]
        print("  T-class %d: %d listed members, V of members %s; T-component at cap %d has %d polyhedra, least V %d"
              % (k, len(groups[k]), dict(sorted(Counter(groups[k]).items())), a.cap, size, minV))
    if a.members:
        with open(a.members, "w") as f:
            for j, c in enumerate(codes):
                f.write("%d %d %d %s\n" % (comp[j], a.tw, Vs[j], c))
    if a.passf:
        passes = set(" ".join(ln.split()[2:]) for ln in open(a.passf) if ln.split() and int(ln.split()[0]) == a.tw)
        npass = Counter(comp[j] for j, c in enumerate(codes) if c in passes)
        mixed = [k for k in groups if 0 < npass.get(k, 0) < len(groups[k])]
        print("cascade passes: %d listed classes in %d T-classes; T-classes mixing passes and failures: %d"
              % (sum(npass.values()), len(npass), len(mixed)))
    if a.reps:
        with open(a.reps, "w") as f:
            for k in sorted(groups, key=lambda x: -len(groups[x])):
                f.write("%d %d %s\n" % (a.tw, info[k][1], info[k][2]))


if __name__ == "__main__":
    main()
