# Round 39 kadj: describe the degree-60 separating quotient (output of round39_kadj_a8layer.g) and derive the degree-30 action (2^4.A8).
# Run from experiments/: gap -q -o 3g round39_kadj_e30.g < /dev/null
xa := PermList(List([1,5,0,10,12,2,17,3,11,15,26,28,29,4,25,35,36,33,6,42,7,22,8,40,9,18,45,51,38,54,48,13,43,14,49,39,46,16,21,50,27,53,57,19,34,20,56,52,23,59,24,32,47,41,58,30,31,55,37,44], i->i+1));; yb := PermList(List([3,6,8,11,0,15,19,1,23,2,27,26,30,10,4,17,5,39,40,44,46,7,42,49,29,9,34,52,12,47,37,43,13,36,14,57,32,35,16,59,31,18,58,20,45,21,41,22,24,50,25,51,33,28,54,55,56,53,48,38], i->i+1));;
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
Wd := function(s) local w, c; w := One(F); for c in s do if c='x' then w:=w*x; elif c='X' then w:=w*x^-1; elif c='y' then w:=w*y; elif c='Y' then w:=w*y^-1; fi; od; return w; end;;
W := Wd("XXXXYYxYXyyyXyyyXYxxxxy");; u := Wd("XXXyxxy");; t7 := Wd("XXXXyxxxy");; t5 := Wd("XYxYYYxYXyyyXyyy");;
Eg := Group(xa, yb);;
D := DerivedSubgroup(Eg);; V := PCore(D, 2);;
Print("V = O_2(E') elementary abelian of order ", Size(V), ": ", IsElementaryAbelian(V), "; centre of Eg in D: ", IsSubgroup(D, Centre(Eg)), "\n");
Print("Eg = D x Z(Eg): ", Size(Intersection(D, Centre(Eg))) = 1 and Size(D) * Size(Centre(Eg)) = Size(Eg), "\n");
Print("D/V: ", StructureDescription(D/V), "\n");
bl := AllBlocks(Eg);;
Print("block sizes: ", Collected(List(bl, Length)), "\n");
for B in bl do
  if Length(B) = 2 then
    sys := Orbit(Eg, Set(B), OnSets);;
    hom := ActionHomomorphism(Eg, sys, OnSets);;
    a := Image(hom, xa);; b := Image(hom, yb);; n := Length(sys);;
    Q := Group(a, b);;
    uu := MappedWord(u, [x,y], [a,b]);; vv := MappedWord(t7, [x,y], [a,b]);; ww := MappedWord(t5, [x,y], [a,b]);;
    Print("degree ", n, " |Q| = ", Size(Q), " ", StructureDescription(Q), " ctype u ", CycleStructurePerm(uu), " t7 ", CycleStructurePerm(vv), " t5 ", CycleStructurePerm(ww),
          " conj(u,t7^+-1) in Q: ", IsConjugate(Q, uu, vv) or IsConjugate(Q, uu, vv^-1), "\n");
    Print("x30 := ", ListPerm(a, n) - 1, ";\ny30 := ", ListPerm(b, n) - 1, ";\n");
  fi;
od;
QUIT;
