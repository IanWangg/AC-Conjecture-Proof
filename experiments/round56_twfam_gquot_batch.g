# Round 56 twfam: rank-2 quotient statistics along an insertion run.  For every word w in WFILE (one per line), count the
# epimorphisms G_w = <x, y | w> ->> H (GQuotients) for each H in GROUPS, and how many of them separate U from V^{+-1}
# (IsConjugate in H).  Output: one line per word, "i |w| name:epis/separating ... ms".
# Driver: WFILE := "words.txt";; U := "XYYYXyy";; V := "xxxxxyy";;
#         GROUPS := [["PSL33", PSL(3,3)], ["PSU33", PSU(3,3)]];; Read("experiments/round56_twfam_gquot_batch.g");
# run: gap -q -o 2g DRIVER.g < /dev/null
F := FreeGroup("x", "y");;
ToLetters := function(s) local L, c;
  L := [];
  for c in s do
    if c = 'x' then Add(L, 1); elif c = 'X' then Add(L, -1); elif c = 'y' then Add(L, 2); elif c = 'Y' then Add(L, -2); fi;
  od;
  return L; end;;
ToWord := s -> AssocWordByLetterRep(FamilyObj(F.1), ToLetters(s));;
inp := InputTextFile(WFILE);; idx := 0;;
line := ReadLine(inp);;
while line <> fail do
  line := Chomp(line);
  if Length(line) > 0 then
    t0 := Runtime();
    G := F / [ToWord(line)];;
    uG := MappedWord(ToWord(U), [F.1, F.2], GeneratorsOfGroup(G));;
    vG := MappedWord(ToWord(V), [F.1, F.2], GeneratorsOfGroup(G));;
    out := Concatenation(String(idx), " ", String(Length(line)));
    for pr in GROUPS do
      H := pr[2]; homs := GQuotients(G, H); nsep := 0;
      for h in homs do
        a := Image(h, uG); b := Image(h, vG);
        if not IsConjugate(H, a, b) and not IsConjugate(H, a, b^-1) then nsep := nsep + 1; fi;
      od;
      out := Concatenation(out, " ", pr[1], ":", String(Length(homs)), "/", String(nsep));
    od;
    Print(out, " ", Runtime() - t0, "ms\n");
    idx := idx + 1;
  fi;
  line := ReadLine(inp);
od;
CloseStream(inp);
QUIT;
