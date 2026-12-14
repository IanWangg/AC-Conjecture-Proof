# Round 42 twfam (research/round-42-twfam.md §1.3): MBInfo on the degree-10 action E10 (R40/R41) and on its relative
# p-central covers E = F/[N,F]N^p, p = 2, 3, 5 (CentralCover), with the exact family test (FamTest, all member classes).
# usage (from experiments/): gap -q -o 2g round42_twfam_e10cover.g < /dev/null
EARLY := false;
Read("round42_twfam_mb.g");
data := List(SplitString(StringFile("../results/round41_twfam_t1data.txt"), "\n"), l -> SplitString(l, " "));
data := Filtered(data, l -> Length(l) = 2);
D := rec(); for l in data do D.(l[1]) := l[2]; od;
px := PermList(List([1,0,4,5,7,6,8,9,3,2], j -> j+1)); py := PermList(List([2,3,4,5,9,8,6,7,0,1], j -> j+1));
Print("E10 ", MBInfo(px, py, D), "\n");

for p in [2, 3, 5] do
  cc := CentralCover(px, py, p, 200000);
  Print("p=", p, " d=", cc.d, "\n");
  if not cc.fail then
    grpE := Group(cc.x, cc.y); Print(" |E| = ", Size(grpE), " expected ", cc.n * p^cc.d, " w(E)=1? ", EvW(D.w, cc.x, cc.y) = (), "\n");
    EARLY := false;
    r := FamTest(cc.x, cc.y, D.T, D.t, D.c, D.d, D.a, D.b);
    Print(" FamTest: nW ", r.nW, " nbad ", r.nbad, "\n");
    Print(" MB: ", MBInfo(cc.x, cc.y, D), "\n");
  fi;
od;
QUIT;
