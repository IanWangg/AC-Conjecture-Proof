# Round 36, track fthree: independent GAP check of the certificates of experiments/round36_fthree_coversep.py.
# A certificate line   SEP name kind n ell img(x)_0 .. img(x)_{n-1} img(y)_0 .. img(y)_{n-1}
# (0-based images i -> i^g) together with the case [name, W, u, v] claims:
#   kind = perm : x -> X, y -> Y defines a homomorphism G_W -> S_n and the cycle types of u, v differ;
#   kind = cover: the same, plus: with H = Stab(1) (index n), the multisets
#        { (k, image of g u^k g^-1 in H^ab / ell H^ab) : cycles of u, 1^g on the cycle }
#     for u differs from the one for v and from the one for v^-1.
# Everything is recomputed here with GAP's own machinery (PreImage of a stabiliser in a finitely presented group,
# MaximalAbelianQuotient = Reidemeister-Schreier + Smith normal form, element images by rewriting).
# Usage: gap -q -o 2g -c 'CASEFILE := "cases.g"; CERTFILE := "certs.txt";' round36_fthree_covercheck.g < /dev/null
#    or: gap -q -o 2g -c 'CERTFILE := "certificates/round36_fthree_f3_famsep.txt";' round36_fthree_covercheck.g < /dev/null
#        (without CASEFILE the cases are read from the lines "CASE name W u v" of CERTFILE itself)
#   optional: MODE := "quotient"; (cover lines: also build the finite quotient G/core(H_1) and test conjugacy there)
F := FreeGroup("a", "b");; a := F.1;; b := F.2;;
Wd := function(s) local w, c;
  w := One(F);
  for c in s do
    if c = 'x' then w := w*a; elif c = 'X' then w := w*a^-1;
    elif c = 'y' then w := w*b; elif c = 'Y' then w := w*b^-1; else Error("bad letter"); fi;
  od; return w; end;;
if IsBoundGlobal("CASEFILE") then Read(CASEFILE);
else
  CASES := [];
  for ln in SplitString(StringFile(CERTFILE), "\n") do
    p := SplitString(ln, " ");
    if Length(p) = 5 and p[1] = "CASE" then Add(CASES, p{[2..5]}); fi;
  od;
fi;
if not IsBoundGlobal("MODE") then MODE := "cover"; fi;   # MODE "quotient": also test conjugacy in the finite quotient
nat := 0;; epi := 0;; hom := 0;; Q := 0;; n := 0;; A := 0;; H := 0;;                    # G / core(ker(H -> H^ab/ell))
lines := SplitString(StringFile(CERTFILE), "\n");;
nok := 0;; nbad := 0;; nskip := 0;;
for ln in lines do
  p := SplitString(ln, " ");
  if Length(p) < 5 or p[1] <> "SEP" then nskip := nskip + 1; continue; fi;
  name := p[2]; kind := p[3]; n := Int(p[4]); ell := Int(p[5]);
  xi := List(p{[6..5+n]}, s -> Int(s) + 1); yi := List(p{[6+n..5+2*n]}, s -> Int(s) + 1);
  cs := First(CASES, c -> c[1] = name);
  if cs = fail then Print(name, ": case not found\n"); nbad := nbad + 1; continue; fi;
  PX := PermList(xi); PY := PermList(yi);
  G := F / [Wd(cs[2])];
  ok := true;
  if MappedWord(Wd(cs[2]), [a, b], [PX, PY]) <> () then ok := false; Print(name, ": W(X,Y) <> 1\n"); fi;
  Q := Group(PX, PY);
  if ok and not IsTransitive(Q, [1..n]) then ok := false; Print(name, ": not transitive\n"); fi;
  hom := GroupHomomorphismByImages(G, Q, GeneratorsOfGroup(G), [PX, PY]);
  if hom = fail then ok := false; Print(name, ": not a homomorphism\n"); fi;
  if ok then
    u := MappedWord(Wd(cs[3]), [a, b], GeneratorsOfGroup(G));
    v := MappedWord(Wd(cs[4]), [a, b], GeneratorsOfGroup(G));
    pu := Image(hom, u); pv := Image(hom, v);
    if kind = "perm" then
      ok := CycleStructurePerm(pu) <> CycleStructurePerm(pv) or NrMovedPoints(pu) <> NrMovedPoints(pv);
    else
      H := PreImage(hom, Stabilizer(Q, 1));
      if Index(G, H) <> n then Error("index"); fi;
      epi := MaximalAbelianQuotient(H);
      A := Image(epi);
      # A / ell A
      nat := NaturalHomomorphismByNormalSubgroup(A, Subgroup(A, List(GeneratorsOfGroup(A), g -> g^ell)));
      Inv := function(w, pw, sgn) local res, cyc, c, k, t, e;
        res := [];
        for cyc in Cycles(pw, [1..n]) do
          c := cyc[1]; k := Length(cyc);
          t := PreImagesRepresentative(hom, RepresentativeAction(Q, 1, c));
          e := t * w^k * t^-1;
          if 1^Image(hom, e) <> 1 then Error("not in H"); fi;
          Add(res, [k, Image(nat, Image(epi, e))^sgn]);
        od;
        Sort(res); return res; end;
      iu := Inv(u, pu, 1); iv := Inv(v, pv, 1); ivi := Inv(v, pv, -1);
      ok := iu <> iv and iu <> ivi;
      Print(name, ": index ", n, ", H^ab = ", AbelianInvariants(A), ", ell ", ell, ", separated: ", ok, "\n");
      if MODE = "quotient" then
        # H1 = kernel of H -> H^ab/ell (index n * |A/ell A| in G); permutation action of G on G/H1
        H1 := PreImage(epi, PreImage(nat, TrivialSubgroup(Image(nat))));
        act := FactorCosetAction(G, H1);
        QQ := Image(act); U := Image(act, u); V := Image(act, v);
        okq := not IsConjugate(QQ, U, V) and not IsConjugate(QQ, U, V^-1);
        Print("   finite quotient: degree ", NrMovedPoints(QQ), ", order ", Size(QQ), ", u ~ v^(+-1) in it: ", not okq, "\n");
        ok := ok and okq;
      fi;
    fi;
  fi;
  if ok then nok := nok + 1; else nbad := nbad + 1; Print(name, ": CERTIFICATE NOT CONFIRMED\n"); fi;
od;
Print("covercheck: confirmed ", nok, ", not confirmed ", nbad, ", other lines ", nskip, "\n");
QUIT;
