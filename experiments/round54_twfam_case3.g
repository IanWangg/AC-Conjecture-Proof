Read("results/round54_twfam_case3_words.g");  # run from the repository root
# test Theorem C's necessary condition D2^eps3 ~ C^e2 in finite quotients of Gbar5/H2, for every census frame
# rows: eps3 = +-1, e2 determined by ab of the base; we test both signs e2 = +-1 and report
for row in D2s do
  if row[1]{[1..Position(row[1], ':')-1]} = "XXYXYXXYxyxyxxyxyxY" then
    K := Fab / [a^5, b^2, row[3]];
    res := [];
    for H in [PSL(2,11), AlternatingGroup(6), PSL(2,19), PSL(2,29), PSL(2,16), PSL(2,41)] do
      for f in GQuotients(K, H) do
        A := Image(f, K.1); B := Image(f, K.2);
        D := MappedWord(row[2], [a, b], [A, B]); Cc := MappedWord(Cw, [a, b], [A, B]);
        Add(res, [StructureDescription(H), IsConjugate(H, D, Cc), IsConjugate(H, D, Cc^-1), IsConjugate(H, D^-1, Cc)]);
      od;
    od;
    Print(row[1], "\n   [quotient, D2 ~ C, D2 ~ C^-1, D2^-1 ~ C] = ", res, "\n");
  fi;
od;
QUIT;
