# Round 42 twfam (research/round-42-twfam.md, Section 1): Conjecture MB in the reformulated form, and relative p-central
# covers as candidate certificates for (TW_fam) on W_t (t = XYYYXyy).
# MBInfo(px, py, D): exact member classes (sections a, b, as round41_twfam_famtest.g), and for each class v:
#   cyc = (K/<<v>> cyclic), met = (K/<<v>> metabelian), inL = (L <= <<v>>), inLL = ([L,L] <= <<v>>), bad = (T ~ t^{+-1}).
#   Proposition MB' (proved in the report): met <=> inLL and cyc <=> inL, where L = [pi N1, pi N2]; viol counts failures.
# CentralCover(px, py, p, maxdeg): generators of E = F/[N,F]N^p (N = kernel of F -> K = <px, py>) acting regularly on
#   K x Z, Z = N/[N,F]N^p = coinvariants of the F_p-cycle space of the Cayley graph of K (left translation = conjugation).
#   Returns rec(x, y, d, n) (|E| = n p^d) or fail if n p^d > maxdeg.
Read("round41_twfam_famtest.g");
MBInfo := function(px, py, D)
  local K, r, pT, pt, N1, N2, L, LL, v, NC, Kv, hq, cyc, met, inL, inLL, isbad, out;
  K := Group(px, py);
  EARLY := false;
  r := FamTest(px, py, D.T, D.t, D.c, D.d, D.a, D.b);
  pT := EvW(D.T, px, py); pt := EvW(D.t, px, py);
  N1 := NormalClosure(K, Subgroup(K, [pT])); N2 := NormalClosure(K, Subgroup(K, [pt]));
  L := CommutatorSubgroup(N1, N2); LL := DerivedSubgroup(L);
  out := rec(order := Size(K), l := Size(L), ll := Size(LL), nW := r.nW, nbad := r.nbad, ncyc := 0, nmet := 0,
             viol := 0, met_and_good := 0);
  for v in Concatenation(r.bad, r.good) do
    NC := NormalClosure(K, Subgroup(K, [v]));
    hq := NaturalHomomorphismByNormalSubgroup(K, NC); Kv := Image(hq);
    cyc := IsCyclic(Kv); met := IsSolvableGroup(Kv) and DerivedLength(Kv) <= 2;
    inL := IsSubset(NC, L); inLL := IsSubset(NC, LL);
    isbad := v in r.bad;
    if cyc then out.ncyc := out.ncyc + 1; fi;
    if met then out.nmet := out.nmet + 1; fi;
    if cyc <> inL or met <> inLL then out.viol := out.viol + 1; fi;
    if met and not isbad then out.met_and_good := out.met_and_good + 1; fi;
  od;
  return out;
end;
CentralCover := function(px, py, p, maxdeg)
  local K, elts, n, gens, R, Lm, one, parent, visited, queue, i, a, b, j, NE, neidx, e, cycleOf, rels, V, U, hom, d,
        Zvecs, cyc, vec, ed, k2, zero, cvec, zlist, zpos, perms, img, z, zi, deg, pathTo, F, basisZ, coords;
  K := Group(px, py); elts := AsSSortedList(K); n := Length(elts); gens := [px, py];
  R := List([1, 2], a -> List([1..n], i -> PositionSorted(elts, elts[i] * gens[a])));
  Lm := List([1, 2], a -> List([1..n], i -> PositionSorted(elts, gens[a] * elts[i])));
  one := PositionSorted(elts, One(K));
  parent := List([1..n], i -> fail); visited := List([1..n], i -> false); visited[one] := true; queue := [one];
  neidx := List([1..n], i -> [0, 0]);  # 0 = undecided; -1 = tree edge; e > 0 non-tree index
  while queue <> [] do
    i := Remove(queue, 1);
    for a in [1, 2] do
      j := R[a][i];
      if not visited[j] then visited[j] := true; parent[j] := [i, a, 1]; neidx[i][a] := -1; Add(queue, j); fi;
      j := Position(R[a], i);
      if not visited[j] then visited[j] := true; parent[j] := [i, a, -1]; neidx[j][a] := -1; Add(queue, j); fi;
    od;
  od;
  NE := [];
  for i in [1..n] do for a in [1, 2] do if neidx[i][a] = 0 then Add(NE, [i, a]); neidx[i][a] := Length(NE); fi; od; od;
  # tree path one -> v as list of [start, a, sign]
  pathTo := function(v)
    local res, pr;
    res := [];
    while v <> one do
      pr := parent[v];
      if pr[3] = 1 then Add(res, [pr[1], pr[2], 1]); else Add(res, [v, pr[2], -1]); fi;
      v := pr[1];
    od;
    return res;
  end;
  F := GF(p); zero := Zero(F);
  rels := [];
  for e in [1..Length(NE)] do
    i := NE[e][1]; a := NE[e][2];
    cyc := Concatenation(pathTo(i), [[i, a, 1]], List(pathTo(R[a][i]), s -> [s[1], s[2], -s[3]]));
    for b in [1, 2] do
      vec := List([1..Length(NE)], s -> zero);
      for ed in cyc do
        k2 := neidx[Lm[b][ed[1]]][ed[2]];
        if k2 > 0 then vec[k2] := vec[k2] + ed[3] * One(F); fi;
      od;
      vec[e] := vec[e] - One(F);
      Add(rels, vec);
    od;
  od;
  V := F^Length(NE);
  U := Subspace(V, rels);
  d := Length(NE) - Dimension(U);
  deg := n * p^d;
  if deg > maxdeg then return rec(fail := true, d := d, n := n); fi;
  hom := NaturalHomomorphismBySubspace(V, U);
  basisZ := Basis(Image(hom));
  coords := function(vv) return List(Coefficients(basisZ, vv), c -> IntFFE(c)); end;
  # cocycle values c(i, a) as integer vectors in F_p^d
  cvec := List([1..n], i -> List([1, 2], function(a)
            local u;
            if neidx[i][a] < 0 then return List([1..d], s -> 0); fi;
            u := List([1..Length(NE)], s -> zero); u[neidx[i][a]] := One(F);
            return coords(Image(hom, u));
          end));
  # points (i, z), z in [0..p^d-1] (base-p digits)
  perms := [];
  for a in [1, 2] do
    img := [];
    for i in [1..n] do
      for zi in [0..p^d - 1] do
        z := CoefficientsQadic(zi, p); while Length(z) < d do Add(z, 0); od;
        z := List([1..d], s -> (z[s] + cvec[i][a][s]) mod p);
        img[(i - 1) * p^d + zi + 1] := (R[a][i] - 1) * p^d + Sum(List([1..d], s -> z[s] * p^(s - 1))) + 1;
      od;
    od;
    Add(perms, PermList(img));
  od;
  return rec(x := perms[1], y := perms[2], d := d, n := n, fail := false);
end;
