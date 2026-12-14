# Round 38, track census: export of sporadic matrix groups (ATLAS v3 standard generators) for the matrix screen
# experiments/round38_census_mscan.c.  Class representatives of the elements of order 7 and 2 are powers of the
# outputs of the ATLAS "cycW1" straight line program (representatives of the maximal cyclic subgroups), identified
# through the ctbllib power maps; class sizes |S|/|C_S(g)| come from the ctbllib character table.
# Input files (downloaded unchanged from http://atlas.math.rwth-aachen.de/Atlas/v3/spor/<G>/{mtx,words}/) are
# read from the directory ATLASDIR below with AtlasRep's ScanMeatAxeFile / ScanStraightLineProgram.
# Usage: gap -q -o 2g experiments/round38_census_export.g < /dev/null
ATLASDIR := "/tmp/claude-0/s/481689775154/scratchpad/census38/atlas/";;
OUTDIR := "/tmp/claude-0/s/481689775154/scratchpad/census38/";;

ExportMS := function(gens, reps7, reps2, sizes2, p, proj, out)
  local n, str, w, m;
  n := Length(gens[1]);
  str := OutputTextFile(out, false); SetPrintFormattingStatus(str, false);
  w := function(m) local r; for r in m do AppendTo(str, JoinStringsWithSeparator(List(r, e -> String(IntFFE(e))), " "), "\n"); od; end;
  AppendTo(str, p, " ", n, " ", proj, " ", Length(gens), "\n");
  for m in gens do w(m); od;
  AppendTo(str, Length(reps7), "\n"); for m in reps7 do w(m); od;
  AppendTo(str, Length(reps2), "\n");
  for m in [1..Length(reps2)] do AppendTo(str, sizes2[m], "\n"); w(reps2[m]); od;
  CloseStream(str);
end;;

# label "28AB" -> ctbllib class name "28a"
LabelToName := function(lab)
  local i;
  i := First([1..Length(lab)], j -> lab[j] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ");
  return Concatenation(lab{[1..i-1]}, LowercaseString(lab{[i]}));
end;;

SporExport := function(tblname, prefix, genfile, p, out)
  local tbl, names, ords, cents, gens, prg, res, labs, reps, need, ord, c, found, k, i, m, cl, e, size, reps7, reps2, sizes2, cyc, trs, str;
  tbl := CharacterTable(tblname);
  names := ClassNames(tbl); ords := OrdersClassRepresentatives(tbl); cents := SizesCentralizers(tbl);
  gens := [ ScanMeatAxeFile(Concatenation(ATLASDIR, "datagens/", genfile, ".m1")),
            ScanMeatAxeFile(Concatenation(ATLASDIR, "datagens/", genfile, ".m2")) ];
  prg := ScanStraightLineProgram(Concatenation(ATLASDIR, "dataword/", prefix, "-cycW1"));
  res := ResultOfStraightLineProgram(prg.program, gens);
  labs := prg.outputs;
  Print(tblname, ": dimension ", Length(gens[1]), " over GF(", p, "), cyclic outputs ", labs, "\n");
  # check the orders of the outputs against the labels
  for i in [1..Length(res)] do
    m := Int(Filtered(labs[i], ch -> ch in "0123456789"));
    if Order(res[i]) <> m then Error("order mismatch for ", labs[i]); fi;
  od;
  reps7 := []; reps2 := []; sizes2 := [];
  for ord in [7, 2] do
    need := Filtered([1..Length(names)], j -> ords[j] = ord);
    for c in need do
      found := false;
      for i in [1..Length(res)] do
        if found then break; fi;
        m := Order(res[i]);
        if m mod ord <> 0 then continue; fi;
        cl := Position(names, LabelToName(labs[i]));
        if cl = fail then Error("unknown label ", labs[i]); fi;
        if PowerMap(tbl, m / ord)[cl] = c then
          e := res[i]^(m / ord);
          if ord = 7 then Add(reps7, e); else Add(reps2, e); Add(sizes2, Size(tbl) / cents[c]); fi;
          Print("  class ", names[c], " (|C| = ", cents[c], ", size ", Size(tbl) / cents[c], ") = ", labs[i], "^", m / ord, "\n");
          found := true;
        fi;
      od;
      if not found then Error("no representative for ", names[c]); fi;
    od;
  od;
  ExportMS(gens, reps7, reps2, sizes2, p, 0, out);
  # traces (in GF(p)) of all elements of order 11: every class of order 11 is a power of a cyclic output
  trs := [];
  for c in Filtered([1..Length(names)], j -> ords[j] = 11) do
    for i in [1..Length(res)] do
      m := Order(res[i]);
      if m mod 11 <> 0 then continue; fi;
      cl := Position(names, LabelToName(labs[i]));
      if PowerMap(tbl, m / 11)[cl] = c then
        e := res[i]^(m / 11);
        UniteSet(trs, List([1..10], k -> IntFFE(TraceMat(e^k))));
        break;
      fi;
    od;
  od;
  str := OutputTextFile(out, true); SetPrintFormattingStatus(str, false);
  AppendTo(str, Length(trs), " ", JoinStringsWithSeparator(List(trs, String), " "), "\n"); CloseStream(str);
  Print("  exported ", out, "; traces of elements of order 11: ", trs, " (classes of order 11: ",
        names{Filtered([1..Length(names)], j -> ords[j] = 11)}, ")\n");
end;;

SporExport("ON", "ONG1", "ONG1-f3r154B0", 3, Concatenation(OUTDIR, "ms_ON.txt"));
SporExport("HN", "HNG1", "HNG1-f5r133B0", 5, Concatenation(OUTDIR, "ms_HN.txt"));
SporExport("Ly", "LyG1", "LyG1-f5r111B0", 5, Concatenation(OUTDIR, "ms_Ly.txt"));
SporExport("J4", "J4G1", "J4G1-f2r112B0", 2, Concatenation(OUTDIR, "ms_J4.txt"));
QUIT;
