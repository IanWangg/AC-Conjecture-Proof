# Round 35 levels: enumeration + descent (Theorem 2.4) for the root-coordinate windows W_e written by
# experiments/round35_levels_ewindow.py.  Set ECASEFILE, OUT, MLIST, MAXCOS before reading this file, e.g.
#   echo 'ECASEFILE:="ecases.g"; OUT:="ewindow.out"; MLIST:=[2,3,4]; MAXCOS:=50000; Read("experiments/round35_levels_ewindow.g");' | gap -q
Read(ECASEFILE);
DescendE := function(W, g)
  local WW, e1m, e2m, p1, p2, D, M, Mold, A, B, steps;
  WW := DirectProduct(W, W);
  e1m := Embedding(WW, 1); e2m := Embedding(WW, 2);
  p1 := Projection(WW, 1); p2 := Projection(WW, 2);
  D := Subgroup(WW, [Image(e1m, g[1])*Image(e2m, g[2]), Image(e1m, g[2])*Image(e2m, g[3])]);
  M := TrivialSubgroup(W); steps := 0;
  repeat
    Mold := M; steps := steps + 1;
    A := Image(p2, Intersection(D, ClosureGroup(Image(e1m, M), Image(e2m, W))));
    B := Image(p1, Intersection(D, ClosureGroup(Image(e1m, W), Image(e2m, M))));
    M := NormalClosure(W, ClosureGroup(ClosureGroup(M, A), B));
  until Size(M) = Size(Mold);
  return [Size(W) / Size(M), steps];
end;
PrintTo(OUT, "# tower u^ R^ s n m |W_e| |W_e/M| steps\n");
for c in ECASES do
  for m in MLIST do
    ct := CosetTableFromGensAndRels(GeneratorsOfGroup(F), [c[6], c[7], c[8]^m], [] : max := MAXCOS, silent := true);
    if ct = fail then
      AppendTo(OUT, c[1], " ", c[2], " ", c[3], " ", c[4], " ", c[5], " m=", m, " W>", MAXCOS, "\n");
    else
      g := List(ct{[1,3,5]}, PermList);
      W := Group(g);
      res := DescendE(W, g);
      AppendTo(OUT, c[1], " ", c[2], " ", c[3], " ", c[4], " ", c[5], " m=", m, " |W|=", Size(W), " |Wbar|=", res[1], " steps=", res[2], "\n");
    fi;
  od;
od;
AppendTo(OUT, "done\n");
QUIT;
