# Round 56 en (research/round-56-en.md §1): for ONE relator set Ws, every epimorphism G -> H (GAP GQuotients, up to Aut(H))
# for H in a list, the level-1 separation string of the candidates, and irreducible F_l-modules of the image M = <a, b>
# (composition factors of the permutation module and of tensor products of constituents, dimension <= DMAX), written
# as matrices of a and b over GF(l) (entries as integers 0..l-1, row-major; GAP's convention: row vectors, v^(gh) = (v^g)^h).
# Usage: gap -q -o 3g; Read this file; EpiMods(Ws, s, ts, groups, primes, DMAX, "out.txt");
F := FreeGroup("x","y");; fx := F.1;; fy := F.2;;
w2f := function(w) local r, ch; r := One(F); for ch in w do
  if ch='x' then r:=r*fx; elif ch='X' then r:=r*fx^-1; elif ch='y' then r:=r*fy; else r:=r*fy^-1; fi; od; return r; end;
ev := function(w, a, b) local r, ch; r := a^0; for ch in w do
  if ch='x' then r:=r*a; elif ch='X' then r:=r*a^-1; elif ch='y' then r:=r*b; else r:=r*b^-1; fi; od; return r; end;
IrrMods := function(a, b, n, l, DMAX)
  local fld, V, irr, new, cf, U, U2, T, k, isnew, todo, i, j;
  fld := GF(l);
  V := GModuleByMats([PermutationMat(a, n, fld), PermutationMat(b, n, fld)], fld);
  irr := [];
  isnew := function(U) return ForAll(irr, X -> MTX.Dimension(X) <> MTX.Dimension(U) or MTX.IsomorphismModules(X, U) = fail); end;
  for cf in MTX.CollectedFactors(V) do
    if MTX.Dimension(cf[1]) <= DMAX and isnew(cf[1]) then Add(irr, cf[1]); fi;
  od;
  todo := ShallowCopy(irr); k := 0;
  while k < Length(todo) and k < TMAX do
    k := k + 1;
    for j in [1..k] do
      if MTX.Dimension(todo[k]) * MTX.Dimension(todo[j]) <= PMAX and MTX.Dimension(todo[k]) > 1 and MTX.Dimension(todo[j]) > 1 then
        T := TensorProductGModule(todo[k], todo[j]);
        for cf in MTX.CollectedFactors(T) do
          if MTX.Dimension(cf[1]) <= DMAX and isnew(cf[1]) then Add(irr, cf[1]); Add(todo, cf[1]); fi;
        od;
      fi;
    od;
  od;
  return irr;
end;
PrintMat := function(out, m) local row, v;
  for row in m do for v in row do AppendTo(out, IntFFE(v), " "); od; od; end;
EpiMods := function(Ws, s, ts, groups, primes, DMAX, out)
  local G, H, nm, epis, e, a, b, t, gt, gs, n, res, nsep, cs, M, l, irr, U, ne;
  G := F / List(Ws, w2f); ne := 0;
  PrintTo(out, "# EpiMods ", Ws, " ", s, "\n");
  for H in groups do
    nm := H[1]; n := LargestMovedPoint(H[2]);
    epis := GQuotients(G, H[2]);
    for e in epis do
      ne := ne + 1;
      a := Image(e, G.1); b := Image(e, G.2); gs := ev(s, a, b); M := Group(a, b);
      cs := Collected(CycleLengths(gs, [1..n]));
      res := ""; nsep := 0;
      for t in ts do
        gt := ev(t, a, b);
        if gt = () and gs <> () then Append(res, "k"); nsep := nsep + 1;
        elif Collected(CycleLengths(gt, [1..n])) <> cs then Append(res, "C"); nsep := nsep + 1;
        elif not IsConjugate(M, gt, gs) and not IsConjugate(M, gt, gs^-1) then Append(res, "K"); nsep := nsep + 1;
        else Append(res, "-"); fi;
      od;
      AppendTo(out, "EPI ", ne, " ", nm, " deg ", n, " order ", Size(M), " sep ", nsep, " ", res, " x ", ListPerm(a, n) - 1, " y ", ListPerm(b, n) - 1, "\n");
      for l in primes do
        irr := IrrMods(a, b, n, l, DMAX);
        for U in irr do
          AppendTo(out, "MOD ", ne, " ", l, " ", MTX.Dimension(U), " X ");
          PrintMat(out, MTX.Generators(U)[1]); AppendTo(out, " Y "); PrintMat(out, MTX.Generators(U)[2]); AppendTo(out, "\n");
        od;
      od;
    od;
    AppendTo(out, "# ", nm, " epis ", Length(epis), "\n");
  od;
end;
P := function(G) return Image(IsomorphismPermGroup(G)); end;;
if not IsBound(TMAX) then TMAX := 12; fi; if not IsBound(PMAX) then PMAX := 400; fi;
