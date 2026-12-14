# Round 36 coordinator: separation by transitive coset actions of index <= MAXIDX (GAP LowIndexSubgroupsFpGroup).
# Usage: write lowcases.g with  MAXIDX := 9;;  CASES := [ [name, W, u, v], ... ];;  then  gap -q -o 4g experiments/round36_coord_lowidx.g
# Output: name SEPARATED index n |Q| a=<perm> b=<perm>   (images not conjugate in the image group), or NOSEP.
F := FreeGroup("a","b");; a := F.1;; b := F.2;;
Wd := function(s) local w, c; w := One(F);
  for c in s do if c='x' then w:=w*a; elif c='X' then w:=w*a^-1; elif c='y' then w:=w*b; elif c='Y' then w:=w*b^-1; fi; od;
  return w; end;;
Read("lowcases.g");
for cs in CASES do
  G := F / [Wd(cs[2])];;
  found := false;; cnt := 0;;
  for H in LowIndexSubgroupsFpGroup(G, MAXIDX) do
    if found then break; fi;
    if Index(G,H) = 1 then continue; fi;
    cnt := cnt + 1;
    hom := FactorCosetAction(G, H);; Q := Image(hom);;
    pa := Image(hom, G.1);; pb := Image(hom, G.2);;
    U := MappedWord(Wd(cs[3]), [a,b], [pa,pb]);; V := MappedWord(Wd(cs[4]), [a,b], [pa,pb]);;
    if CycleStructurePerm(U) <> CycleStructurePerm(V) or not (IsConjugate(Q,U,V) or IsConjugate(Q,U,V^-1)) then
      Print(cs[1], " SEPARATED index ", Index(G,H), " |Q| = ", Size(Q), " a=", pa, " b=", pb, "\n");
      found := true;
    fi;
  od;
  if not found then Print(cs[1], " NOSEP up to index ", MAXIDX, " (", cnt, " actions)\n"); fi;
od;
QUIT;
