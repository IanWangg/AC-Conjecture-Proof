# Round 55 en (research/round-55-en.md §1.3): refine a level-3 separation.  For W, a metabelian base G_W -> M of degree
# deg (|M| = msize) and a prime l, build Q = G_W / K'K^l (K = kernel of the base) as in round55_en_level3.g, pass to a
# pc presentation P, let A = kernel(P -> M) (elementary abelian, an F_l M-module), and for every normal subgroup N of P
# inside A test the candidates in P/N ('K' = t conjugate to neither s nor s^-1 in P/N).  Prints, per candidate, the
# smallest |P/N| that separates, the conjugation action of x, y on A (matrices over GF(l) in a pcgs basis of A) and,
# for the smallest separating quotients, a small faithful permutation representation with the fixed-point test
# nfix(t^k) <> nfix(s^k) (k | exponent) used by the Lean/permcheck certificates.
# Usage: Read this file; Level3Fine(W, s, ts, deg, msize, l, baseindex).
Read("/home/user/ac-conjecture-proof/experiments/round55_en_level3.g");
Level3Fine := function(W, s, ts, deg, msize, l, baseindex)
  local G, L, bases, H, hom, M, K, iso, Kfp, Aep, Lk, act, Q, a, b, pciso, P, ev, sP, tP, homPM, A, NS, best, bestN, N, nat, R, sR, tR, res, i, pa, pb, cand, perm, deg2, ps, pt, k, ks, fs, ft, found, ord, mats, pcA, g, j, Rp;
  G := F / [w2f(W)];
  L := LowIndexSubgroupsFpGroup(G, deg);
  bases := Filtered(L, H -> Index(G, H) = deg and Size(Image(FactorCosetAction(G, H))) = msize);
  H := bases[baseindex];
  hom := FactorCosetAction(G, H); M := Image(hom); K := Kernel(hom);
  Print("BASE ", baseindex, " of ", Length(bases), " K_ab ", AbelianInvariants(K), " x ", Image(hom, G.1), " y ", Image(hom, G.2), "\n");
  iso := IsomorphismFpGroup(K); Kfp := Range(iso);
  Aep := EpimorphismPGroup(Kfp, l, 1);
  Lk := PreImage(iso, Kernel(Aep));
  act := FactorCosetAction(G, Lk); Q := Image(act);
  a := Image(act, G.1); b := Image(act, G.2);
  pciso := IsomorphismPcGroup(Q); P := Image(pciso);
  pa := Image(pciso, a); pb := Image(pciso, b);
  ev := w -> MappedWord(w2f(w), [fx, fy], [pa, pb]);
  sP := ev(s); tP := List(ts, ev);
  homPM := GroupHomomorphismByImages(P, M, [pa, pb], [Image(hom, G.1), Image(hom, G.2)]);
  A := Kernel(homPM);
  Print("|P| ", Size(P), " |A| ", Size(A), " elementary abelian ", IsElementaryAbelian(A), " order(s) ", Order(sP), "\n");
  pcA := Pcgs(A);
  mats := List([pa, pb], g -> List(pcA, v -> List(ExponentsOfPcElement(pcA, v^g), e -> e * One(GF(l)))));
  Print("MATS x ", mats[1], " y ", mats[2], "\n");
  NS := Filtered(NormalSubgroups(P), N -> IsSubset(A, N));
  Sort(NS, function(u, v) return Size(u) > Size(v); end);
  Print("normal subgroups of P inside A: ", Length(NS), "\n");
  best := List(ts, t -> 0); bestN := List(ts, t -> fail);
  for N in NS do
    nat := NaturalHomomorphismByNormalSubgroup(P, N); R := Image(nat);
    sR := Image(nat, sP); res := "";
    for i in [1 .. Length(ts)] do
      tR := Image(nat, tP[i]);
      if not IsConjugate(R, tR, sR) and not IsConjugate(R, tR, sR^-1) then
        Append(res, "K");
        if best[i] = 0 or Size(R) < best[i] then best[i] := Size(R); bestN[i] := N; fi;
      else Append(res, "-"); fi;
    od;
    Print("  |A/N| ", Size(A) / Size(N), " |P/N| ", Size(R), " ", res, "\n");
  od;
  Print("BEST ", best, "\n");
  # certificates for the smallest separating quotients: small permutation representation and fixed-point test
  for i in [1 .. Length(ts)] do
    if best[i] = 0 then Print("CERT ", i, " ", ts[i], " none\n"); continue; fi;
    nat := NaturalHomomorphismByNormalSubgroup(P, bestN[i]); R := Image(nat);
    perm := IsomorphismPermGroup(R); Rp := Image(perm);
    perm := CompositionMapping(SmallerDegreePermutationRepresentation(Rp), perm); Rp := Image(perm);
    deg2 := LargestMovedPoint(Rp);
    ps := Image(perm, Image(nat, sP)); pt := Image(perm, Image(nat, tP[i]));
    found := 0; ord := Lcm(Order(ps), Order(pt));
    for k in DivisorsInt(ord) do
      if NrMovedPoints(Rp) > 0 then
        fs := deg2 - NrMovedPoints(ps^k); ft := deg2 - NrMovedPoints(pt^k);
        if fs <> ft then found := k; break; fi;
      fi;
    od;
    Print("CERT ", i, " ", ts[i], " |R| ", Size(R), " ", StructureDescription(R), " degree ", deg2, " k ", found,
          " rational class equal ", ForAny(PrimeResidues(Order(ps)), j -> IsConjugate(R, Image(nat, tP[i]), Image(nat, sP)^j)),
          " x ", ListPerm(Image(perm, Image(nat, pa)), deg2), " y ", ListPerm(Image(perm, Image(nat, pb)), deg2), "\n");
  od;
end;
