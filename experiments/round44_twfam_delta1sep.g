# Round 44 twfam: finite quotients of G_w = <x, y | w> for the Alexander-polynomial-1 member w of
# experiments/round44_twfam_delta1.py.  Input (read before this file): WD := "<word>";
# For each target group H in a list, all epimorphisms G_w -> H (GQuotients, up to Aut H) are computed; in the given
# permutation representation of H we compare the cycle types of the images of T = xxxxxyy and t = XYYYXyy.
# Output lines:  EPI <H> <degree> <cycle type T> <cycle type t> <same/different>  and, for the first separating
# epimorphism with a transitive image, a PERM line in the format of experiments/round36_coord_sepcheck.py.
# Usage: gap -q -o 2g input.g experiments/round44_twfam_delta1sep.g < /dev/null
F := FreeGroup("x", "y");;
x := F.1;; y := F.2;;
wordof := function(str)
  local w, c;
  w := One(F);
  for c in str do
    if c = 'x' then w := w * x; elif c = 'X' then w := w * x^-1;
    elif c = 'y' then w := w * y; elif c = 'Y' then w := w * y^-1; fi;
  od;
  return w;
end;;
rel := wordof(WD);;
G := F / [rel];;
Tw := wordof("xxxxxyy");; tw := wordof("XYYYXyy");;
targets := [ ["A5", AlternatingGroup(5)], ["S5", SymmetricGroup(5)], ["PSL(2,7)", Image(IsomorphismPermGroup(PSL(2,7)))],
             ["A6", AlternatingGroup(6)], ["S6", SymmetricGroup(6)], ["PSL(2,8)", Image(IsomorphismPermGroup(PSL(2,8)))],
             ["PSL(2,11)", Image(IsomorphismPermGroup(PSL(2,11)))], ["A7", AlternatingGroup(7)],
             ["PSL(2,13)", Image(IsomorphismPermGroup(PSL(2,13)))], ["S7", SymmetricGroup(7)],
             ["PSL(2,17)", Image(IsomorphismPermGroup(PSL(2,17)))], ["PSL(2,19)", Image(IsomorphismPermGroup(PSL(2,19)))],
             ["PSL(3,3)", Image(IsomorphismPermGroup(PSL(3,3)))] ];;
found := false;;
for tg in targets do
  H := tg[2];
  epis := GQuotients(G, H);
  Print("TARGET ", tg[1], " degree ", NrMovedPoints(H), " epimorphisms ", Length(epis), "\n");
  for e in epis do
    gx := Image(e, G.1);; gy := Image(e, G.2);;
    n := LargestMovedPoint(H);
    imT := MappedWord(Tw, [x, y], [gx, gy]); imt := MappedWord(tw, [x, y], [gx, gy]);
    ctT := ShallowCopy(CycleLengths(imT, [1..n])); ctt := ShallowCopy(CycleLengths(imt, [1..n]));
    Sort(ctT); Sort(ctt);
    conj := IsConjugate(H, imT, imt) or IsConjugate(H, imT, imt^-1);
    Print("EPI ", tg[1], " ", n, " ", ctT, " ", ctt, " conjugate-in-H=", conj, "\n");
    if not found and ctT <> ctt and IsTransitive(Group(gx, gy), [1..n]) then
      found := true;
      Print("PERM twfam44 ", WD, " xxxxxyy XYYYXyy ", n, " ",
            JoinStringsWithSeparator(List([1..n], i -> String(i^gx - 1)), ","), " ",
            JoinStringsWithSeparator(List([1..n], i -> String(i^gy - 1)), ","), "\n");
    fi;
  od;
od;
Print("DONE found=", found, "\n");
QUIT;
