# Round 35 `stable`: GAP tests on the records written by round35_stable_cover.py --gap FILE.
#   COV[i] = [name, tw, V, g, orbifold relators, w on generators, twisted cell indices, g2, cover relators]
# For each record:
#   (1) Gamma = F_g / orbifold relators; K = kernel of w : Gamma -> Z/2 (index 2), presented by
#       Reidemeister-Schreier (IsomorphismFpGroup of the subgroup); C = F_g2 / cover relators (pi_1(P~)
#       presented directly from the cover).  Check: AbelianInvariants(K) = AbelianInvariants(C) -- a second,
#       independent computation of pi_1(P~); torsion => NOTFREE; else rk = the number of Z summands
#       (= tw-1 for contractible P) is the only possible free rank.
#   (2) decide whether pi_1(P~) is free of rank tw-1 (the hypothesis of Theorem 1.3 of round-35-stable):
#       "FREE"  : SimplifiedFpGroup(C) (or of K) has tw-1 generators and no relator (a proof);
#       "NOTFREE:<reason>" : torsion in the abelianisation of a subgroup of index <= 4, or an epimorphism
#            count onto a finite simple group different from that of the free group of rank tw-1
#            (rank 1: 0 epimorphisms onto any non-abelian simple group; rank 2: 19 onto A5, 57 onto PSL(2,7));
#       "UNDECIDED" otherwise.
# Usage:  gap -q -o 4g  FILE.g  round35_stable_cover.g  (with OUTNAME set first, see the driver below)
#   e.g.  echo 'OUTNAME:="res.txt";; Read("cov.g");; Read("round35_stable_cover.g");;' | gap -q -o 4g

FreeCount := function(rank, G)
  # number of epimorphisms F_rank -> G up to Aut(G), by direct count of generating tuples (rank <= 2)
  local n, els, a, b;
  if rank = 1 then
    if IsCyclic(G) then return 1; else return 0; fi;
  elif rank = 2 then
    if Size(G) = 60 then return 19; fi;
    if Size(G) = 168 then return 57; fi;
  fi;
  return fail;
end;;

TestRecord := function(rec_)
  local name, tw, g, F, rels, G, wg, hom, K, isoK, KK, F2, C, absK, absC, S, SK, ngS, nrS, result,
        r, quo, grp, cnt, fc, L, H, ai, bad, i, targets, ab, rk;
  name := rec_[1]; tw := rec_[2]; g := rec_[4];
  F := FreeGroup(g);
  rels := List(rec_[5], w -> Product(List(w, x -> GeneratorsOfGroup(F)[AbsInt(x)]^SignInt(x))));
  G := F / rels;
  wg := rec_[6];
  # w : G -> Z/2 as a map onto the cyclic group of order 2
  hom := GroupHomomorphismByImages(G, CyclicGroup(IsPermGroup, 2), GeneratorsOfGroup(G),
            List(wg, e -> (1,2)^e));
  if hom = fail then return [name, tw, "ERROR:w-not-hom"]; fi;
  K := Kernel(hom);
  isoK := IsomorphismFpGroup(K);
  KK := Range(isoK);
  F2 := FreeGroup(rec_[8]);
  C := F2 / List(rec_[9], w -> Product(List(w, x -> GeneratorsOfGroup(F2)[AbsInt(x)]^SignInt(x))));
  absK := AbelianInvariants(KK);
  absC := AbelianInvariants(C);
  if SortedList(absK) <> SortedList(absC) then
    return [name, tw, Concatenation("ERROR:abinv ", String(absK), " ", String(absC))];
  fi;
  if ForAny(absC, x -> x <> 0) then
    return [name, tw, Concatenation("NOTFREE:torsion:", String(absC)), -1, -1];
  fi;
  rk := Length(absC);   # the only possible free rank (= tw-1 for contractible P)
  S := SimplifiedFpGroup(C);
  ngS := Length(GeneratorsOfGroup(S)); nrS := Length(RelatorsOfFpGroup(S));
  SK := SimplifiedFpGroup(KK);
  if (ngS = rk and nrS = 0) or (Length(GeneratorsOfGroup(SK)) = rk and Length(RelatorsOfFpGroup(SK)) = 0) then
    return [name, tw, "FREE", ngS, nrS];
  fi;
  # low-index subgroups: torsion in an abelianisation => not free
  L := LowIndexSubgroupsFpGroup(S, 4);
  for H in L do
    ai := AbelianInvariants(H);
    if ForAny(ai, x -> x <> 0) or Length(ai) <> (Index(S, H)) * (rk - 1) + 1 then
      return [name, tw, Concatenation("NOTFREE:lowindex", String(Index(S, H)), ":", String(ai)), ngS, nrS];
    fi;
  od;
  targets := [["A5", AlternatingGroup(5)], ["PSL27", PSL(2,7)], ["A6", AlternatingGroup(6)],
              ["PSL28", PSL(2,8)], ["PSL211", PSL(2,11)], ["PSL213", PSL(2,13)]];
  for r in targets do
    quo := GQuotients(S, r[2]);
    fc := FreeCount(rk, r[2]);
    if rk = 1 and Length(quo) > 0 then
      return [name, tw, Concatenation("NOTFREE:", r[1], ":", String(Length(quo))), ngS, nrS];
    fi;
    if rk = 2 and fc <> fail and Length(quo) <> fc then
      return [name, tw, Concatenation("NOTFREE:", r[1], ":", String(Length(quo))), ngS, nrS];
    fi;
    if rk = 0 and Length(quo) > 0 then
      return [name, tw, Concatenation("NOTFREE:", r[1], ":", String(Length(quo))), ngS, nrS];
    fi;
  od;
  return [name, tw, "UNDECIDED", ngS, nrS];
end;;

RES := [];;
for i in [1..Length(COV)] do
  r := TestRecord(COV[i]);
  Add(RES, r);
  AppendTo(OUTNAME, r, "\n");
od;
