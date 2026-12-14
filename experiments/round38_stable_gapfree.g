# Round 38 `stable`: second method for freeness of the orbifold group (research/round-38-stable.md, section 1.4).
# Reads the records written by round35_stable_cover.py --gap FILE:
#   COV[i] = [name, tw, V, g, orbifold relators, w on generators, twisted cell indices, g2, cover relators]
# For each record:
#   FREE-GAMMA : GAP's Tietze routine (TzGoGo) turns Gamma = F_g / orbifold relators into a presentation with
#                exactly k = tw generators and the k relators x_i^{+-2} (one for each generator): Gamma = (Z/2)^{*k}.
#   FREE-COVER : else, pi_1 of the orientation double cover (direct presentation, round35_stable_cover.py) is
#                simplified by TzGoGo to k - 1 generators and no relator (the Round 35 criterion).
#   OPEN       : neither (proves nothing); the simplified cover presentation (number of generators, number of
#                relators, relators as GAP external representations) is printed for round38_stable_whitehead.py.
# Usage: echo 'OUTNAME:="res.txt";; Read("cov.g");; Read("round38_stable_gapfree.g");;' | gap -q -o 2g
TestFree := function(rec_)
  local name, tw, g, F, rels, G, P, H, gens, rr, ok, used, r, e, F2, C, P2, H2;
  name := rec_[1]; tw := rec_[2]; g := rec_[4];
  F := FreeGroup(g);
  rels := List(rec_[5], w -> Product(List(w, x -> GeneratorsOfGroup(F)[AbsInt(x)]^SignInt(x))));
  G := F / rels;
  P := PresentationFpGroup(G, 0);
  TzGoGo(P);
  H := FpGroupPresentation(P);
  gens := GeneratorsOfGroup(H);
  rr := RelatorsOfFpGroup(H);
  ok := Length(gens) = tw and Length(rr) = tw;
  used := [];
  if ok then
    for r in rr do
      e := ExtRepOfObj(r);
      if Length(e) = 2 and AbsInt(e[2]) = 2 then Add(used, e[1]); else ok := false; fi;
    od;
    ok := ok and Length(Set(used)) = tw;
  fi;
  if ok then return [name, tw, "FREE-GAMMA", Length(gens), Length(rr)]; fi;
  F2 := FreeGroup(rec_[8]);
  C := F2 / List(rec_[9], w -> Product(List(w, x -> GeneratorsOfGroup(F2)[AbsInt(x)]^SignInt(x))));
  P2 := PresentationFpGroup(C, 0);
  TzGoGo(P2);
  H2 := FpGroupPresentation(P2);
  if Length(GeneratorsOfGroup(H2)) = tw - 1 and Length(RelatorsOfFpGroup(H2)) = 0 then
    return [name, tw, "FREE-COVER", Length(gens), Length(rr)];
  fi;
  return [name, tw, "OPEN", Length(gens), Length(rr), Length(GeneratorsOfGroup(H2)),
          Length(RelatorsOfFpGroup(H2)), List(RelatorsOfFpGroup(H2), ExtRepOfObj)];
end;;

for i in [1..Length(COV)] do
  AppendTo(OUTNAME, TestFree(COV[i]), "\n");
od;
