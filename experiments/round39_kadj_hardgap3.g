# Round 39 kadj (bulk version 3: as round39_kadj_hardgap2.g, plus hyperplane layers (index-p subgroups of the elementary abelian
# layer, action degree k*p) tried before each full layer; only cycle-type-differing separations are emitted as PERM lines (line-checkable);
# a pair separated only with equal cycle types is emitted as GAPONLY (GAP IsConjugate, not line-checkable); layer stage only above non-solvable images of order <= QMAX, and a per-class
# time limit TLAYER (ms) for the layer stage).  Separate (K_adj) pairs that SL(2,p <= 23) traces miss.  For each case [m, [[u, v], ...]]:
#  (1) transitive coset actions of G_m = <x,y | m> of index <= MAXIDX (LowIndexSubgroupsFpGroupIterator);
#  (2) for the pairs left: elementary abelian p-layers (p <= 23 dividing the torsion of H^ab) above the preimages H of the
#      subgroups of index <= 60 of every non-solvable image found in (1) (the method that decided the Round 38 open pair).
# A pair is separated when u is conjugate neither to v nor to v^-1 in the image; output lines "PERM kadj39 m u v n ximg yimg"
# (round36_coord_sepcheck.py format, flag "# ctype-differs") when the cycle types differ, else "GAPONLY kadj39 m u v n ximg yimg
# # same-ctype |Q| = ..." (round39_kadj_gaponly2perm.py turns those with small |Q| into PERM lines); "OPEN kadj39 m u v" otherwise.
# Usage: gap -q -o 3g <cases file defining `cases`> round39_kadj_hardgap3.g < /dev/null   (MAXIDX, OUTFILE, TLIMIT (ms per class,
# for the low-index stage; 0 = none), TLAYER, QMAX set in the cases file, see round39_kadj_mkcases.py).  Output goes through a
# stream with line formatting off.
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
if not IsBound(TLIMIT) then TLIMIT := 0; fi;
if not IsBound(TLAYER) then TLAYER := 0; fi;
if not IsBound(QMAX) then QMAX := 40320; fi;
OUT := OutputTextFile(OUTFILE, true);; SetPrintFormattingStatus(OUT, false);;
Wd := function(s) local w, c; w := One(F); for c in s do if c='x' then w:=w*x; elif c='X' then w:=w*x^-1; elif c='y' then w:=w*y; elif c='Y' then w:=w*y^-1; fi; od; return w; end;;
GAPONLY := [];;
Emit := function(m, pr, a, b, n) local uu, vv, Q, same;
  uu := MappedWord(Wd(pr[1]), [x,y], [a,b]);; vv := MappedWord(Wd(pr[2]), [x,y], [a,b]);;
  same := CycleStructurePerm(uu) = CycleStructurePerm(vv) and NrMovedPoints(uu) = NrMovedPoints(vv);
  if same then
    # equal cycle types: not line-checkable; keep the first GAP-certified non-conjugacy as a fallback and keep searching
    if not ForAny(GAPONLY, z -> z[1] = m and z[2] = pr) then
      Q := Group(a, b);;
      if not (IsConjugate(Q, uu, vv) or IsConjugate(Q, uu, vv^-1)) then
        Add(GAPONLY, [m, pr, Concatenation("GAPONLY kadj39 ", m, " ", pr[1], " ", pr[2], " ", String(n), " ",
          JoinStringsWithSeparator(List(ListPerm(a, n) - 1, String), ","), " ", JoinStringsWithSeparator(List(ListPerm(b, n) - 1, String), ","),
          "  # same-ctype |Q| = ", String(Size(Q)), "\n")]);
      fi;
    fi;
    return false;
  fi;
  AppendTo(OUT, "PERM kadj39 ", m, " ", pr[1], " ", pr[2], " ", n, " ", JoinStringsWithSeparator(List(ListPerm(a, n) - 1, String), ","), " ",
           JoinStringsWithSeparator(List(ListPerm(b, n) - 1, String), ","), "  # ctype-differs\n");
  return true;
