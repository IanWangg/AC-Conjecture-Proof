# name the group: records 0 and 1 of lamlow_sep.txt
x := PermList([3,1,0,4,8,10,12,9,6,2,5,7,13,14,11,15] + 1);;
y := PermList([3,2,1,0,7,9,5,11,4,10,6,8,15,14,13,12] + 1);;
H := Group(x, y);;
Print("|H| = ", Size(H), " solvable: ", IsSolvable(H), " transitive: ", IsTransitive(H, [1..16]), " primitive: ", IsPrimitive(H, [1..16]), "\n");
Print("chief factors: ", List(ChiefSeries(H){[1..Length(ChiefSeries(H))-1]}, function(N) return 0; end), "\n");
cs := ChiefSeries(H);;
Print("chief factor sizes: ", List([1..Length(cs)-1], i -> Size(cs[i])/Size(cs[i+1])), "\n");
Print("derived lengths/sizes: ", List(DerivedSeries(H), Size), "\n");
Print("abelian invariants H: ", AbelianInvariants(H), "\n");
Print("O_2(H) size: ", Size(PCore(H, 2)), " ; H/O_2 : ", StructureDescription(H / PCore(H,2)), "\n");
Print("TransitiveIdentification: ", TransitiveIdentification(H), "\n");
x2 := PermList([4,7,10,5,11,13,0,1,14,2,3,12,9,15,8,6] + 1);; y2 := PermList([3,6,1,10,0,12,7,2,9,8,4,13,5,11,15,14] + 1);;
H2 := Group(x2, y2);;
Print("record 1: |H| = ", Size(H2), " TransitiveIdentification ", TransitiveIdentification(H2), " O_2 size ", Size(PCore(H2,2)), " iso to rec0: ", IsomorphismGroups(H, H2) <> fail, "\n");
Fx := FreeGroup("a","b");;
Wd := function(s) local w, c; w := One(Fx);
  for c in s do if c='x' then w:=w*Fx.1; elif c='X' then w:=w*Fx.1^-1; elif c='y' then w:=w*Fx.2; elif c='Y' then w:=w*Fx.2^-1; fi; od;
  return w; end;;
im := w -> MappedWord(Wd(w), [Fx.1,Fx.2], [x,y]);;
r0 := im("xxxxyXXXy");; tr0 := im("XYYYXYYYXYYYXyxyyyxyyyxy");;
Print("in H: ", IsConjugate(H, r0, tr0), " ", IsConjugate(H, r0, tr0^-1), " orders ", Order(r0), " ", Order(tr0), "\n");
for N in NormalSubgroups(H) do
  if Size(N) > 1 and Size(N) < Size(H) then
    hom := NaturalHomomorphismByNormalSubgroup(H, N);; K := Image(hom);;
    Print("|N| = ", Size(N), " |H/N| = ", Size(K), " r0~tr0 in H/N: ", IsConjugate(K, Image(hom, r0), Image(hom, tr0)), "\n");
  fi;
od;
QUIT;
