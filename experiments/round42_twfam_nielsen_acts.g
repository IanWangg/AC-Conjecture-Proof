# Round 42 twfam (research/round-42-twfam.md §3.2): transitive actions of G5 = <x,y | x^5 y^2> of degree <= 12 in which
# (x^6, y^5) differs from (x, y) (the centre z = x^5 acts non-trivially), |image| <= 3000; input for round42_twfam_nielsen.py.
# usage (from experiments/): gap -q -o 2g round42_twfam_nielsen_acts.g < /dev/null
F := FreeGroup(2); G := F / [F.1^5 * F.2^2];
subs := LowIndexSubgroupsFpGroup(G, 12);
out := OutputTextFile("../results/round42_twfam_nielsen_acts.txt", false); SetPrintFormattingStatus(out, false);
cnt := 0;
for H in subs do
  n := Index(G, H); if n < 2 then continue; fi;
  hom := FactorCosetAction(G, H); px := Image(hom, G.1); py := Image(hom, G.2);
  if px^6 = px and py^5 = py then continue; fi;
  Q := Group(px, py); if Size(Q) > 3000 then continue; fi;
  cnt := cnt + 1;
  AppendTo(out, n, " ", Size(Q), " ", ListPerm(px, n), " ", ListPerm(py, n), "\n");
od;
CloseStream(out); Print("actions with z nontrivial and |Q| <= 3000: ", cnt, " of ", Length(subs) - 1, "\n");
QUIT;
