# Round 44 (track public): exact GAP check of non-freeness of Gamma(P) for all-twisted contractible
# fake surfaces of the FQW tables (Fagan-Quinn-Wolfe, github lucasfagan/Fake-Surfaces), via the
# programme's Lemma 1.1 (R37, proved): if Gamma = <g | w_i^2> is isomorphic to (Z/2)^{*k} and rho is a
# transitive action on the n cosets of H, then H_1(H;Z) = Z^r + (Z/2)^a with
#   a = sum_i fix(rho(w_i)),  r = 1 - n + sum_i #2-cycles(rho(w_i)).
# A subgroup H whose exact AbelianInvariants differ from this prediction certifies "Gamma not free".
# Input: a file written by experiments/round44_public_fqw.py (FLAGGED or ALLTW list of
#   [name, k, [face words as lists of [generator, sign]]]).
# Usage (variables set on the command line):
#   gap -q -o 2g -c 'INFILE:="X.flagged.g";; OUTFILE:="Y.txt";; MAXIDX:=4;; LISTNAME:="FLAGGED";;' \
#       experiments/round44_public_fqw_idx4.g < /dev/null
Read(INFILE);
L := ValueGlobal(LISTNAME);
out := OutputTextFile(OUTFILE, false);;
SetPrintFormattingStatus(out, false);;
ncert := 0;; nflag := 0;; rho := fail;; n := 0;;
for entry in L do
  name := entry[1];; k := entry[2];; faces := entry[3];;
  F := FreeGroup(k);;
  words := List(faces, w -> Product(List(w, gs -> GeneratorsOfGroup(F)[gs[1]]^gs[2]), One(F)));;
  G := F / List(words, w -> w^2);;
  gw := List(words, w -> MappedWord(w, GeneratorsOfGroup(F), GeneratorsOfGroup(G)));;
  found := false;;
  it := LowIndexSubgroupsFpGroupIterator(G, MAXIDX);;
  while not found and not IsDoneIterator(it) do
    H := NextIterator(it);;
    n := Index(G, H);;
    if n > 1 then
      rho := FactorCosetAction(G, H);;
      perms := List(gw, w -> Image(rho, w));;
      a := Sum(perms, p -> n - NrMovedPoints(p));;
      c2 := Sum(perms, p -> Number(CycleLengths(p, [1..n]), l -> l = 2));;
      r := 1 - n + c2;;
      inv := AbelianInvariants(H);;
      if r < 0 then
        pred := fail;;
      else
        pred := SortedList(Concatenation(ListWithIdenticalEntries(a, 2), ListWithIdenticalEntries(r, 0)));;
      fi;
      if pred = fail or SortedList(inv) <> pred then
        AppendTo(out, "CERT ", name, " m=", n, " inv=", inv, " pred_r=", r, " pred_a=", a,
                 " rho=", List(GeneratorsOfGroup(G), g -> Image(rho, g)), "\n");
        found := true;;
      fi;
    fi;
  od;
  if found then ncert := ncert + 1;; else nflag := nflag + 1;; AppendTo(out, "FLAG ", name, "\n"); fi;
od;
AppendTo(out, "SUMMARY certified=", ncert, " flagged=", nflag, " maxidx=", MAXIDX, "\n");
CloseStream(out);
QUIT;
