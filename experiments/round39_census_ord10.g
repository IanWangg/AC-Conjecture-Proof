# Round 39 census: a degree-12 permutation image of L = <a,b | a^2, u^5, v^2> in which b has order 10
# (so b^10 = 1 is sharp: b^5 <> 1 in L).  Prints the permutations as 0-based image lists for Lean.
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
lis := Filtered(LowIndexSubgroupsFpGroup(L, 12), H -> Index(L, H) = 12);;
for H in lis do
  act := FactorCosetAction(L, H);;
  pa := Image(act, L.1);; pb := Image(act, L.2);;
  if Order(pb) = 10 then
    G := Group(pa, pb);;
    Print("order ", Size(G), " ", StructureDescription(G), "; ord(b) = ", Order(pb),
          "; [a,b^5] = 1: ", IsOne(Comm(pa, pb^5)), "; b^5 central: ", pb^5 in Centre(G), "\n");
    Print("a0 := ", List(ListPerm(pa, 12), i -> i - 1), "\n");
    Print("b0 := ", List(ListPerm(pb, 12), i -> i - 1), "\n");
  fi;
od;
QUIT;
