# Round 31, track `family`: epimorphisms of G_w = <x,y | w> onto small simple groups, for the 4 family-length-1
# candidates (w, r, t) of F_3 = R107 of part 2 (seeds A_3 c28 + B_3 c32) left open by the low-index search
# (round31_family_lowindex.py, index <= 11).  Same code as round31_family_gquot.g, other cases.
# A candidate is refuted (Lemma D(a)) if, for some epimorphism, the images of r and t^{+-1} are not conjugate.
# Output lines "SEPARATED w=W r=R t=T in S_n: X=... Y=... crit GROUP" give 0-based image lists j -> i_j of the
# natural permutation action (GAP right action: X then Y), the convention of round30_bridgelemma_separate.py,
# so experiments/round30_bridgelemma_sepcheck.py re-checks them when the cycle types differ (crit cycletype);
# crit imageconj means equal cycle types but non-conjugate images in the image group; both kinds are re-checked
# by experiments/round31_family_sepcheck.py.
# usage: gap -q -o 2g experiments/round31_family_gquot_c32.g < /dev/null
SizeScreen([4000, 24]);;
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
cases := [
 [ "XXXXXXyxxyxxyXYxYXXYxxY", "XXXXXXYxY", "XXXXXYxxY" ],
 [ "XXXXXYxyxxyXYxYXXXyxxxY", "XXXXXXYxY", "XXXXXYxxY" ],
 [ "XXXXXXyxyxyXYxxYXYxxxY", "XXXXXYxxY", "XXXXYxxxY" ],
 [ "XXXXYxyxyXYxxYXXXyxxxY", "XXXXXYxxY", "XXXXYxxxY" ] ];;
wd := function(s)
  local g, ch;
  g := One(F);
  for ch in s do
    if ch = 'x' then g := g * a; elif ch = 'X' then g := g * a^-1;
    elif ch = 'y' then g := g * b; else g := g * b^-1; fi;
  od;
  return g;
end;;
targets := [];;
for q in [7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 43, 47, 49, 53, 59, 61] do
  Add(targets, [Concatenation("PSL(2,", String(q), ")"), PSL(2, q)]);
od;;
Add(targets, ["PSL(3,3)", PSL(3, 3)]);; Add(targets, ["PSU(3,3)", PSU(3, 3)]);;
Add(targets, ["M11", MathieuGroup(11)]);; Add(targets, ["M12", MathieuGroup(12)]);;
Add(targets, ["A8", AlternatingGroup(8)]);; Add(targets, ["A9", AlternatingGroup(9)]);;
Add(targets, ["PSL(3,4)", PSL(3, 4)]);; Add(targets, ["PSL(2,64)", PSL(2, 64)]);;
for i in [1 .. Length(cases)] do
  G := F / [wd(cases[i][1])];;
  gens := GeneratorsOfGroup(G);;
  rr := MappedWord(wd(cases[i][2]), [a, b], gens);;
  tt := MappedWord(wd(cases[i][3]), [a, b], gens);;
  found := false;;
  for T in targets do
    H := T[2];;
    n := LargestMovedPoint(H);;
    epis := GQuotients(G, H);;
    for e in epis do
      A := Image(e, gens[1]);; B := Image(e, gens[2]);;
      R := Image(e, rr);; S := Image(e, tt);;
      crit := "";;
      if SortedList(CycleLengths(R, [1 .. n])) <> SortedList(CycleLengths(S, [1 .. n])) then
        crit := "cycletype";;
      elif not IsConjugate(H, R, S) and not IsConjugate(H, R, S^-1) then
        crit := "imageconj";;
      fi;;
      if crit <> "" then
        Print("SEPARATED w=", cases[i][1], " r=", cases[i][2], " t=", cases[i][3], " in S_", n, ": X=",
              JoinStringsWithSeparator(List(ListPerm(A, n), v -> String(v - 1)), ","), " Y=",
              JoinStringsWithSeparator(List(ListPerm(B, n), v -> String(v - 1)), ","), " crit ", crit,
              " group ", T[1], "\n");;
        found := true;;
        break;;
      fi;;
    od;;
    Print("# case ", i, " ", T[1], ": ", Length(epis), " epimorphisms\n");;
    if found then break; fi;;
  od;;
  if not found then Print("OPEN w=", cases[i][1], " r=", cases[i][2], " t=", cases[i][3], "\n");; fi;;
od;;
QUIT;
