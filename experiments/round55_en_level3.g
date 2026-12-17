# Round 55 en (research/round-55-en.md §1.3): level-3 (derived length 3) separation test.  For a relator W, a metabelian
# transitive action G_W -> M (from LowIndexSubgroupsFpGroup, image of derived length <= 2) and a prime l, the quotient
# Q = G_W / K'K^l (K = kernel of G_W -> M) is a finite group of derived length <= 3 (an extension of the F_l M-module
# K/K'K^l by M).  For each candidate t: 'C'/'K'/'-' as in round55_en_lowidx.py, computed in the action of G_W on the
# cosets of K'K^l (degree |M| l^r).  Usage: Read this file; Level3(W, s, [t...], maxdeg, primes, maxorder).
F := FreeGroup("x","y");; fx := F.1;; fy := F.2;;
w2f := function(w) local r, ch; r := One(F); for ch in w do
  if ch='x' then r:=r*fx; elif ch='X' then r:=r*fx^-1; elif ch='y' then r:=r*fy; else r:=r*fy^-1; fi; od; return r; end;
Level3 := function(W, s, ts, maxdeg, primes, maxorder)
  local G, L, H, hom, img, K, iso, Kfp, ab, l, r, A, Lk, Lg, d, act, a, b, sg, tg, cs, ct, res, nsep, t, Q, inv;
  G := F / [w2f(W)];
  L := LowIndexSubgroupsFpGroup(G, maxdeg);
  for H in L do
    if Index(G, H) = 1 then continue; fi;
    hom := FactorCosetAction(G, H); img := Image(hom);
    if not IsSolvable(img) or DerivedLength(img) > 2 then continue; fi;
    K := Kernel(hom);
    inv := AbelianInvariants(K);
    Print("BASE ", W, " deg ", Index(G, H), " M = ", StructureDescription(img), " |M| ", Size(img), " K_ab ", inv, "\n");
    for l in primes do
      r := Number(inv, e -> e = 0 or e mod l = 0);
      if r = 0 then continue; fi;
      if Size(img) * l^r > maxorder then Print("  l ", l, " rank ", r, " too big\n"); continue; fi;
      # kernel of K -> K_ab / l
      iso := IsomorphismFpGroup(K); Kfp := Range(iso);
      A := EpimorphismPGroup(Kfp, l, 1);
      Lk := PreImage(iso, Kernel(A));
      Lg := Lk;  # subgroup of G
      act := FactorCosetAction(G, Lg); Q := Image(act);
      a := Image(act, G.1); b := Image(act, G.2); d := Index(G, Lg);
      sg := MappedWord(w2f(s), [fx, fy], [a, b]); cs := ShallowCopy(CycleLengths(sg, [1..d])); Sort(cs);
      res := ""; nsep := 0;
      for t in ts do
        tg := MappedWord(w2f(t), [fx, fy], [a, b]); ct := ShallowCopy(CycleLengths(tg, [1..d])); Sort(ct);
        if ct <> cs then Append(res, "C"); nsep := nsep + 1;
        elif not IsConjugate(Q, tg, sg) and not IsConjugate(Q, tg, sg^-1) then Append(res, "K"); nsep := nsep + 1;
        else Append(res, "-"); fi;
      od;
      Print("  LEVEL3 l ", l, " rank ", r, " |Q| ", Size(Q), " derived length ", DerivedLength(Q), " sep ", nsep, " ", res, "\n");
    od;
  od;
end;
