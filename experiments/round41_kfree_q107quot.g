# Round 41, track kfree: finite quotients separating Q107 (shape 66, C1/C2) at given K.
# G_K = < a, b | a^K b^-1 a^(1-K) b^3 a^-2 b^-2 >  (W = zTZxtttXXTT, a = x, b = y);
# u = ttXTTzTzx, v = tttXTTzzXX.  For each K in KS and each target group T (named by its GAP constructor), all
# epimorphisms G_K -> T (GQuotients, up to Aut(T)) are tested: separated when the images of u and v are not conjugate
# and the images of u and v^-1 are not conjugate in the image group.  A separating epimorphism in which x has order o
# separates Q107 for every K' = K (mod o) (the relator only sees x^K = x^(K mod o)).
# Output lines:  CLASS K o target cycletype(u) cycletype(v) | x-image | y-image
# Usage: KS := [...];; (optionally TARGETS := [[name, group], ...];;) then Read("experiments/round41_kfree_q107quot.g");
# (gap -q -o 2g).  Without TARGETS the 12 default targets below are used (run 1 of results/round41_kfree_q107quot.txt).
SetPrintFormattingStatus("*stdout*", false);
if not IsBoundGlobal("TARGETS") then
  TARGETS := [["PSU(3,3)", PSU(3,3)], ["PSL(3,3)", PSL(3,3)], ["PSL(3,4)", PSL(3,4)], ["M11", MathieuGroup(11)],
  ["A7", AlternatingGroup(7)], ["S7", SymmetricGroup(7)], ["A8", AlternatingGroup(8)], ["S8", SymmetricGroup(8)],
  ["PSp(4,3)", PSp(4,3)], ["PSU(3,4)", PSU(3,4)], ["PSL(2,7)", PSL(2,7)], ["PSL(3,2)", PSL(3,2)]];
fi;
targets := TARGETS;;
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
for K in KS do
  W := a^K * b^-1 * a^(1-K) * b^3 * a^-2 * b^-2;
  u := b^2 * a^-1 * b^-2 * a^K * b^-1 * a^K * a;
  v := b^3 * a^-1 * b^-2 * a^(2*K) * a^-2;
  G := F / [W];
  gu := MappedWord(u, [a, b], GeneratorsOfGroup(G));
  gv := MappedWord(v, [a, b], GeneratorsOfGroup(G));
  for t in targets do
    for hom in GQuotients(G, t[2]) do
      pu := Image(hom, gu); pv := Image(hom, gv); im := Image(hom);
      if not IsConjugate(im, pu, pv) and not IsConjugate(im, pu, pv^-1) then
        px := Image(hom, GeneratorsOfGroup(G)[1]); py := Image(hom, GeneratorsOfGroup(G)[2]);
        Print("CLASS ", K, " ", Order(px), " ", t[1], " ", CycleStructurePerm(pu), " ", CycleStructurePerm(pv),
              " | ", ListPerm(px, LargestMovedPoint(im)), " | ", ListPerm(py, LargestMovedPoint(im)), "\n");
      fi;
    od;
  od;
  Print("DONEK ", K, "\n");
od;
