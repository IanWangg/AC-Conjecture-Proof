# round56_thick_gq.g -- Round 56, track thick.  Written for this round (research/round-56-thick.md section 2.2).
# A copy of experiments/round55_thick_gq.g (Round 55) in which each GQuotients call runs under CALL_WITH_CATCH with
# BreakOnError := false: GQuotients on these groups can stop with "the coset enumeration has defined more than 50000
# cosets" (inside ExcludedOrders), which aborted the whole Round 55 script.  A target whose call fails is listed as
# name:ERR in the NONE line.  Everything else (targets, output format) is unchanged:
# Non-triviality certificates from epimorphisms onto small simple groups (GAP GQuotients), for orbits on which the
# PSL(2,p) searches (round54_thick_pslsearch.py, round54_thick_tight.py --scan2) found nothing.
# Input: the file named by the GAP variable KEYFILE (one key r1,r2,r3 per line, capital letters = inverses).
# Output (one line per key):  key<TAB>QUOT <group name> (GQuotients) IMG Px ; Py ; Pz      or   key<TAB>NONE <list>
# The permutations are the images of x, y, z in the natural permutation representation of the target group (GAP
# multiplies left to right: the right action of round48_thick_permcheck.py).  Run:
#   gap -q -o 2g -c 'KEYFILE := "keys.txt";' round56_thick_gq.g < /dev/null
SizeScreen([4096, 24]);
BreakOnError := false;
F := FreeGroup("x", "y", "z");
W := function(s) local w, c, i;
  w := One(F);
  for c in s do
    i := Position("xyz", LowercaseChar(c));
    if c in "XYZ" then w := w * GeneratorsOfGroup(F)[i]^-1; else w := w * GeneratorsOfGroup(F)[i]; fi;
  od;
  return w;
end;
TARGETS := [ ["A5", AlternatingGroup(5)], ["PSL(2,7)", PSL(2,7)], ["A6", AlternatingGroup(6)], ["PSL(2,8)", PSL(2,8)],
  ["PSL(2,11)", PSL(2,11)], ["PSL(2,13)", PSL(2,13)], ["PSL(2,17)", PSL(2,17)], ["A7", AlternatingGroup(7)],
  ["PSL(2,19)", PSL(2,19)], ["PSL(2,16)", PSL(2,16)], ["PSL(3,3)", PSL(3,3)], ["PSU(3,3)", PSU(3,3)],
  ["PSL(2,23)", PSL(2,23)], ["PSL(2,25)", PSL(2,25)], ["M11", MathieuGroup(11)], ["PSL(2,27)", PSL(2,27)],
  ["PSL(2,29)", PSL(2,29)], ["PSL(2,31)", PSL(2,31)], ["A8", AlternatingGroup(8)], ["PSL(3,4)", PSL(3,4)],
  ["PSL(2,37)", PSL(2,37)], ["PSU(4,2)", PSU(4,2)], ["Sz(8)", SuzukiGroup(IsPermGroup, 8)], ["PSL(2,32)", PSL(2,32)],
  ["PSL(2,41)", PSL(2,41)], ["PSL(2,43)", PSL(2,43)], ["PSL(2,47)", PSL(2,47)], ["PSL(2,49)", PSL(2,49)],
  ["PSU(3,4)", PSU(3,4)], ["PSL(2,53)", PSL(2,53)], ["M12", MathieuGroup(12)], ["A9", AlternatingGroup(9)] ];
Q := [];
PS := p -> ReplacedString(String(p), " ", "");
inp := InputTextFile(KEYFILE);
line := ReadLine(inp);
while line <> fail do
  key := Filtered(line, c -> c in "xyzXYZ,");
  if Length(key) > 0 then
    G := F / List(SplitString(key, ","), W);
    found := false;
    tried := [];
    for T in TARGETS do
      if not found then
        Add(tried, T[1]);
        Q := CALL_WITH_CATCH(GQuotients, [G, T[2]]);
        if Q[1] = true then Q := Q[2]; else Q := []; tried[Length(tried)] := Concatenation(T[1], ":ERR"); fi;
        if Length(Q) > 0 then
          found := true;
          imgs := List(GeneratorsOfGroup(G), g -> Image(Q[1], g));
          Print(key, "\tQUOT ", T[1], " (GQuotients) IMG ", PS(imgs[1]), " ; ", PS(imgs[2]), " ; ", PS(imgs[3]), "\n");
        fi;
      fi;
    od;
    if not found then Print(key, "\tNONE ", JoinStringsWithSeparator(tried, ","), "\n"); fi;
  fi;
  line := ReadLine(inp);
od;
QUIT;
