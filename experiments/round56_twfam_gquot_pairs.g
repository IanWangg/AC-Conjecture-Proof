# Round 56 twfam: like round56_twfam_gquot_batch.g, for several pairs at once.  For every word w in WFILE (one per line) and
# every H in GROUPS, list the epimorphisms G_w ->> H (GQuotients, up to Aut(H)); for each, a 0/1 string whose k-th digit is 1
# iff it separates PAIRS[k] = [U, V] (image of U not conjugate in H to image of V or V^-1).  Output per word:
# "i |w| name:[s1,s2,...] ... ms".  Driver: WFILE := "words.txt";; PAIRS := [["XYYYYXyyy", "xxxxxyy"], ...];;
#   GROUPS := [["PSL33", PSL(3,3)], ["PSU33", PSU(3,3)]];; Read("experiments/round56_twfam_gquot_pairs.g");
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
    prs := List(PAIRS, pr -> List(pr, s -> MappedWord(ToWord(s), [F.1, F.2], GeneratorsOfGroup(G))));;
    out := Concatenation(String(idx), " ", String(Length(line)));
    for gr in GROUPS do
      H := gr[2]; homs := GQuotients(G, H); strs := [];
      for h in homs do
        s := "";
        for pr in prs do
          a := Image(h, pr[1]); b := Image(h, pr[2]);
          if not IsConjugate(H, a, b) and not IsConjugate(H, a, b^-1) then Add(s, '1'); else Add(s, '0'); fi;
        od;
        Add(strs, s);
      od;
      out := Concatenation(out, " ", gr[1], ":[", JoinStringsWithSeparator(strs, ","), "]");
    od;
    Print(out, " ", Runtime() - t0, "ms\n");
    idx := idx + 1;
  fi;
  line := ReadLine(inp);
od;
CloseStream(inp);
QUIT;
