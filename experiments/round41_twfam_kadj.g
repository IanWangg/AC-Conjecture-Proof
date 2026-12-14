# Round 41 twfam: separator for the open (K_adj) pairs of Round 40.
# For G_W = <x,y | W>: all transitive actions of degree <= NI (base actions, LowIndexSubgroupsFpGroupIterator), then
# breadth-first "hyperplane layers": for a subgroup H of index k, the kernels H1 of epimorphisms H -> Z/p (p in PL)
# give actions of G_W of degree k*p (depth 1), and again inside H1 (depth 2).  A pair (u, t) is separated when
# u and t have different cycle types in some action (then u is not conjugate to t^{+-1} in G_W).
# Input variables (defined by a preceding input file): WW, PAIRS, NI, PL, MAXSUB (hyperplanes per subgroup and prime),
# DMAX (max degree), DEPTH (<= 2), OUT (output file, PERM lines in round36_coord_sepcheck.py format), BUDGET (CPU ms).
Fr := FreeGroup("a", "b");
ToW := function(s)
  local r, ch;
  r := One(Fr);
  for ch in s do
    if ch = 'x' then r := r*Fr.1; elif ch = 'X' then r := r*Fr.1^-1;
    elif ch = 'y' then r := r*Fr.2; elif ch = 'Y' then r := r*Fr.2^-1; fi;
  od;
  return r;
end;
G := Fr / [ToW(WW)];
open := List(PAIRS, x -> true);
OS := OutputTextFile(OUT, true); SetPrintFormattingStatus(OS, false);
nsep := 0; ntest := 0; nerr := 0;  # nerr kept for the summary line (always 0 now)
T0 := Runtime();
TestAction := function(hom, deg, tag)
  local px, py, i, u, t, cu, ct;
  ntest := ntest + 1;
  px := Image(hom, G.1); py := Image(hom, G.2);
  for i in [1..Length(PAIRS)] do
    if open[i] then
      u := MappedWord(ToW(PAIRS[i][1]), [Fr.1, Fr.2], [px, py]);
      t := MappedWord(ToW(PAIRS[i][2]), [Fr.1, Fr.2], [px, py]);
      cu := Collected(CycleLengths(u, [1..deg])); ct := Collected(CycleLengths(t, [1..deg]));
      if cu <> ct then
        open[i] := false; nsep := nsep + 1;
        AppendTo(OS, "PERM twfam41 ", WW, " ", PAIRS[i][1], " ", PAIRS[i][2], " ", deg, " ",
          JoinStringsWithSeparator(List([1..deg], j -> String(j^px - 1)), ","), " ",
          JoinStringsWithSeparator(List([1..deg], j -> String(j^py - 1)), ","), "\n");
        Print("SEP ", i, " ", tag, " deg ", deg, "\n");
      fi;
    fi;
  od;
