# Round 55 en (research/round-55-en.md §1.6, §3): GAP cross-check of the Fox level-3 test (round55_en_foxlevel3.py,
# round55_en_fox3bar.py) by coset enumeration: for every transitive action of G of degree <= maxdeg with image of order sizeM
# and every prime l with |M| l^r <= maxorder (r = rank of K_ab / l), Q = G / K'K^l as a permutation group; prints
# LEVEL3 l, rank, |Q|, and per candidate K (t conjugate to neither s nor s^-1 in Q) or -.
# usage: gap -q -o 2g, then Read("experiments/round55_en_gapchk_level3.g"); and the calls at the end of this file.
Read("experiments/round55_en_level3.g");   # defines F, fx, fy, w2f
Level3Any := function(W, s, ts, maxdeg, primes, maxorder, sizeM)
  local G, L, H, hom, img, K, iso, Kfp, ab, l, r, A, Lk, Lg, d, act, a, b, sg, tg, cs, ct, res, nsep, t, Q, inv;
  G := F / [w2f(W)];
  L := LowIndexSubgroupsFpGroup(G, maxdeg);
  for H in L do
    if Index(G, H) = 1 then continue; fi;
    hom := FactorCosetAction(G, H); img := Image(hom);
    if Size(img) <> sizeM then continue; fi;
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
      Print("  LEVEL3 l ", l, " rank ", r, " |Q| ", Size(Q), " sep ", nsep, " ", res, "\n");
    od;
  od;
end;

Level3Bar := function(Ws, s, ts, maxdeg, primes, maxorder, sizeM)
  local G, L, H, hom, img, K, iso, Kfp, inv, l, r, A, Lk, act, Q, a, b, d, sg, tg, cs, ct, res, nsep, t;
  G := F / List(Ws, w2f);
  L := LowIndexSubgroupsFpGroup(G, maxdeg);
  for H in L do
    if Index(G, H) = 1 then continue; fi;
    hom := FactorCosetAction(G, H); img := Image(hom);
    if Size(img) <> sizeM then continue; fi;
    K := Kernel(hom); inv := AbelianInvariants(K);
    Print("BASE deg ", Index(G, H), " M = ", StructureDescription(img), " K_ab ", inv, "\n");
    for l in primes do
      r := Number(inv, e -> e = 0 or e mod l = 0);
      if r = 0 then continue; fi;
      if Size(img) * l^r > maxorder then Print("  l ", l, " rank ", r, " too big\n"); continue; fi;
      iso := IsomorphismFpGroup(K); A := EpimorphismPGroup(Range(iso), l, 1);
      Lk := PreImage(iso, Kernel(A));
      act := FactorCosetAction(G, Lk); Q := Image(act);
      a := Image(act, G.1); b := Image(act, G.2); d := Index(G, Lk);
      sg := MappedWord(w2f(s), [fx, fy], [a, b]); res := ""; nsep := 0;
      for t in ts do
        tg := MappedWord(w2f(t), [fx, fy], [a, b]);
        if not IsConjugate(Q, tg, sg) and not IsConjugate(Q, tg, sg^-1) then Append(res, "K"); nsep := nsep + 1;
        else Append(res, "-"); fi;
      od;
      Print("  LEVEL3 l ", l, " rank ", r, " |Q| ", Size(Q), " sep ", nsep, " ", res, "\n");
    od;
  od;
end;
# calls used in Round 55:
# Level3Any("xxxxxxxxyXXXXXXXXyyyyxyyyxyXYYXyxYXYYYXYYYY", "xyXYYYXYYYXyxyyy", ["XYXYYXYXYxyyxyxyyxY"], 8, [2], 130000, 56);
# Level3Any("xxxxxxxxxyXXXXXXXXXyxYXYYYXYYYYXyyyxyyyxyXY", "xyXYYYXYYYXyxyyy", ["XYXYYXYXYxyyxyxyyxY"], 8, [2], 130000, 56);
# Level3Any("xxxxxxxxxyXXXXXXXXXyyyxyyyxyXYYXyxYXYYYXYYY", "xyXYYYXYYYXyxyyy", ["XYXYYXYXYxyyxyxyyxY"], 6, [2], 130000, 120);
# ts := ["XXXYxxY","XXXXYxxxY","XXXXXXXXXXYxxxxxxxxxY","XXXXXXXXXXXXXXXYxxxxxxxxxxxxxxY","XXXXXXXXXXXXXXXXYxxxxxxxxxxxxxxxY","XXXXXXXXXXXXXXXXXXXXXYxxxxxxxxxxxxxxxxxxxxY","XXXXXXXXXXXXXXXXXXXXXXYxxxxxxxxxxxxxxxxxxxxxY"];
# Level3Bar(["xxxxxxxxyXXXXXXXyyyxyyyxYXYYY","XXXXXXXXYxxxxxxxYYYXYYYXyxyyy"], "xyXYYYXYYYXyxyyy", ts, 6, [2, 3, 5, 7], 200000, 120);  (and 60 for A5)
