#!/usr/bin/env python3
"""Round 35 `stable`: T-classes among the low-twist classes of a component.

T and T^{-1} happen inside a 3-ball in an untwisted region, so they preserve the orbifold O(P) and the group
Gamma(P) (round-35-stable Lemma 1.1).  This script partitions the classes of a given tw in a dump
(round35_stable_mm --dumptw) into T-classes (connected components of the graph of T^{+-1} moves among
polyhedra with at most CAP vertices), by repeated breadth-first searches with the move engine restricted to
T,Tinv (`mm search ... T,Tinv --dump`), and reports, per T-class, its size and the values of a per-class
invariant column read from a homcount file (to check that Gamma-invariants are constant on T-classes).

  python3 -B round35_stable_tclasses.py MM LT_FILE CAP --tw 2 [--hc HCFILE] [--scratch DIR]
"""
import argparse
import os
import subprocess
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode  # noqa: E402


def write_slot(fn, name, code):
    V, partner, perm = decode(code)
    with open(fn, "w") as f:
        f.write("%s %d\n" % (name, V))
        for h in range(4 * V):
            row = [perm[h][s] if s != h % 4 else -1 for s in range(4)]
            f.write("%d %s\n" % (partner[h], " ".join(map(str, row))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mm")
    ap.add_argument("lt")
    ap.add_argument("cap", type=int)
    ap.add_argument("--tw", type=int, default=2)
    ap.add_argument("--hc", default=None)
    ap.add_argument("--scratch", default=".")
    a = ap.parse_args()
    codes = []
    for ln in open(a.lt):
        p = ln.split()
        if p and int(p[0]) == a.tw:
            codes.append(" ".join(p[2:]))
    inv = None
    if a.hc:
        rows = [ln.split() for ln in open(a.hc) if ln.strip()]
        rows = [r for r in rows if int(r[0]) == a.tw]
        inv = {c: (r[3], r[4]) for c, r in zip(codes, rows)}
    pos = {c: i for i, c in enumerate(codes)}
    comp = [-1] * len(codes)
    ncomp = 0
    slot = os.path.join(a.scratch, "tcls_start.txt")
    dump = os.path.join(a.scratch, "tcls_dump.txt")
    for i, c in enumerate(codes):
        if comp[i] >= 0:
            continue
        write_slot(slot, "S", c)
        subprocess.run([a.mm, "search", slot, "S", str(a.cap), "T,Tinv", "--dump", dump],
                       capture_output=True, text=True, check=True)
        for ln in open(dump):
            k = pos.get(ln.strip())
            if k is not None:
                comp[k] = ncomp
        assert comp[i] == ncomp, "start class not found in its own T-component (canonical code mismatch)"
        ncomp += 1
    sizes = Counter(comp)
    print("%s: %d classes with tw = %d fall into %d T-classes (cap %d)" % (a.lt, len(codes), a.tw, ncomp, a.cap))
    vals = defaultdict(set)
    if inv:
        for c, k in zip(codes, comp):
            vals[k].add(inv[c])
    for k, s in sorted(sizes.items(), key=lambda x: -x[1]):
        print("  T-class %d: %d classes%s" % (k, s, ("  invariants %s" % sorted(vals[k])) if inv else ""))
    if inv:
        nonconst = [k for k in vals if len(vals[k]) > 1]
        print("T-classes on which the homcount invariants are not constant: %d" % len(nonconst))


if __name__ == "__main__":
    main()
