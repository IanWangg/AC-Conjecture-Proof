# Round 32, track conj: GAP check of SL2(F_p) separation certificates (independent of the C++ search and of the
# Python checker).  For each line "SEP W u t p=P X=a,b,c,d Y=e,f,g,h ..." of INFILE:
#   - G := <x,y | W> as a finitely presented group;
#   - hom := GroupHomomorphismByImages(G, SL(2,P), [x,y], [A,B]) with A = [[a,b],[c,d]], B = [[e,f],[g,h]] over GF(P);
#     GAP returns fail unless W(A,B) = 1, so a non-fail answer certifies that hom is a homomorphism;
#   - checks that the images of u and t are NOT conjugate in the image group H = Image(hom), and that the images of
#     u and t^-1 are not conjugate in H (IsConjugate), and that the traces differ;
#   - prints |H|.
# Then u is not conjugate to t^{+-1} in G (a conjugacy in G maps to a conjugacy in H).
# usage: echo 'INFILE:="certificates/round32_conj_sep_f3.txt";; Read("experiments/round32_conj_sl2check.g");' | gap -q -o 2g
# (the names X, Y are read-only in GAP; the matrices are called A, B here)
F := FreeGroup("x", "y");;
wordOf := function(s)
  local g, ch;
  g := One(F);
  for ch in s do
    if ch = 'x' then g := g * F.1; elif ch = 'X' then g := g * F.1^-1;
    elif ch = 'y' then g := g * F.2; elif ch = 'Y' then g := g * F.2^-1;
    else Error("bad letter"); fi;
  od;
  return g;
end;;
nums := function(s)  # "X=a,b,c,d" -> [a,b,c,d]
  return List(SplitString(s{[3..Length(s)]}, ","), Int);
end;;
nok := 0;; nbad := 0;;
inp := InputTextFile(INFILE);;
while true do
  line := ReadLine(inp);
  if line = fail then break; fi;
  line := Chomp(line);
  if Length(line) < 4 or line{[1..4]} <> "SEP " then continue; fi;
  tok := Filtered(SplitString(line, " "), t -> t <> "");
  W := tok[2];; u := tok[3];; t := tok[4];;
  p := Int(tok[5]{[3..Length(tok[5])]});;
  ea := nums(tok[6]);; eb := nums(tok[7]);;
  if not IsPrimeInt(p) or p = 2 then Print("INVALID p ", line, "\n"); nbad := nbad + 1; continue; fi;
  A := [[ea[1], ea[2]], [ea[3], ea[4]]] * One(GF(p));;
  B := [[eb[1], eb[2]], [eb[3], eb[4]]] * One(GF(p));;
  G := F / [wordOf(W)];;
  if DeterminantMat(A) <> One(GF(p)) or DeterminantMat(B) <> One(GF(p)) then
    Print("INVALID det ", line, "\n"); nbad := nbad + 1; continue;
  fi;
  hom := GroupHomomorphismByImages(G, SL(2, p), GeneratorsOfGroup(G), [A, B]);;
  if hom = fail then Print("INVALID not a homomorphism ", line, "\n"); nbad := nbad + 1; continue; fi;
  H := Image(hom);;
  iu := MappedWord(wordOf(u), [F.1, F.2], [A, B]);;
  it := MappedWord(wordOf(t), [F.1, F.2], [A, B]);;
  # cross-check: the images through hom of the elements of G agree with the direct evaluation
  if Image(hom, MappedWord(wordOf(u), [F.1, F.2], GeneratorsOfGroup(G))) <> iu then
    Print("INVALID image mismatch ", line, "\n"); nbad := nbad + 1; continue;
  fi;
  c1 := IsConjugate(H, iu, it);;
  c2 := IsConjugate(H, iu, it^-1);;
  if c1 or c2 or TraceMat(iu) = TraceMat(it) then
    Print("INVALID conjugate in image ", line, "\n"); nbad := nbad + 1; continue;
  fi;
  nok := nok + 1;
  Print("OK p=", p, " |image|=", Size(H), " tr u=", IntFFE(TraceMat(iu)), " tr t=", IntFFE(TraceMat(it)),
        " order u=", Order(iu), " order t=", Order(it), "  ", W, " ", u, " ", t, "\n");
od;
CloseStream(inp);
Print("round32_conj_sl2check.g: ", nok, " valid, ", nbad, " invalid\n");
QUIT;
