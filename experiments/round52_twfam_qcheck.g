# Round 52 twfam: Q_{T,t2} = <x,y | T, t2> and Q_{t,t2} = <x,y | t, t2> for the census parity survivors t2 (GAP; size by bounded coset enumeration, max 3*10^6 cosets; SimplifiedFpGroup when the abelianisation is infinite).
# usage: gap -q -o 2g experiments/round52_twfam_qcheck.g < /dev/null
f := FreeGroup("x","y");; x := f.1;; y := f.2;;
T := x*x*x*x*x*y*y;;
t := x^-1*y^-1*y^-1*y^-1*x^-1*y*y;;
cands := [["XYYYYXyyy", x^-1*y^-1*y^-1*y^-1*y^-1*x^-1*y*y*y], ["XXYXXYXXYXXYXXYXyXY", x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*y*x^-1*y^-1], ["XXXXYXXYXXYXXYXXYXXYXXY", x^-1*x^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1], ["XXXXYXXYXXYXXYXXY", x^-1*x^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1], ["XXXXYXXXXYxyxxxxyxY", x^-1*x^-1*x^-1*x^-1*y^-1*x^-1*x^-1*x^-1*x^-1*y^-1*x*y*x*x*x*x*y*x*y^-1], ["XXXYXXXYXXYXXYXXYXXYXXY", x^-1*x^-1*x^-1*y^-1*x^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1], ["XXXXXXXYY", x^-1*x^-1*x^-1*x^-1*x^-1*x^-1*x^-1*y^-1*y^-1], ["XXXXXXYXY", x^-1*x^-1*x^-1*x^-1*x^-1*x^-1*y^-1*x^-1*y^-1], ["XXYXXYXXYXyXY", x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*y*x^-1*y^-1], ["XXYXXYXyxxyXY", x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*y*x*x*y*x^-1*y^-1], ["XYYXYYXyxyyxy", x^-1*y^-1*y^-1*x^-1*y^-1*y^-1*x^-1*y*x*y*y*x*y], ["XXYXYXXYxyxyxxyxyxY", x^-1*x^-1*y^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x*y*x*y*x*x*y*x*y*x*y^-1], ["XXYXXYXXYXXYXyxxyXY", x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*y*x*x*y*x^-1*y^-1], ["XXYXXYXXYXyxxyxxyXY", x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*x^-1*y^-1*x^-1*y*x*x*y*x*x*y*x^-1*y^-1]];;
for c in cands do
  for pr in [["T", T], ["t", t]] do
    G := f / [pr[2], c[2]];;
    ai := AbelianInvariants(G);;
    if not 0 in ai then
      tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), [] : max := 3000000, silent := true);;
      if tab = fail then sz := "unknown (> 3*10^6 cosets)"; else sz := Length(tab[1]); fi;
      Print(c[1], " Q_{", pr[1], ",t2}: ab = ", ai, " size = ", sz, " cyclic = ", sz = Product(ai) and Length(ai) <= 1, "\n");
    else
      S := SimplifiedFpGroup(G);;
      Print(c[1], " Q_{", pr[1], ",t2}: ab = ", ai, " simplified gens = ", Length(GeneratorsOfGroup(S)), " rels = ", List(RelatorsOfFpGroup(S), r -> Length(r)), "\n");
    fi;
  od;
od;
QUIT;
