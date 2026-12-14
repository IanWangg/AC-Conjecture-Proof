# Round 35, track closure: separate u from v^{+-1} up to conjugacy in G_H = <a,b | H> by the coset actions of all subgroups of
# index <= MAXINDEX (LowIndexSubgroupsFpGroup), then by GQuotients onto a list of larger PSL(2,q).  Words use x,y,X,Y.
# Usage: gap -q -o 2g -c 'CASEFILE := "file.g"; MAXINDEX := 12;' experiments/round35_closure_lowindex.g < /dev/null
# Output format as experiments/round33_e977_quotsep.g, so that experiments/round33_e977_permcheck.py can re-check each separation.
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
W := function(s) local w, c;
  w := One(F);
  for c in s do
    if c = 'x' then w := w*a; elif c = 'X' then w := w*a^-1;
    elif c = 'y' then w := w*b; elif c = 'Y' then w := w*b^-1; fi;
  od; return w; end;;
Read(ValueGlobal("CASEFILE"));
if not IsBoundGlobal("MAXINDEX") then MAXINDEX := 10; fi;
for cs in CASES do
  G := F / [W(cs[2])];;
  u := MappedWord(W(cs[3]), [a,b], GeneratorsOfGroup(G));;
  v := MappedWord(W(cs[4]), [a,b], GeneratorsOfGroup(G));;
  found := false;;
  L := LowIndexSubgroupsFpGroup(G, MAXINDEX);;
  Print(cs[1], ": ", Length(L), " subgroups of index <= ", MAXINDEX, "\n");
  for H in L do
    if found then break; fi;
    hom := FactorCosetAction(G, H);;
    Q := Image(hom);;
    U := Image(hom, u);; V := Image(hom, v);;
    if not (IsConjugate(Q, U, V) or IsConjugate(Q, U, V^-1)) then
      Print(cs[1], ": SEPARATED by coset action of index ", Index(G, H), " (1 epis); orders u,v: ", Order(U), " ", Order(V), "\n");
      Print("   images of a,b: ", List(GeneratorsOfGroup(G), g -> Image(hom, g)), "\n");
      found := true;
    fi;
  od;
  if not found then
    for q in [37, 41, 43, 47, 49, 53, 59, 61, 64, 67, 71, 73, 79, 81, 83, 89, 97] do
      if found then break; fi;
      Q := Image(IsomorphismPermGroup(PSL(2, q)));;
      for e in GQuotients(G, Q) do
        U := Image(e, u);; V := Image(e, v);;
        if not (IsConjugate(Q, U, V) or IsConjugate(Q, U, V^-1)) then
          Print(cs[1], ": SEPARATED by PSL(2,", q, ") (1 epis); orders u,v: ", Order(U), " ", Order(V), "\n");
          Print("   images of a,b: ", List(GeneratorsOfGroup(G), g -> Image(e, g)), "\n");
          found := true; break;
        fi;
      od;
    od;
  fi;
  if not found then Print(cs[1], ": no separation (index <= ", MAXINDEX, ", PSL(2,q) q <= 97)\n"); fi;
od;
QUIT;
