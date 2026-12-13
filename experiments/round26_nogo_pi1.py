#!/usr/bin/env python3
"""Round 26 `nogo`: fundamental-group data for the enumerated polyhedra of
round-25-statesum (results/round25_statesum_enum{1,2}.json), to test whether
the characteristic-5 null-sector state sum of round26_nogo_charp.py is a
function of (chi, pi_1).

Writes a GAP script (spanning-tree presentation of each polyhedron, as in
round25_statesum_y7pi1.py) printing, per polyhedron: abelian invariants,
numbers of subgroups of index <= 5 (LowIndexSubgroupsFpGroup), numbers of
epimorphism classes (GQuotients) onto D10, F20 = AGL(1,5), A5, SL(2,5),
PSL(2,7), and the generator/relator counts of SimplifiedFpGroup.

usage: python3 -B experiments/round26_nogo_pi1.py OUT.g OUT.json
       gap -q OUT.g > OUT.txt
       python3 -B experiments/round26_nogo_pi1.py analyse OUT.json OUT.txt
           # joins the GAP data with the characteristic-5 null-sector state sum
           # (round26_nogo_charp.point(30)) and lists the classes on which it varies
       python3 -B experiments/round26_nogo_pi1.py alex OUT.json I,J,...
           # SimplifiedFpGroup (GAP) + Alexander polynomial (Fox calculus) for the
           # listed polyhedra (2-generator 1-relator presentations with H_1 = Z)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_statesum_core import Poly  # noqa: E402


def presentation(P):
    tree, seen, stack = set(), {0}, [0]
    while stack:
        u = stack.pop()
        for e in P.edges:
            a, b = P.vertex_of_end[(e, 0)], P.vertex_of_end[(e, 1)]
            for x, y in ((a, b), (b, a)):
                if x == u and y not in seen:
                    seen.add(y)
                    tree.add(e)
                    stack.append(y)
    free = [e for e in P.edges if e not in tree]
    gen = {e: k + 1 for k, e in enumerate(free)}
    rels = []
    for d in P.disks:
        rels.append([(gen[abs(x)] if x > 0 else -gen[abs(x)]) for x in d if abs(x) in gen])
    return len(free), rels


def gap_word(r):
    if not r:
        return "One(f)"
    return "*".join(f"f.{x}" if x > 0 else f"f.{-x}^-1" for x in r)


def main():
    out_g, out_json = sys.argv[1], sys.argv[2]
    recs = []
    for fn in ("round25_statesum_enum1.json", "round25_statesum_enum2.json"):
        for rec in json.load(open(os.path.join(HERE, "..", "results", fn))):
            if rec["chi"] <= 1:
                recs.append(rec)
    with open(out_g, "w") as g:
        g.write("D10 := DihedralGroup(10);; F20 := PrimitiveGroup(5,3);; A5 := AlternatingGroup(5);;\n")
        g.write("SL25 := SL(2,5);; PSL27 := PSL(2,7);;\n")
        g.write("tg := [D10, F20, A5, SL25, PSL27];;\n")
        for i, rec in enumerate(recs):
            n, rels = presentation(Poly(rec["disks"]))
            g.write(f"f := FreeGroup({max(n, 1)});;\n")
            if n == 0:
                g.write(f'Print("{i} ab [] low [] quo [0,0,0,0,0] simp [0,0]\\n");\n')
                continue
            g.write("G := f / [" + ", ".join(gap_word(r) for r in rels) + "];;\n")
            g.write("S := SimplifiedFpGroup(G);;\n")
            g.write("low := List([2..5], k -> Number(LowIndexSubgroupsFpGroup(G, k), H -> Index(G, H) = k));;\n")
            g.write("quo := List(tg, T -> Length(GQuotients(G, T)));;\n")
            g.write(f'Print("{i} ab ", AbelianInvariants(G), " low ", low, " quo ", quo, " simp ", '
                    '[Length(GeneratorsOfGroup(S)), Length(RelatorsOfFpGroup(S))], "\\n");\n')
        g.write("QUIT;\n")
    json.dump(recs, open(out_json, "w"))
    print(len(recs), "polyhedra")


def analyse(recs_json, gap_txt):
    import re
    from collections import defaultdict
    from round26_nogo_charp import OLab, statesum, point
    recs = json.load(open(recs_json))
    lab = OLab(2, [0, 1])
    info = {}
    for line in open(gap_txt):
        m = re.match(r"(\d+) ab (.*) low (.*) quo (.*) simp (.*)", line.strip())
        if m:
            info[int(m.group(1))] = tuple(m.group(k).replace(" ", "") for k in range(2, 6))
    groups = defaultdict(lambda: defaultdict(list))
    for i, rec in enumerate(recs):
        if i not in info:
            continue
        P = Poly(rec["disks"])
        z = repr(statesum(P, lab, point(lab, 30, 1, 1)))
        key = (rec["chi"],) + info[i][:3] + (tuple(sorted(rec["homs"].items())),)
        groups[key][z].append((i, info[i][3]))
    print("(chi, abelian invariants, #subgroups of index 2..5, #epi classes onto D10,F20,A5,SL(2,5),PSL(2,7))"
          " -> {Z_Fib5: count}")
    nvar = 0
    for key in sorted(groups):
        flag = "  <== VARIES" if len(groups[key]) > 1 else ""
        nvar += bool(flag)
        print(key[:4], {z: len(v) for z, v in groups[key].items()}, flag)
        if flag:
            for z, v in groups[key].items():
                print("     Z =", z, "polyhedra", [x[0] for x in v], "simplified (gens, rels):",
                      sorted(set(x[1] for x in v)))
    print("classes:", len(groups), "varying:", nvar, "of", len(info), "polyhedra")


def alexander(word):
    """Alexander polynomial (ascending integer coefficients, normalised) of
    <a, b | word> (letters 1 = a, 2 = b, negative = inverse), assuming H_1 = Z."""
    from fractions import Fraction
    from math import gcd
    ea = sum((x == 1) - (x == -1) for x in word)
    eb = sum((x == 2) - (x == -2) for x in word)
    ph = {1: eb, 2: -ea}
    d = {1: {}, 2: {}}
    pref = 0
    for x in word:
        g = abs(x)
        if x > 0:
            d[g][pref] = d[g].get(pref, 0) + 1
            pref += ph[g]
        else:
            pref -= ph[g]
            d[g][pref] = d[g].get(pref, 0) - 1

    def topoly(dd):
        dd = {e: c for e, c in dd.items() if c}
        if not dd:
            return []
        return [Fraction(dd.get(e, 0)) for e in range(min(dd), max(dd) + 1)]

    def pmod(a, b):
        a = a[:]
        while len(a) >= len(b) and any(a):
            f = a[-1] / b[-1]
            sh = len(a) - len(b)
            for i in range(len(b)):
                a[sh + i] -= f * b[i]
            while a and a[-1] == 0:
                a.pop()
        return a
    a, b = topoly(d[1]), topoly(d[2])
    while b:
        a, b = b, pmod(a, b)
    den = 1
    for c in a:
        den = den * c.denominator // gcd(den, c.denominator)
    ints = [int(c * den) for c in a]
    g = 0
    for c in ints:
        g = gcd(g, c)
    ints = [c // g for c in ints]
    while ints and ints[0] == 0:
        ints.pop(0)
    if ints and ints[-1] < 0:
        ints = [-c for c in ints]
    rev = ints[::-1]
    return (ea, eb), min(ints, rev)   # up to t -> 1/t (choice of generator of H_1)


def alex_mode(recs_json, idx):
    import subprocess
    import tempfile
    recs = json.load(open(recs_json))
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as g:
        for i in idx:
            n, rels = presentation(Poly(recs[i]["disks"]))
            g.write(f"f := FreeGroup({n});;\nG := f / [" + ", ".join(gap_word(r) for r in rels) + "];;\n")
            g.write("S := SimplifiedFpGroup(G);;\n")
            g.write(f'Print("{i} ", Length(GeneratorsOfGroup(S)), " ", '
                    'List(RelatorsOfFpGroup(S), r -> LetterRepAssocWord(r)), "\\n");\n')
        g.write("QUIT;\n")
        name = g.name
    out = subprocess.run(["gap", "-q", name], capture_output=True, text=True).stdout
    os.unlink(name)
    for line in out.splitlines():
        parts = line.split(" ", 2)
        i, ng = int(parts[0]), int(parts[1])
        rels = json.loads(parts[2].replace(" ", "")) if len(parts) > 2 else []
        if ng == 2 and len(rels) == 1:
            e, D = alexander(rels[0])
            print(f"{i}: <a,b | {rels[0]}>  exponent sums {e}  Alexander polynomial (ascending) {D}")
        else:
            print(f"{i}: simplified to {ng} generators, relators {rels}")


if __name__ == "__main__":
    if sys.argv[1] == "analyse":
        analyse(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "alex":
        alex_mode(sys.argv[2], [int(x) for x in sys.argv[3].split(",")])
    else:
        main()