end;
# Hyperplane layer computed directly from the permutation action (no fp-subgroup words): H = Stab(1) in the action
# (px, py) on [1..k]; Hom(H, Z/p) is the space of F_p-labellings of the non-tree Schreier edges that sum to zero along
# every lift of the relator W (Reidemeister-Schreier); each nonzero labelling chi gives the action of G_W on the
# cosets of ker(chi): (i, a)^g = (i^g, a + chi(i, g)), degree k*p.
LayerActions := function(px, py, k, p)
  local gens, visited, queue, tree, i, j, g, idx, ncol, rows, i0, cur, row, letter, M, sols, res, seen, f, tries,
        mkperm, chi, wl;
  gens := [px, py];
  tree := List([1..k], i -> [false, false]);
  visited := List([1..k], i -> false); visited[1] := true; queue := [1];
  while queue <> [] do
    i := Remove(queue, 1);
    for g in [1, 2] do
      j := i ^ gens[g];
      if not visited[j] then visited[j] := true; tree[i][g] := true; Add(queue, j); fi;
      j := i ^ (gens[g]^-1);
      if not visited[j] then visited[j] := true; tree[j][g] := true; Add(queue, j); fi;
    od;
  od;
  idx := List([1..k], i -> [0, 0]); ncol := 0;
  for i in [1..k] do for g in [1, 2] do
    if not tree[i][g] then ncol := ncol + 1; idx[i][g] := ncol; fi;
  od; od;
  if ncol = 0 then return []; fi;
  wl := LetterRepAssocWord(ToW(WW));
  rows := [];
  for i0 in [1..k] do
    row := List([1..ncol], j -> 0); cur := i0;
    for letter in wl do
      g := AbsInt(letter);
      if letter > 0 then
        if idx[cur][g] > 0 then row[idx[cur][g]] := row[idx[cur][g]] + 1; fi;
        cur := cur ^ gens[g];
      else
        cur := cur ^ (gens[g]^-1);
        if idx[cur][g] > 0 then row[idx[cur][g]] := row[idx[cur][g]] - 1; fi;
      fi;
    od;
    if cur <> i0 then Error("relator does not close"); fi;
    Add(rows, row);
  od;
  M := TransposedMat(rows) * One(GF(p));
  sols := NullspaceMat(M);
  if Length(sols) = 0 then return []; fi;
  mkperm := function(f)
    local imgs, gg, i, a, ch;
    imgs := [];
    for gg in [1, 2] do
      imgs[gg] := [];
      for a in [0..p-1] do for i in [1..k] do
        if idx[i][gg] > 0 then ch := IntFFE(f[idx[i][gg]]); else ch := 0; fi;
        imgs[gg][a * k + i] := ((a + ch) mod p) * k + (i ^ gens[gg]);
      od; od;
    od;
    return [PermList(imgs[1]), PermList(imgs[2])];
  end;
  res := []; seen := [];
  for f in sols do
    Add(res, mkperm(f)); Add(seen, f);
    if Length(res) >= MAXSUB then return res; fi;
  od;
  tries := 0;
  while Length(res) < Minimum(MAXSUB, (p^Length(sols) - 1) / (p - 1)) and tries < 5 * MAXSUB do
    tries := tries + 1;
    f := List(sols, v -> Random(GF(p))) * sols;
    if IsZero(f) or f in seen then continue; fi;
    Add(seen, f); Add(res, mkperm(f));
  od;
  return res;
end;
ActionOfPerms := function(px, py, deg)
  return GroupHomomorphismByImagesNC(G, Group(px, py), [G.1, G.2], [px, py]);
end;
Alive := function() return Runtime() - T0 < BUDGET and ForAny(open, b -> b); end;
level := [];
it := LowIndexSubgroupsFpGroupIterator(G, NI);
while not IsDoneIterator(it) and Alive() do
  H := NextIterator(it);
  k := Index(G, H);
  if k < 2 then continue; fi;
  hom := FactorCosetAction(G, H);
  TestAction(hom, k, String(k));
  Add(level, [Image(hom, G.1), Image(hom, G.2), k, String(k)]);
od;
nbase := Length(level);
for d in [1..DEPTH] do
  next := [];
  for e in level do
    if not Alive() then break; fi;
    for p in PL do
      if e[3] * p > DMAX or not Alive() then continue; fi;
      for pr in LayerActions(e[1], e[2], e[3], p) do
        if not Alive() then break; fi;
        TestAction(ActionOfPerms(pr[1], pr[2], e[3] * p), e[3] * p, Concatenation(e[4], "/", String(p)));
        if d < DEPTH then Add(next, [pr[1], pr[2], e[3] * p, Concatenation(e[4], "/", String(p))]); fi;
      od;
    od;
  od;
  level := next;
od;
CloseStream(OS);
Print("DONE base ", nbase, " actions ", ntest, " errors ", nerr, " separated ", nsep, " open ", Number(open, b -> b),
      " cpu ", Runtime() - T0, "\n");
QUIT;
