# Round 35 levels: brute-force search for epimorphisms H_4 ->> S onto small simple groups S.
# Run: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round35_levels_h4simple.g < /dev/null'
# direct search: images P,Qe in S with P^2*Qe*P^-2 = Qe^2, (P^-1*Qe)^4 = 1, generating S (P up to conjugacy)
OUT := "round35_levels_h4simple.out";  # output file (relative to the working directory)
PrintTo(OUT, "start\n");
F := FreeGroup("p","q"); p := F.1; q := F.2;
G := F/[p^2*q*p^-2*q^-2, (p^-1*q)^4];
SimpleSearchH4 := function(name, S)
  local cls, res, P, Qe, c, R, cent, t, gens;
  t := Runtime(); res := [];
  for c in ConjugacyClasses(S) do
    P := Representative(c);
    cent := Centralizer(S, P);
    for Qe in S do
      if P^2*Qe*P^-2 = Qe^2 and (P^-1*Qe)^4 = One(S) then
        if Size(Group(P, Qe)) = Size(S) then AddSet(res, [Order(P), Order(Qe)]); fi;
      fi;
    od;
  od;
  AppendTo(OUT, name, " |S|=", Size(S), " generating pairs (ord p, ord q): ", res, " time ", Runtime()-t, "\n");
end;
for r in [5,7,8,9,11,13,16,17,19,23,25,27,29,31,32] do SimpleSearchH4(Concatenation("PSL(2,",String(r),")"), PSL(2,r)); od;
SimpleSearchH4("A7", AlternatingGroup(7)); SimpleSearchH4("PSL(3,3)", PSL(3,3)); SimpleSearchH4("PSU(3,3)", PSU(3,3));
SimpleSearchH4("A8", AlternatingGroup(8)); SimpleSearchH4("PSL(3,4)", PSL(3,4));
for r in [37,41,43,47,49,53,59,61,64,73] do SimpleSearchH4(Concatenation("PSL(2,",String(r),")"), PSL(2,r)); od;
AppendTo(OUT, "done\n");
QUIT;
