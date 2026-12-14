# Round 41 twfam: elementary-abelian layers over the degree-10 action E10 as candidate certificates for (TW_fam) on W_t
# (t = XYYYXyy): for H = Stab(1) (free of rank 11) every F_p-labelling chi of the 11 non-tree Schreier edges gives an
# action of F2 of degree 10p; each is tested exactly (FamTest with sections, early exit).  Budget in CPU ms: BUDGET.
# usage (from experiments/): echo "BUDGET := 600000; PRIMES := [2, 3];" > /tmp/in.g; gap -q -o 2g /tmp/in.g round41_twfam_e10lift.g < /dev/null
Read("round41_twfam_famtest.g");
data := List(SplitString(StringFile("../results/round41_twfam_t1data.txt"), "\n"), l -> SplitString(l, " "));
data := Filtered(data, l -> Length(l) = 2);
D := rec(); for l in data do D.(l[1]) := l[2]; od;
EARLY := true;
if not IsBound(BUDGET) then BUDGET := 600000; fi;
if not IsBound(PRIMES) then PRIMES := [2]; fi;
px := PermList(List([1,0,4,5,7,6,8,9,3,2], j -> j+1)); py := PermList(List([2,3,4,5,9,8,6,7,0,1], j -> j+1));
k := 10; gens := [px, py];
tree := List([1..k], i -> [false, false]); visited := List([1..k], i -> false); visited[1] := true; queue := [1];
while queue <> [] do
  i := Remove(queue, 1);
  for g in [1, 2] do
    j := i ^ gens[g]; if not visited[j] then visited[j] := true; tree[i][g] := true; Add(queue, j); fi;
    j := i ^ (gens[g]^-1); if not visited[j] then visited[j] := true; tree[j][g] := true; Add(queue, j); fi;
  od;
od;
edges := Filtered(Cartesian([1..k], [1, 2]), e -> not tree[e[1]][e[2]]);
Print("non-tree edges: ", Length(edges), "\n");
T0 := Runtime(); ntest := 0; npass := 0; orders := [];
for p in PRIMES do
  # all labellings for p = 2, random ones otherwise
  if p = 2 then
    labs := Filtered(Tuples([0..1], Length(edges)), v -> ForAny(v, a -> a <> 0));
  else
    labs := List([1..3000], r -> List(edges, e -> Random([0..p-1])));
  fi;
  labs := Shuffle(ShallowCopy(labs));
  for lab in labs do
    if Runtime() - T0 > BUDGET then break; fi;
    if ForAll(lab, a -> a = 0) then continue; fi;
    chi := List([1..k], i -> [0, 0]);
    for e in [1..Length(edges)] do chi[edges[e][1]][edges[e][2]] := lab[e]; od;
    imgs := [[], []];
    for g in [1, 2] do for a in [0..p-1] do for i in [1..k] do
      imgs[g][a * k + i] := ((a + chi[i][g]) mod p) * k + (i ^ gens[g]);
    od; od; od;
    qx := PermList(imgs[1]); qy := PermList(imgs[2]);
    if not IsTransitive(Group(qx, qy), [1..k*p]) then continue; fi;
    ntest := ntest + 1;
    r := FamTest(qx, qy, D.T, D.t, D.c, D.d, D.a, D.b);
    AddSet(orders, r.order);
    if r.nbad = 0 and r.nW > 0 then
      npass := npass + 1;
      Print("PASS p ", p, " |K| ", r.order, " x ", ListPerm(qx, k*p), " y ", ListPerm(qy, k*p), "\n");
    fi;
  od;
  Print("p ", p, " tested so far ", ntest, " pass ", npass, " cpu ", Runtime() - T0, "\n");
od;
Print("DONE tested ", ntest, " pass ", npass, " orders ", orders, "\n");
QUIT;
