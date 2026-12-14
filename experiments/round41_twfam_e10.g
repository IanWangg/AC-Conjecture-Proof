# Round 41 twfam: the degree-10 action of certificates/round40_twcase_witness_famsep.txt as a candidate certificate for
# (TW_fam) on W_t: exact image of W_t (sections) and the upper bound U.  usage (from experiments/): gap -q -o 2g round41_twfam_e10.g < /dev/null
Read("round41_twfam_famtest.g");
data := List(SplitString(StringFile("../results/round41_twfam_t1data.txt"), "\n"), l -> SplitString(l, " "));
data := Filtered(data, l -> Length(l) = 2);
D := rec(); for l in data do D.(l[1]) := l[2]; od;
px := PermList(List([1,0,4,5,7,6,8,9,3,2], j -> j+1)); py := PermList(List([2,3,4,5,9,8,6,7,0,1], j -> j+1));
Print("w trivial: ", EvW(D.w, px, py) = (), "\n");
r := FamTest(px, py, D.T, D.t, D.c, D.d, D.a, D.b);
Print("E10 exact: ", r.order, " idx N1 ", r.n1, " idx N2 ", r.n2, " |L| ", r.l, " classes in W ", r.nW, " bad ", r.nbad, "\n");
r := FamTest(px, py, D.T, D.t, D.c, D.d, fail, fail);
Print("E10 upper: ", r.order, " classes in U ", r.nW, " bad ", r.nbad, "\n");
QUIT;
