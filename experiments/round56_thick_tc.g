# round56_thick_tc.g -- Round 56, track thick.  Written for this round (research/round-56-thick.md section 2.2).
# Todd-Coxeter coset enumeration over the trivial subgroup for each key of KEYFILE (one key r1,r2,r3 per line,
# capital letters = inverses), with a coset limit MAXC.  Output per key:  key<TAB>INDEX n  (the enumeration closed: the
# group has order n; n = 1 would prove the group trivial)  or  key<TAB>NOCLOSE MAXC  (the limit was reached: no
# conclusion).  Run:  gap -q -o 2g -c 'KEYFILE := "keys.txt"; MAXC := 2000000;' round56_thick_tc.g < /dev/null
SizeScreen([4096, 24]);
F := FreeGroup("x", "y", "z");
W := function(s) local w, c, i;
  w := One(F);
  for c in s do
    i := Position("xyz", LowercaseChar(c));
    if c in "XYZ" then w := w * GeneratorsOfGroup(F)[i]^-1; else w := w * GeneratorsOfGroup(F)[i]; fi;
  od;
  return w;
end;
inp := InputTextFile(KEYFILE);
line := ReadLine(inp);
while line <> fail do
  key := Filtered(line, c -> c in "xyzXYZ,");
  if Length(key) > 0 then
    T := CosetTableFromGensAndRels(GeneratorsOfGroup(F), List(SplitString(key, ","), W), [] : max := MAXC, silent := true);
    if T = fail then
      Print(key, "\tNOCLOSE ", MAXC, "\n");
    else
      Print(key, "\tINDEX ", Length(T[1]), "\n");
    fi;
  fi;
  line := ReadLine(inp);
od;
QUIT;
