# Round 40, track en: visible powers in finite-index subgroups of
#   H4' = < x, y | T x T^-1 = x^4, T y T^-1 = y^4 >,  T = y^2 x^2 y x   (research/round-40-en.md, section 4).
# For every subgroup U of index <= MAXI (LowIndexSubgroupsFpGroup, up to conjugacy) and each g in {x, y, T}: if a conjugate of U
# contains g, a presentation of that conjugate on the primary generators [g, generators of U] is computed (PresentationSubgroupMtc,
# TzGoGo, image of g tracked by TzInitGeneratorImages/TzImagesOldGens) and its relators are tested for (cyclic conjugates of) powers
# of the image word of g.  usage: gap -q -o 2g experiments/round40_en_h4psub.g < /dev/null
MAXI := 12;;
F := FreeGroup("x", "y");; x := F.1;; y := F.2;;
T := y^2*x^2*y*x;;
H := F / [T*x*T^-1*x^-4, T*y*T^-1*y^-4];;
hx := H.1;; hy := H.2;; hT := hy^2*hx^2*hy*hx;;
cyc := function(l)
  local res, i; res := [];
  for i in [0..Length(l)-1] do Add(res, Concatenation(l{[i+1..Length(l)]}, l{[1..i]})); od;
  return res;
end;;
test := function(U, g, label)
  local P, gq, r, lr, w, k, vis, found;
  P := PresentationSubgroupMtc(H, U);;
  TzOptions(P).printLevel := 0;
  TzInitGeneratorImages(P);
  TzGoGo(P);
  gq := TzImagesOldGens(P)[1];
  w := LetterRepAssocWord(gq);
  found := false;
  for r in RelatorsOfFpGroup(FpGroupPresentation(P)) do
    lr := LetterRepAssocWord(r);
    if Length(w) > 0 and Length(lr) mod Length(w) = 0 then
      k := Length(lr) / Length(w);
      vis := Concatenation(List([1..k], i -> w));
      if vis in cyc(lr) or Reversed(-vis) in cyc(lr) then
        found := true; Print("  VISIBLE POWER: ", label, " relator ", r, " = (image)^", k, "\n");
      fi;
    fi;
  od;
  Print(label, ": index ", Index(H, U), ", ", Length(GeneratorsOfPresentation(P)), " gens, ",
        Length(RelatorsOfFpGroup(FpGroupPresentation(P))), " rels, image = ", gq, ", visible: ", found, "\n");
  return found;
end;;
L := LowIndexSubgroupsFpGroup(H, MAXI);;
Print("H4': ", Length(L), " conjugacy classes of subgroups of index <= ", MAXI, "\n");
hits := 0;; tested := 0;;
for U in L do
  for g in [[hx, "x"], [hy, "y"], [hT, "T"]] do
    for t in RightTransversal(H, U) do
      if g[1]^(t^-1) in U then
        tested := tested + 1;
        if test(Subgroup(H, Concatenation([g[1]], GeneratorsOfGroup(U^t))), g[1],
                Concatenation("index ", String(Index(H, U)), ", element ", g[2])) then hits := hits + 1; fi;
        break;
      fi;
    od;
  od;
od;
Print("H4': tested ", tested, " (subgroup class, element) pairs, visible powers: ", hits, "\n");
