# Round 36, track fthree: structure of the finite quotients that separate the resistant F3 cases 10 (= 15) and 8
# (G / core(H_1), H_1 = kernel of H -> H^ab/2, H = Stab(1) of the degree-6 resp. degree-7 representation of the certificate).
# Usage: gap -q -o 2g experiments/round36_fthree_q2struct.g < /dev/null
F := FreeGroup("a","b");; a := F.1;; b := F.2;;
Wd := function(s) local w, c; w := One(F);
  for c in s do if c = 'x' then w := w*a; elif c = 'X' then w := w*a^-1; elif c = 'y' then w := w*b; elif c = 'Y' then w := w*b^-1; fi; od; return w; end;;
for cs in [ ["10", "xxxyXYYYxyXXXyy", "xxxxYXXXY", "xxxxyXXXy", [0,1,3,2,5,4], [1,3,0,4,2,5]],
            ["8", "xxxyXYYYXXYxyy", "yyyyXYYYX", "xxxxYXXXY", [0,3,4,6,1,2,5], [1,3,0,6,4,2,5]] ] do
  G := F / [Wd(cs[2])];; n := Length(cs[5]);
  PX := PermList(cs[5]+1);; PY := PermList(cs[6]+1);; Q := Group(PX, PY);;
  hom := GroupHomomorphismByImages(G, Q, GeneratorsOfGroup(G), [PX, PY]);;
  Print("case ", cs[1], ": image of degree-", n, " rep: ", StructureDescription(Q), " order ", Size(Q), "\n");
  H := PreImage(hom, Stabilizer(Q, 1));; epi := MaximalAbelianQuotient(H);; A := Image(epi);;
  nat := NaturalHomomorphismByNormalSubgroup(A, Subgroup(A, List(GeneratorsOfGroup(A), g -> g^2)));;
  H1 := PreImage(epi, PreImage(nat, TrivialSubgroup(Image(nat))));;
  act := FactorCosetAction(G, H1);; QQ := Image(act);;
  u := MappedWord(Wd(cs[3]), [a,b], GeneratorsOfGroup(G));; v := MappedWord(Wd(cs[4]), [a,b], GeneratorsOfGroup(G));;
  Print("   quotient G/core(H1): order ", Size(QQ), " = ", Collected(Factors(Size(QQ))), "; O_2 order ", Size(PCore(QQ,2)), ", QQ/O_2 = ", StructureDescription(QQ/PCore(QQ,2)), "\n");
  Print("   orders of u, v: ", Order(Image(act,u)), " ", Order(Image(act,v)), "; class sizes ", Size(ConjugacyClass(QQ, Image(act,u))), " ", Size(ConjugacyClass(QQ, Image(act,v))), "\n");
  M := PCore(QQ, 2);; Print("   O_2 abelian: ", IsAbelian(M), ", exponent ", Exponent(M), "\n");
od;
QUIT;
