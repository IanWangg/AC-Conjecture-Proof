# Round 55 en (research/round-55-en.md §1): for ONE relator W, every epimorphism G_W -> H (GAP GQuotients, up to Aut(H)) for the
# groups H of a list, with the separation string over ALL candidates (does a single epimorphism separate all of them?).
# 'C' = cycle types of t and s differ in H's permutation representation, 'K' = same cycle type but t is conjugate to neither s nor
# s^-1 in H, 'k' = t -> 1, s -> non-trivial, '-' = no separation.  Usage: gap -q -o 4g; Read this file; AllEpis(W, s, [t...], LIST).
F := FreeGroup("x","y");; fx := F.1;; fy := F.2;;
w2f := function(w) local r, ch; r := One(F); for ch in w do
  if ch='x' then r:=r*fx; elif ch='X' then r:=r*fx^-1; elif ch='y' then r:=r*fy; else r:=r*fy^-1; fi; od; return r; end;
ev := function(w, a, b) local r, ch; r := (); for ch in w do
  if ch='x' then r:=r*a; elif ch='X' then r:=r*a^-1; elif ch='y' then r:=r*b; else r:=r*b^-1; fi; od; return r; end;
AllEpis := function(W, s, ts, groups, extra)
  local G, H, nm, epis, e, a, b, t, gt, gs, n, res, nsep, cs;
  G := F / Concatenation([w2f(W)], List(extra, w2f));
  for H in groups do
    nm := H[1]; n := LargestMovedPoint(H[2]);
    epis := GQuotients(G, H[2]);
    for e in epis do
      a := Image(e, G.1); b := Image(e, G.2); gs := ev(s, a, b);
      cs := Collected(CycleLengths(gs, [1..n]));
      res := ""; nsep := 0;
      for t in ts do
        gt := ev(t, a, b);
        if gt = () and gs <> () then Append(res, "k"); nsep := nsep + 1;
        elif Collected(CycleLengths(gt, [1..n])) <> cs then Append(res, "C"); nsep := nsep + 1;
        elif not IsConjugate(H[2], gt, gs) and not IsConjugate(H[2], gt, gs^-1) then Append(res, "K"); nsep := nsep + 1;
        else Append(res, "-"); fi;
      od;
      Print("EPI ", W, " ", nm, " deg ", n, " sep ", nsep, " ", res, " x ", ListPerm(a, n) - 1, " y ", ListPerm(b, n) - 1, "\n");
    od;
    Print("# ", W, " ", nm, " epis ", Length(epis), "\n");
  od;
end;
P := function(G) return Image(IsomorphismPermGroup(G)); end;;
groupsS := [ ["A5", AlternatingGroup(5)], ["A6", AlternatingGroup(6)], ["PSL(2,7)", PSL(2,7)], ["PSL(2,8)", PSL(2,8)],
  ["A7", AlternatingGroup(7)], ["PSL(2,11)", PSL(2,11)], ["PSL(2,13)", PSL(2,13)], ["A8", AlternatingGroup(8)],
  ["PSL(3,3)", PSL(3,3)], ["PSL(2,16)", PSL(2,16)], ["PSL(2,17)", PSL(2,17)], ["A9", AlternatingGroup(9)],
  ["PSL(2,19)", PSL(2,19)], ["PSU(3,3)", P(PSU(3,3))], ["M11", MathieuGroup(11)], ["PSL(2,23)", PSL(2,23)],
  ["PSL(2,25)", PSL(2,25)], ["PSL(2,27)", PSL(2,27)], ["PSL(3,4)", PSL(3,4)], ["A10", AlternatingGroup(10)],
  ["PSL(2,32)", PSL(2,32)], ["M12", MathieuGroup(12)] ];
