# Round 36 torus (copy of experiments/round33_e977_quotsep.g with a short target list (21 groups of order <= 7800, the small
# SL(2,q), S_n, PGL(2,q) moved forward) for a fast first pass; same output format,
# so experiments/round33_e977_permcheck.py re-checks every separation).  Original header:
# Round 33 e977: separate u from v^{+-1} up to conjugacy in G_H = <a,b | H> by epimorphisms onto
# small simple (and quasisimple) groups.  Words use x,y,X,Y for a,b,a^-1,b^-1.
# Usage: gap -q -o 2g experiments/round33_e977_quotsep.g < /dev/null      (the three F-family hub cases)
#    or: gap -q -o 2g -c 'CASEFILE := "file.g";' experiments/round33_e977_quotsep.g < /dev/null
#        where file.g assigns CASES := [ [name, H, u, v], ... ];
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
W := function(s) local w, c;
  w := One(F);
  for c in s do
    if c = 'x' then w := w*a; elif c = 'X' then w := w*a^-1;
    elif c = 'y' then w := w*b; elif c = 'Y' then w := w*b^-1; fi;
  od; return w; end;;
CASES := [
  ["V20b-hub", "xxxxyyyyyyXYYYYY", "xxxxxxyxy", "yyxxxxx"],
  ["F3-hub",   "xxxxyyyyXYYY",     "xxxxxxyxy", "yyxxxxx"],
  ["V22-hub",  "xxxxyyyyyyyXYYYYYY", "xxxxxxyxy", "yyxxxxx"]
];;
if IsBoundGlobal("CASEFILE") then Read(ValueGlobal("CASEFILE")); fi;
TARGETS := [ ["A5", AlternatingGroup(5)], ["SL(2,5)", SL(2,5)], ["S5", SymmetricGroup(5)], ["PSL(2,7)", PSL(2,7)],
  ["SL(2,7)", SL(2,7)], ["PGL(2,7)", PGL(2,7)], ["A6", AlternatingGroup(6)], ["S6", SymmetricGroup(6)], ["SL(2,9)", SL(2,9)],
  ["PGL(2,9)", PGL(2,9)], ["PSL(2,8)", PSL(2,8)], ["PSL(2,11)", PSL(2,11)], ["SL(2,11)", SL(2,11)], ["PSL(2,13)", PSL(2,13)],
  ["SL(2,13)", SL(2,13)], ["PSL(2,17)", PSL(2,17)], ["A7", AlternatingGroup(7)], ["PSL(2,19)", PSL(2,19)], ["PSL(2,16)", PSL(2,16)],
  ["PSL(2,23)", PSL(2,23)], ["PSL(2,25)", PSL(2,25)] ];;
if IsBoundGlobal("FULLTARGETS") then
TARGETS := [ ["A5", AlternatingGroup(5)], ["PSL(2,7)", PSL(2,7)], ["A6", AlternatingGroup(6)],
  ["PSL(2,8)", PSL(2,8)], ["PSL(2,11)", PSL(2,11)], ["PSL(2,13)", PSL(2,13)], ["PSL(2,17)", PSL(2,17)],
  ["A7", AlternatingGroup(7)], ["PSL(2,19)", PSL(2,19)], ["PSL(2,16)", PSL(2,16)], ["PSL(2,23)", PSL(2,23)],
  ["PSL(2,25)", PSL(2,25)], ["PSL(2,27)", PSL(2,27)], ["PSL(2,29)", PSL(2,29)], ["PSL(2,31)", PSL(2,31)],
  ["PSL(3,3)", PSL(3,3)], ["PSU(3,3)", PSU(3,3)], ["A8", AlternatingGroup(8)], ["PSL(2,32)", PSL(2,32)],
  ["PSL(2,37)", PSL(2,37)], ["PSL(3,4)", PSL(3,4)], ["M11", MathieuGroup(11)], ["PSL(2,41)", PSL(2,41)],
  ["PSL(2,43)", PSL(2,43)], ["PSL(2,47)", PSL(2,47)], ["PSL(2,49)", PSL(2,49)], ["PSL(2,53)", PSL(2,53)],
  ["SL(2,5)", SL(2,5)], ["SL(2,7)", SL(2,7)], ["SL(2,9)", SL(2,9)], ["SL(2,11)", SL(2,11)], ["SL(2,13)", SL(2,13)],
  ["S5", SymmetricGroup(5)], ["S6", SymmetricGroup(6)], ["PGL(2,7)", PGL(2,7)], ["PGL(2,9)", PGL(2,9)],
  ["A9", AlternatingGroup(9)], ["PSL(2,59)", PSL(2,59)], ["PSL(2,61)", PSL(2,61)], ["PSL(2,64)", PSL(2,64)] ];;
fi;
for cs in CASES do
  G := F / [W(cs[2])];;
  u := MappedWord(W(cs[3]), [a,b], GeneratorsOfGroup(G));;
  v := MappedWord(W(cs[4]), [a,b], GeneratorsOfGroup(G));;
  found := false;;
  for tg in TARGETS do
    if found then break; fi;
    Q := tg[2];;
    if not IsPermGroup(Q) then Q := Image(IsomorphismPermGroup(Q)); fi;
    epis := GQuotients(G, Q);;
    nsep := 0;;
    for e in epis do
      U := Image(e, u);; V := Image(e, v);;
      if not (IsConjugate(Q, U, V) or IsConjugate(Q, U, V^-1)) then
        nsep := nsep + 1;
        if not found then
          Print(cs[1], ": SEPARATED by ", tg[1], " (", Length(epis), " epis); orders u,v: ", Order(U), " ", Order(V), "\n");
          Print("   images of a,b: ", List(GeneratorsOfGroup(G), g -> Image(e, g)), "\n");
          found := true;
        fi;
      fi;
    od;
    if not IsBoundGlobal("CASEFILE") then Print(cs[1], " ", tg[1], ": epis ", Length(epis), " separating ", nsep, "\n"); fi;
  od;
  if not found then Print(cs[1], ": no separation in the target list\n"); fi;
od;
QUIT;
