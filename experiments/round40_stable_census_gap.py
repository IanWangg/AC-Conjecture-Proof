#!/usr/bin/env python3
"""Round 40 `stable`: decide pi_1(P) = 1 for the census classes that the Tietze test of round40_stable_enum.cpp
leaves undecided (status U: chi = 1 and |det| = 1 of the exponent matrix, so H_1 = 0).

For each line "tw V U code" the cellular presentation of pi_1 (Round 25's Poly.presentation(): BFS spanning tree,
non-tree edges, face words) is written to a GAP script that tries, in this order:
  (1) Todd-Coxeter enumeration of the cosets of the trivial subgroup (CosetTableFromGensAndRels, max 400000,
      silent): an index 1 proves pi_1 = 1 (contractible: chi = 1, H_2 = 0, Whitehead);
  (2) LowIndexSubgroupsFpGroup up to index 6 and GQuotients onto A_5, PSL(2,7), A_6: a proper subgroup of finite
      index or a surjection proves pi_1 != 1.
Output lines: "<line number> TRIVIAL" / "<line number> NONTRIVIAL <reason>" / "<line number> UNDECIDED".

  python3 -B round40_stable_census_gap.py INFILE OUT.g        # then: gap -q -o 2g OUT.g < /dev/null > OUT.txt
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round38_stable_freecheck import decode  # noqa: E402


def gap_word(w):
    if not w:
        return "One(f)"
    return "*".join(("g[%d]" % x) if x > 0 else ("g[%d]^-1" % -x) for x in w)


def main():
    inf, outg = sys.argv[1], sys.argv[2]
    out = open(outg, "w")
    out.write('LoadPackage("nq");;\nres := [];;\n')
    for ln, line in enumerate(open(inf), 1):
        t = line.split()
        if len(t) < 4 or t[2] != "U":
            continue
        P = decode(" ".join(t[3:]))
        g, rels = P.presentation()
        out.write("f := FreeGroup(%d);; g := GeneratorsOfGroup(f);;\n" % g)
        out.write("rels := [%s];;\n" % ", ".join(gap_word(r) for r in rels))
        out.write("G := f/rels;;\n")
        out.write("ct := CosetTableFromGensAndRels(g, rels, [] : max := 400000, silent := true);;\n")
        out.write("if ct <> fail and Length(ct[1]) = 1 then Print(%d, \" TRIVIAL\\n\");\n" % ln)
        out.write("elif ct <> fail then Print(%d, \" NONTRIVIAL order \", Length(ct[1]), \"\\n\");\n" % ln)
        out.write("else L := LowIndexSubgroupsFpGroup(G, 6);;\n")
        out.write("  if Length(L) > 1 then Print(%d, \" NONTRIVIAL lowindex \", List(L, H -> Index(G, H)), \"\\n\");\n" % ln)
        out.write("  elif Length(GQuotients(G, AlternatingGroup(5))) > 0 then Print(%d, \" NONTRIVIAL A5\\n\");\n" % ln)
        out.write("  elif Length(GQuotients(G, PSL(2, 7))) > 0 then Print(%d, \" NONTRIVIAL PSL27\\n\");\n" % ln)
        out.write("  elif Length(GQuotients(G, AlternatingGroup(6))) > 0 then Print(%d, \" NONTRIVIAL A6\\n\");\n" % ln)
        out.write("  else Print(%d, \" UNDECIDED\\n\"); fi;\nfi;\n" % ln)
    out.write("QUIT;\n")
    out.close()


if __name__ == "__main__":
    main()
