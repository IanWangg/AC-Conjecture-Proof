# Round 55 en (research/round-55-en.md §1.3): matrix certificates for level-3 separations.  Builds P = G_W / K'K^l
# (pc group) and A as in round55_en_level3fine.g, picks the smallest quotient R = P/N (N normal in P, N inside A) that
# separates the largest number of candidates, computes all irreducible representations of R over GF(q) and prints, for
# the representation separating the most candidates by traces (tr t not in {tr s, tr s^-1}), the matrices of x and y as
# integer lists (entries 0..q-1) in a line 'MATREP W s q n A B' followed by '  t trace ...' lines; checker:
# experiments/round55_en_matcheck.py.  Usage: Read this file; Level3Rep(W, s, ts, deg, msize, l, baseindex, q).
SizeScreen([4096, 24]);
Read("/home/user/ac-conjecture-proof/experiments/round55_en_level3.g");
Level3Rep := function(W, s, ts, deg, msize, l, baseindex, q)
  local G, L, bases, H, hom, M, K, iso, Kfp, Aep, Lk, act, Q, a, b, pciso, P, pa, pb, ev, sP, tP, homPM, A, NS, N, nat, R,
        cnt, bestc, bestN, i, sR, tR, irr, gens, m, rh, ra, rb, mev, trs, trsi, sc, bestm, bestsc, tr, line, sep, ok, ints;
  G := F / [w2f(W)];
  L := LowIndexSubgroupsFpGroup(G, deg);
  bases := Filtered(L, H -> Index(G, H) = deg and Size(Image(FactorCosetAction(G, H))) = msize);
  H := bases[baseindex];
  hom := FactorCosetAction(G, H); M := Image(hom); K := Kernel(hom);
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
  NS := Filtered(NormalSubgroups(P), N -> IsSubset(A, N));
  Sort(NS, function(u, v) return Size(u) > Size(v); end);
  bestc := -1; bestN := fail;
  for N in NS do
    nat := NaturalHomomorphismByNormalSubgroup(P, N); R := Image(nat); sR := Image(nat, sP);
    cnt := Number([1 .. Length(ts)], i -> not IsConjugate(R, Image(nat, tP[i]), sR) and not IsConjugate(R, Image(nat, tP[i]), sR^-1));
    if cnt > bestc then bestc := cnt; bestN := N; fi;
  od;
  nat := NaturalHomomorphismByNormalSubgroup(P, bestN); R := Image(nat);
  Print("QUOTIENT |R| ", Size(R), " ", StructureDescription(R), " separates ", bestc, " (conjugacy in R)\n");
  ra := Image(nat, pa); rb := Image(nat, pb);
  irr := IrreducibleModules(R, GF(q), 0);
  gens := irr[1];
  bestsc := -1; bestm := fail;
  for m in irr[2] do
    rh := GroupHomomorphismByImagesNC(R, Group(m.generators), gens, m.generators);
    mev := w -> MappedWord(w2f(w), [fx, fy], [Image(rh, ra), Image(rh, rb)]);
    trs := TraceMat(mev(s)); trsi := TraceMat(mev(s)^-1);
    sc := Number(ts, t -> not TraceMat(mev(t)) in [trs, trsi]);
    Print("  irrep dim ", m.dimension, " separates by trace ", sc, "\n");
    if sc > bestsc then bestsc := sc; bestm := m; fi;
  od;
  m := bestm;
  rh := GroupHomomorphismByImagesNC(R, Group(m.generators), gens, m.generators);
  mev := w -> MappedWord(w2f(w), [fx, fy], [Image(rh, ra), Image(rh, rb)]);
  ints := mat -> JoinStringsWithSeparator(List(Flat(mat), e -> String(IntFFE(e))), ",");
  Print("MATREP ", W, " ", s, " ", q, " ", m.dimension, " ", ints(mev("x")), " ", ints(mev("y")), "\n");
  trs := TraceMat(mev(s)); trsi := TraceMat(mev(s)^-1);
  for i in [1 .. Length(ts)] do
    tr := TraceMat(mev(ts[i]));
    if tr in [trs, trsi] then sep := "OPEN"; else sep := "SEP"; fi;
    Print("  ", ts[i], " ", sep, " tr_t ", IntFFE(tr), " tr_s ", IntFFE(trs), " tr_s^-1 ", IntFFE(trsi), "\n");
  od;
end;
