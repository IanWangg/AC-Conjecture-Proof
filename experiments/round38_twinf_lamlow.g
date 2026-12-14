MAXIDX := 16;;
# Round 38 twinf: G_{W2} is an index-2 subgroup of Lam = <g, j | j^2, R> (x = g^-3 j, y = g^2; tau = conjugation by g^3).
# A = B  <=>  r0 ~ tau(r0) = g^3 r0 g^-3 in G_{W2}.  Transitive coset actions of Lam of index <= MAXIDX: image H of G_{W2};
# if [image(Lam) : H] = 2, test whether the images of r0 and g^3 r0 g^-3 are conjugate in H (a "no" separates A from B).
F := FreeGroup("g","j");; g := F.1;; j := F.2;;
Rexp := [-3, -3, -3, 2, 3, 3, -3, -3, -2, 3, 3, 3];;
R := Product(List(Rexp, e -> g^e * j));;
Lam := F / [j^2, R];;
xg := g^-3*j;; yg := g^2;;
Fx := FreeGroup("a","b");; 
Wd := function(s) local w, c; w := One(Fx);
  for c in s do if c='x' then w:=w*Fx.1; elif c='X' then w:=w*Fx.1^-1; elif c='y' then w:=w*Fx.2; elif c='Y' then w:=w*Fx.2^-1; fi; od;
  return w; end;;
W2 := Wd("xxxxyXXXYYYXYYYXYxyyyxyyyxyyy");;
r0 := Wd("xxxxyXXXy");; tr0 := Wd("XYYYXYYYXYYYXyxyyyxyyyxy");;
s0 := Wd("xyXYYYXYYYXyxyyy");; t2 := Wd("xxxyXXy");;
# sanity: W2(xg, yg) = R up to conjugacy in F
Print("W2 -> ", MappedWord(W2, [Fx.1,Fx.2], [xg,yg]), "\n");
cnt := 0;; cnt2 := 0;; sep := [];; t0 := Runtime();;
it := LowIndexSubgroupsFpGroupIterator(Lam, MAXIDX);;
while not IsDoneIterator(it) do
  H := NextIterator(it);
  if Index(Lam, H) = 1 then continue; fi;
  cnt := cnt + 1;
  hom := FactorCosetAction(Lam, H);; Q := Image(hom);;
  pg := Image(hom, Lam.1);; pj := Image(hom, Lam.2);;
  px := pg^-3*pj;; py := pg^2;;
  Hs := Subgroup(Q, [px, py]);;
  im := w -> MappedWord(w, [Fx.1,Fx.2], [px,py]);;
  if cnt mod 50 = 0 then Print("progress ", cnt, " actions, ", cnt2, " with index-2 image, ", Runtime()-t0, " ms\n"); fi;
  if Index(Q, Hs) = 2 then
    cnt2 := cnt2 + 1;
    c1 := IsConjugate(Hs, im(r0), im(tr0));; c2 := IsConjugate(Hs, im(s0), im(t2)) or IsConjugate(Hs, im(s0), im(t2)^-1);;
    if not c1 or not c2 then Add(sep, [Index(Lam,H), Size(Q), c1, c2, List([pg,pj], ListPerm)]); 
       Print("SEPARATION index ", Index(Lam,H), " |Q| = ", Size(Q), " r0~tr0: ", c1, " s0~t2: ", c2, "\n"); fi;
  fi;
od;
Print("DONE Lam coset actions of index <= ", MAXIDX, ": ", cnt, "; with [Q : image of G_W2] = 2: ", cnt2, "; separations: ", Length(sep), " (", Runtime()-t0, " ms)\n");
if Length(sep) > 0 then PrintTo("round38_twinf_lamlow_sep.txt", sep); fi;
QUIT;
