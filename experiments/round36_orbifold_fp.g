# Round 36 orbifold track (research/round-36-orbifold.md section 3.2): GAP low-index fingerprint of Gamma(P).
# Input: a COV list written by experiments/round35_stable_cover.py --gap (field 5 = orbifold relators), and IDX.
# Usage: gap -q -o 2g <<< 'Read("classes.g"); IDX:=4; Read("round36_orbifold_fp.g");'
FPRINT := function(rec_, idx)
  local F, gens, rels, r, w, G, L, fp;
  F := FreeGroup(rec_[4]);
  gens := GeneratorsOfGroup(F);
  rels := [];
  for r in rec_[5] do
    w := One(F);
    for r in r do
      if r > 0 then w := w * gens[r]; else w := w * gens[-r]^-1; fi;
    od;
    Add(rels, w);
  od;
  G := F / rels;
  L := LowIndexSubgroupsFpGroup(G, idx);
  fp := List(L, H -> [Index(G, H), AbelianInvariants(H)]);
  Sort(fp);
  return [AbelianInvariants(G), Length(L), fp];
end;;
for c in COV do
  Print(c[1], " V=", c[3], " ", FPRINT(c, IDX), "\n");
od;
