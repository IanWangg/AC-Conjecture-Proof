# Round 56 twfam: separation of U from V^{+-1} in G_w = <x, y | w> by all epimorphisms onto given finite groups (GQuotients),
# testing IsConjugate in the image.  Set WFILE (file whose first line is the word w), U, V (words in x, y, X = x^-1, Y = y^-1)
# and GROUPS (list of [name, group]) before reading this file, e.g. in a driver file:
#   (W.txt: grep -v '^#' results/round56_twfam_m118.txt | awk '{print $2}' > W.txt)
#   WFILE := "W.txt";; U := "XYYYXyy";; V := "XXYXXYXyxxyXY";;
#   GROUPS := [["PSL(2,8)", PSL(2,8)], ["PSL(2,16)", PSL(2,16)]];; Read("experiments/round56_twfam_gquot.g");
# run: gap -q -o 2g DRIVER.g < /dev/null.  A separation prints SEPARATED and a PERMLINE (images of x, y on 0..n-1) for
# experiments/round36_coord_sepcheck.py.
F := FreeGroup("x", "y");;
ToLetters := function(s) local L, c;
  L := [];
  for c in s do
    if c = 'x' then Add(L, 1); elif c = 'X' then Add(L, -1); elif c = 'y' then Add(L, 2); elif c = 'Y' then Add(L, -2); fi;
  od;
  return L; end;;
ToWord := s -> AssocWordByLetterRep(FamilyObj(F.1), ToLetters(s));;
inp := InputTextFile(WFILE);; wline := Chomp(ReadLine(inp));; CloseStream(inp);;
w := ToWord(wline);;
G := F / [w];;
uG := MappedWord(ToWord(U), [F.1, F.2], GeneratorsOfGroup(G));;
vG := MappedWord(ToWord(V), [F.1, F.2], GeneratorsOfGroup(G));;
for pr in GROUPS do
  t0 := Runtime();
  H := pr[2];
  homs := GQuotients(G, H);
  nsep := 0;
  for h in homs do
    a := Image(h, uG); b := Image(h, vG);
    if not IsConjugate(H, a, b) and not IsConjugate(H, a, b^-1) then
      nsep := nsep + 1;
      if nsep = 1 then
        xi := Image(h, G.1); yi := Image(h, G.2);
        Print("SEPARATED ", pr[1], " degree ", LargestMovedPoint(H), " x -> ", xi, " y -> ", yi, "\n");
        Print("PERMLINE ", ListPerm(xi, LargestMovedPoint(H)) - 1, " ", ListPerm(yi, LargestMovedPoint(H)) - 1, "\n");
      fi;
    fi;
  od;
  Print("# ", pr[1], ": ", Length(homs), " epimorphisms, ", nsep, " separating ", U, " / ", V, " (", Runtime() - t0, " ms)\n");
od;
QUIT;
