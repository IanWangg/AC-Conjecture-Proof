# Round 39 kadj (decisive question 1): elementary abelian p-layers H -> (Z/p)^r above the preimages H of subgroups of the unique A8 quotient of
# G_W, W = XXXXYYxYXyyyXyyyXYxxxxy; tests u = XXXyxxy against t7 = XXXXyxxxy^{+-1} in the coset action of G_W on G_W/ker(H -> H^ab/p).  Run: gap -q -o 3g round39_kadj_a8layer.g < /dev/null
# layers H -> C_p above the subgroups of the A8 quotient of G_W; test u vs t7^{+-1}
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
Wd := function(s) local w, c; w := One(F); for c in s do if c='x' then w:=w*x; elif c='X' then w:=w*x^-1; elif c='y' then w:=w*y; elif c='Y' then w:=w*y^-1; fi; od; return w; end;;
W := Wd("XXXXYYxYXyyyXyyyXYxxxxy");; u := Wd("XXXyxxy");; t7 := Wd("XXXXyxxxy");;
G := F / [W];;
A := AlternatingGroup(8);;
q := GQuotients(G, A)[1];;
cls := ConjugacyClassesSubgroups(A);;
found := [];;
TestK := function(K, tag) local hom, E, a, b, uu, vv, n, c1, c2;
  n := Index(G, K);
  hom := FactorCosetAction(G, K);; a := Image(hom, G.1);; b := Image(hom, G.2);;
  E := Group(a, b);;
  uu := MappedWord(u, [x,y], [a,b]);; vv := MappedWord(t7, [x,y], [a,b]);;
  c1 := CycleStructurePerm(uu) = CycleStructurePerm(vv);
  if not (IsConjugate(E, uu, vv) or IsConjugate(E, uu, vv^-1)) then
    Print("SEPARATED ", tag, " degree ", n, " |E| = ", Size(E), " same cycle type: ", c1, "\n");
    Add(found, [tag, n, ListPerm(a, n) - 1, ListPerm(b, n) - 1, c1]);
    return true;
  fi;
  return false;
end;;
for c in cls do
  S := Representative(c); n := Index(A, S);
  if n > 60 or n = 1 then continue; fi;
  H := PreImage(q, S);;
  ai := AbelianInvariants(H);;
  iso := IsomorphismFpGroup(H);; Hf := Range(iso);;
  for p in Filtered([2,3,5,7,11,13,17,19,23], p -> ForAny(ai, d -> d <> 0 and d mod p = 0)) do
    ep := EpimorphismPGroup(Hf, p, 1);; P := Range(ep);; r := Length(Pcgs(P));;
    Print("index ", n, " ", StructureDescription(S), " p = ", p, " rank ", r, "\n");
    if n * p^r <= 20000 then
      K := PreImage(iso, Kernel(ep));;
      TestK(K, Concatenation("full layer idx ", String(n), " p ", String(p)));
    else
      # single homomorphisms P -> C_p (up to scalars): kernels of index n*p
      gens := Pcgs(P);;
      for v in Filtered(Tuples([0..p-1], r), v -> v <> 0*v and First(v, z -> z <> 0) = 1) do
        C := CyclicGroup(IsPermGroup, p);;
        f := GroupHomomorphismByImages(P, C, AsList(gens), List(v, e -> C.1^e));;
        K := PreImage(iso, Kernel(CompositionMapping(f, ep)));;
        if TestK(K, Concatenation("single hom idx ", String(n), " p ", String(p), " v ", String(v))) then break; fi;
      od;
    fi;
  od;
od;
Print("separations found: ", Length(found), "\n");
PrintTo("round39_kadj_a8layer_found.txt", found);
QUIT;