end;;
for cs in cases do
  m := cs[1];; todo := ShallowCopy(cs[2]);; G := F / [Wd(m)];; nonsolv := [];; t0 := Runtime();;
  it := LowIndexSubgroupsFpGroupIterator(G, MAXIDX);;
  while not IsDoneIterator(it) and Length(todo) > 0 and (TLIMIT = 0 or Runtime() - t0 < TLIMIT) do
    H := NextIterator(it);; n := Index(G, H);; if n = 1 then continue; fi;
    hom := FactorCosetAction(G, H);; a := Image(hom, G.1);; b := Image(hom, G.2);; Q := Group(a, b);;
    if not IsSolvableGroup(Q) and Size(Q) <= QMAX then Add(nonsolv, [H, hom]); fi;
    for pr in ShallowCopy(todo) do if Emit(m, pr, a, b, n) then Remove(todo, Position(todo, pr)); fi; od;
  od;
  Print(m, ": after index <= ", MAXIDX, " (", Runtime() - t0, " ms) left ", Length(todo), ", non-solvable images ", Length(nonsolv), "\n");
  t1 := Runtime();;
  for ns in nonsolv do
    if Length(todo) = 0 or (TLAYER > 0 and Runtime() - t1 > TLAYER) then break; fi;
    hom := ns[2];; Q := Image(hom);;
    for c in ConjugacyClassesSubgroups(Q) do
      if Length(todo) = 0 or (TLAYER > 0 and Runtime() - t1 > TLAYER) then break; fi;
      S := Representative(c);; k := Index(Q, S);; if k > 60 or k = 1 then continue; fi;
      H := PreImage(hom, S);; ai := AbelianInvariants(H);; iso := IsomorphismFpGroup(H);; Hf := Range(iso);;
      for p in Filtered([2,3,5,7,11,13,17,19,23], q -> ForAny(ai, d -> d <> 0 and d mod q = 0)) do
        if Length(todo) = 0 then break; fi;
        ep := EpimorphismPGroup(Hf, p, 1);; LayQ := Range(ep);; r := Length(Pcgs(LayQ));;
        # hyperplane layers first: K_lambda = preimage of a maximal subgroup of the elementary abelian quotient (degree k*p);
        # each is a quotient of the full layer action and gives line-checkable separations when cycle types differ
        if (p^r - 1) / (p - 1) <= 400 then
          for M in MaximalSubgroups(LayQ) do
            if Length(todo) = 0 or (TLAYER > 0 and Runtime() - t1 > TLAYER) then break; fi;
            K := PreImage(iso, PreImage(ep, M));; n := Index(G, K);;
            h2 := FactorCosetAction(G, K);; a := Image(h2, G.1);; b := Image(h2, G.2);;
            for pr in ShallowCopy(todo) do if Emit(m, pr, a, b, n) then Remove(todo, Position(todo, pr)); fi; od;
          od;
        fi;
        if Length(todo) = 0 or k * p^r > 20000 then continue; fi;
        K := PreImage(iso, Kernel(ep));; n := Index(G, K);;
        h2 := FactorCosetAction(G, K);; a := Image(h2, G.1);; b := Image(h2, G.2);;
        for pr in ShallowCopy(todo) do if Emit(m, pr, a, b, n) then Remove(todo, Position(todo, pr)); fi; od;
      od;
    od;
  od;
  Print(m, ": left after layers ", Length(todo), " ", todo, "\n");
  for pr in todo do
    z := Filtered(GAPONLY, z -> z[1] = m and z[2] = pr);;
    if Length(z) > 0 then AppendTo(OUT, z[1][3]); else AppendTo(OUT, "OPEN kadj39 ", m, " ", pr[1], " ", pr[2], "\n"); fi;
  od;
od;
CloseStream(OUT);
QUIT;
