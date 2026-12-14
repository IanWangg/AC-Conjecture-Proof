# Round 42 twfam (research/round-42-twfam.md §2.3): the word u1 = T t^-1 (cyclically x^7 y^3) is not a member of W_t
# (t = XYYYXyy): a transitive action of G1 = <x,y | T> in which u1 is conjugate to neither c nor c^-1 (and the same test
# in G2 = <x,y | t> against d^{+-1}).  W_t is conjugation- and inversion-invariant, so no conjugate of u1^{+-1} is a member.
# usage (from experiments/): gap -q -o 2g round42_twfam_g1.g < /dev/null
data := List(SplitString(StringFile("../results/round41_twfam_t1data.txt"), "\n"), l -> SplitString(l, " "));
data := Filtered(data, l -> Length(l) = 2);
D := rec(); for l in data do D.(l[1]) := l[2]; od;
F := FreeGroup("a", "b");
W := function(s) local g, ch; g := One(F);
  for ch in s do
    if ch = 'x' then g := g * F.1; elif ch = 'X' then g := g * F.1^-1;
    elif ch = 'y' then g := g * F.2; elif ch = 'Y' then g := g * F.2^-1; fi;
  od; return g; end;
T := W(D.T); t := W(D.t); c := W(D.c); d := W(D.d);
u1 := T * t^-1;
Print("T = ", T, "\nt = ", t, "\nu1 = T t^-1 = ", u1, "\n");
Print("u1 conjugate in F to x^7 y^3: ", RepresentativeAction(F, u1, F.1^7 * F.2^3) <> fail, "\n");
SepTest := function(rel, base, name, nmax)
  local G, subs, H, hom, px, py, img, pu, pb, found;
  G := F / [rel];
  subs := LowIndexSubgroupsFpGroup(G, nmax);
  found := 0;
  for H in subs do
    if Index(G, H) < 2 then continue; fi;
    hom := FactorCosetAction(G, H);
    px := Image(hom, G.1); py := Image(hom, G.2);
    img := Group(px, py);
    pu := MappedWord(u1, [F.1, F.2], [px, py]);
    pb := MappedWord(base, [F.1, F.2], [px, py]);
    if not IsConjugate(img, pu, pb) and not IsConjugate(img, pu, pb^-1) then
      found := found + 1;
      if found = 1 then
        Print(name, " separating action: degree ", Index(G, H), " |image| ", Size(img),
              "\n  x ", ListPerm(px, Index(G, H)), "\n  y ", ListPerm(py, Index(G, H)),
              "\n  cycle type u1 ", CycleLengths(pu, [1..Index(G, H)]),
              " base ", CycleLengths(pb, [1..Index(G, H)]), "\n");
      fi;
    fi;
  od;
  Print(name, ": ", found, " of ", Length(subs) - 1, " actions of degree <= ", nmax, " separate u1 from the base class\n");
end;
SepTest(T, c, "G1 (u1 vs c)", 6);
SepTest(t, d, "G2 (u1 vs d)", 6);
QUIT;
