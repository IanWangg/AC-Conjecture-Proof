# Round 38, track census, Theorem E: L = <a,b | a^2, u^5, v^2>, u = b^-1 a b a b a,
# v = (a b^-1)^3 b^2 (a b^-1)^3 b^2 (a b^-1) (as a word: aBaBabaBaBabaB).
# Second check that L is infinite and not virtually cyclic: abelian invariants of the preimages of point
# stabilisers of L -> PSL(2,11) in its actions of degree 11 and 12, by two different GAP algorithms
# (reduced Reidemeister-Schreier and modified Todd-Coxeter), and the permutations used (for an external check).
# Usage: gap -q -o 1g experiments/round38_census_Linf.g < /dev/null
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
u := b^-1*a*b*a*b*a;; v := a*b^-1*a*b^-1*a*b*a*b^-1*a*b^-1*a*b*a*b^-1;;
L := F / [a^2, u^5, v^2];;
Print("abelian invariants of L: ", AbelianInvariants(L), "\n");
for deg in [11, 12] do
  S := PSL(2, 11);;
  acts := Filtered(List(ConjugacyClassesSubgroups(S), Representative), H -> Index(S, H) = deg);;
  for H in acts do
    for hom in GQuotients(L, S) do
      act := ActionHomomorphism(S, RightCosets(S, H), OnRight);;
      ga := Image(act, Image(hom, L.1));; gb := Image(act, Image(hom, L.2));;
      U := PreImage(hom, H);;
      Print("degree ", deg, ": a -> ", ga, ", b -> ", gb, "\n");
      Print("   index ", Index(L, U), ", abelian invariants (Rrs) ", AbelianInvariantsSubgroupFpGroupRrs(L, U),
            ", (Mtc) ", AbelianInvariantsSubgroupFpGroupMtc(L, U), "\n");
    od;
  od;
od;
# subgroups of larger index, up to the kernel (index 660)
S := PSL(2, 11);; hom := GQuotients(L, S)[1];;
for H in List(ConjugacyClassesSubgroups(S), Representative) do
  if not Size(H) in [11, 10, 5, 1] then continue; fi;
  U := PreImage(hom, H);;
  Print("preimage of a subgroup of order ", Size(H), " (", StructureDescription(H), "): index ", Index(L, U),
        ", abelian invariants (Rrs) ", AbelianInvariantsSubgroupFpGroupRrs(L, U), ", (Mtc) ",
        AbelianInvariantsSubgroupFpGroupMtc(L, U), "\n");
od;
# permutation action of L on the 132 cosets of the preimage of C5, for experiments/round38_census_Lrs.py
H := First(List(ConjugacyClassesSubgroups(S), Representative), H -> Size(H) = 5);;
act := ActionHomomorphism(S, RightCosets(S, H), OnRight);;
str := OutputTextFile("/tmp/claude-0/s/481689775154/scratchpad/census38/thmE/L_C5_132.txt", false);;
SetPrintFormattingStatus(str, false);;
AppendTo(str, JoinStringsWithSeparator(List(ListPerm(Image(act, Image(hom, L.1)), 132), String), " "), "\n");
AppendTo(str, JoinStringsWithSeparator(List(ListPerm(Image(act, Image(hom, L.2)), 132), String), " "), "\n");
CloseStream(str);
QUIT;
