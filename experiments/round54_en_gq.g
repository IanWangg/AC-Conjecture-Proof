# Round 54 en (research/round-54-en.md §3.2): GAP GQuotients test for survivor pairs.  Usage: gap -q -o 2g, Read this file,
# then call TryPair(W, s, [t1, t2, ...], LIST) for one of the group lists below (output: SEP / '# W H epis n open m' / OPEN lines).
# Runs made in Round 54: run 1 = groups1 on the first 6 open relators (A11 too slow, stopped); run 2 = groups2 on the other 12;
# run 3 = groupsA + groupsB on the remaining open pairs.  SEP records -> round54_en_gq2cert.py -> round52_en_permcheck.py.
F := FreeGroup("x","y");; fx := F.1;; fy := F.2;;
w2f := function(w) local r, ch; r := One(F); for ch in w do
  if ch='x' then r:=r*fx; elif ch='X' then r:=r*fx^-1; elif ch='y' then r:=r*fy; else r:=r*fy^-1; fi; od; return r; end;
ev := function(w, a, b) local r, ch; r := (); for ch in w do
  if ch='x' then r:=r*a; elif ch='X' then r:=r*a^-1; elif ch='y' then r:=r*b; else r:=r*b^-1; fi; od; return r; end;
ctype := function(g, n) return Collected(CycleLengths(g, [1..n])); end;
TryPair := function(W, s, ts, groups)
  local G, H, nm, epis, e, a, b, open, t, gt, gs, n, res;
  G := F / [w2f(W)];
  open := ShallowCopy(ts);
  for H in groups do
    if open = [] then break; fi;
    nm := H[1]; n := LargestMovedPoint(H[2]);
    epis := GQuotients(G, H[2]);
    for e in epis do
      a := Image(e, G.1); b := Image(e, G.2);
      for t in ShallowCopy(open) do
        gt := ev(t, a, b); gs := ev(s, a, b);
        if not IsConjugate(H[2], gt, gs) and not IsConjugate(H[2], gt, gs^-1) then
          Print("SEP ", W, " ", s, " ", t, " ", nm, " ", n, " ", ListPerm(a, n), " ", ListPerm(b, n), " ctype_t ", ctype(gt, n), " ctype_s ", ctype(gs, n), "\n");
          open := Filtered(open, u -> u <> t);
        fi;
      od;
    od;
    Print("# ", W, " ", nm, " epis ", Length(epis), " open ", Length(open), "\n");
  od;
  for t in open do Print("OPEN ", W, " ", s, " ", t, "\n"); od;
end;
groups1 := [ ["PSL(3,3)", PSL(3,3)], ["PSL(2,8)", PSL(2,8)], ["PSL(2,16)", PSL(2,16)], ["PSU(3,3)", Image(IsomorphismPermGroup(PSU(3,3)))],
  ["M11", MathieuGroup(11)], ["PSL(3,4)", PSL(3,4)], ["PSp(4,3)", Image(IsomorphismPermGroup(PSp(4,3)))], ["PSL(2,25)", PSL(2,25)],
  ["PSL(2,27)", PSL(2,27)], ["M12", MathieuGroup(12)], ["A10", AlternatingGroup(10)], ["PSL(2,32)", PSL(2,32)], ["PSL(2,49)", PSL(2,49)],
  ["PSU(3,4)", Image(IsomorphismPermGroup(PSU(3,4)))], ["Sz(8)", Image(IsomorphismPermGroup(SuzukiGroup(IsPermGroup, 8)))],
  ["PSL(3,5)", PSL(3,5)], ["A11", AlternatingGroup(11)] ];
groups2 := Concatenation(groups1{[1..16]}, [ ["PSU(3,5)", Image(IsomorphismPermGroup(PSU(3,5)))], ["J1", PrimitiveGroup(266, 1)],
  ["M22", MathieuGroup(22)] ]);
J2 := First(AllPrimitiveGroups(NrMovedPoints, 100), g -> Size(g) = 604800);;
groupsA := groups2{[17..19]};
groupsB := [ ["PSL(3,7)", PSL(3,7)], ["PSp(4,4)", Image(IsomorphismPermGroup(PSp(4,4)))], ["PSL(4,3)", PSL(4,3)], ["J2", J2],
  ["M23", MathieuGroup(23)], ["PSL(3,8)", PSL(3,8)] ];
# (in the runs, every group was given as Image(IsomorphismPermGroup(.)); the orders printed were checked against the ATLAS)
# Example (run 2, first relator):
# TryPair("xxxxxxxxxyXXXXXXXXyyXYYYXYxyyyxyyyxYY", "xyXYYYXYYYXyxyyy", ["XXXYxxY"], groups2);
