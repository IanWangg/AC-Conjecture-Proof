# Round 34, track twisted: DIRECT finite-quotient conjugacy test (third check; no Fox calculus, no fibre basis).
#
# Input (read before this file): CERTS := [[W,u,t,q,[f_0,..,f_d],ell], ...]  (same format as for
#   round34_twisted_metacheck.g, made by experiments/round34_twisted_metacheck_gapdata.py).
# Optional: CYC := L (extra cyclic factor recording chi mod L; default 1); MAXA := bound on |A| (default 32).
#
# For each entry:
#  1. A = F_q[s]/(f) (additive group F_q^d), P0 = affine group <translations, multiplication by s> acting on A.
#     Search a surjective homomorphism hom: G = <x,y|W> -> P = P0 (x C_L), x -> T_{a_x} S^{e chi(x)},
#     y -> T_{a_y} S^{e chi(y)} (a_x, a_y in A, e = +-1, chi from the exponent sums of W); GAP verifies W -> 1.
#  2. N = ker(hom) (index |P|).  Reidemeister-Schreier written out here: cosets of N <-> elements of P,
#     Schreier tree by breadth-first search with the positive generators, Schreier symbols (p, a) (p in P,
#     a in {x,y}); V = N/N'N^ell = F_ell^{symbols} / span(rewritten relators p W p^-1, tree symbols).
#  3. u ~ t^{+-1} in G/N'N^ell  <=>  for some sign and some cb in P with cb^-1 hom(u) cb = hom(t^{+-1}),
#     with c = Schreier representative of cb: [c t^{+-1} c^-1 u^-1] lies in span(relators) + span{[z] - [u z u^-1]},
#     z over the Schreier generators of N.  (Linear algebra over F_ell.)
#  A "DIRECT NO" line therefore proves that u is not conjugate to t^{+-1} in the finite quotient G/N'N^ell,
#  hence not in G.  A "DIRECT QCONJ" line means this particular finite quotient does not separate.
# Usage: gap -q -o 2g data.g experiments/round34_twisted_direct.g < /dev/null

SizeScreen([4096, 24]);
if not IsBound(CYC) then CYC := 1; fi;
if not IsBound(MAXA) then MAXA := 32; fi;
if not IsBound(DDEBUG) then DDEBUG := false; fi;
DT := function(msg) if DDEBUG then Print("#   ", msg, " t=", Runtime(), "\n"); fi; end;

DF := FreeGroup("x", "y");
DLetter := function(c)
  if c = 'x' then return DF.1; elif c = 'X' then return DF.1^-1;
  elif c = 'y' then return DF.2; elif c = 'Y' then return DF.2^-1; fi;
  Error("bad letter");
end;
DWord := function(s) local w, c; w := One(DF); for c in s do w := w * DLetter(c); od; return w; end;

DirectTest := function(cert)
  local Ws, us, ts, q, f, ell, d, NA, pts, idx, times_s, add, Tr, Sp, Cy, ex, ey, g, cx, cy,
        sgn, ax, ay, px, py, P, found, ordS,
        tsign, ub, tb, rows, z, cb, D, conj, w, res, sizeP, elts, n, pidx, gp, repw, tree, k, queue, a, k2,
        letters, invl, rewrite, one, rels, v, uL, imgw, tL, ncand, dimV, ech, heads, evecs, inspan;
  Ws := cert[1]; us := cert[2]; ts := cert[3]; q := cert[4]; f := cert[5]; ell := cert[6];
  d := Length(f) - 1; NA := q^d;
  if NA > MAXA then return Concatenation("DIRECT SKIP |A|=", String(NA)); fi;
  pts := Tuples([0..q-1], d);
  idx := function(v) return Position(pts, v); end;
  times_s := function(v)   # multiply sum v_i s^i by s, reduce mod monic f
    local top, w2, i2;
    top := v[d]; w2 := Concatenation([0], v{[1..d-1]});
    return List([1..d], i2 -> (w2[i2] - top * f[i2]) mod q);
  end;
  add := function(v, w2) return List([1..d], i -> (v[i] + w2[i]) mod q); end;
  Tr := List(pts, a -> PermList(Concatenation(List(pts, v -> idx(add(v, a))), [NA+1..NA+CYC])));
  Sp := PermList(Concatenation(List(pts, v -> idx(times_s(v))), [NA+1..NA+CYC]));
  if Sp = fail then return Concatenation("DIRECT SKIP s not a unit in A ", Ws, " ", us, " ", ts); fi;
  if CYC > 1 then Cy := PermList(Concatenation([1..NA], List([1..CYC], i -> NA + (i mod CYC) + 1)));
  else Cy := (); fi;
  ordS := Order(Sp);
  ex := ExponentSumWord(DWord(Ws), DF.1); ey := ExponentSumWord(DWord(Ws), DF.2);
  g := Gcd(ex, ey); cx := ey / g; cy := -ex / g;          # chi(x), chi(y)
  sizeP := NA * Lcm(ordS, CYC);
  found := false;
  for sgn in [1, -1] do
    for ax in [1..NA] do
      for ay in [1..NA] do
        px := Tr[ax] * Sp^(sgn * cx) * Cy^cx;
        py := Tr[ay] * Sp^(sgn * cy) * Cy^cy;
        if MappedWord(DWord(Ws), [DF.1, DF.2], [px, py]) = () then
          P := Group(px, py);
          if Size(P) = sizeP then found := true; break; fi;
        fi;
      od;
      if found then break; fi;
    od;
    if found then break; fi;
  od;
  if not found then return Concatenation("DIRECT NOHOM ", Ws, " ", us, " ", ts); fi;
  DT("hom found");
  # --- Reidemeister-Schreier by hand: cosets of N = ker(hom) <-> elements of P; positive Schreier tree ---
  elts := AsSSortedList(P); n := Length(elts);
  pidx := function(p) local k; k := PositionSorted(elts, p); if elts[k] <> p then Error("pidx"); fi; return k; end;
  gp := [px, py];
  repw := List([1..n], k -> fail); tree := [];
  k := pidx(One(P)); repw[k] := []; queue := [k];
  while Length(queue) > 0 do
    k := Remove(queue, 1);
    for a in [1, 2] do
      k2 := pidx(elts[k] * gp[a]);
      if repw[k2] = fail then repw[k2] := Concatenation(repw[k], [a]); Add(tree, (k - 1) * 2 + a); Add(queue, k2); fi;
    od;
  od;
  letters := s2 -> List(s2, function(c) if c = 'x' then return 1; elif c = 'X' then return -1;
                                         elif c = 'y' then return 2; else return -2; fi; end);
  invl := L -> List(Reversed(L), a -> -a);
  rewrite := function(L, k0)       # exponent vector (mod ell) of the Schreier generators along L from coset k0
    local v, kk, a2;
    v := ListWithIdenticalEntries(2 * n, 0); kk := k0;
    for a2 in L do
      if a2 > 0 then v[(kk - 1) * 2 + a2] := v[(kk - 1) * 2 + a2] + 1; kk := pidx(elts[kk] * gp[a2]);
      else kk := pidx(elts[kk] * gp[-a2]^-1); v[(kk - 1) * 2 - a2] := v[(kk - 1) * 2 - a2] - 1; fi;
    od;
    v := v * One(GF(ell)); ConvertToVectorRep(v, ell);
    return [v, kk];
  end;
  one := pidx(One(P));
  rels := [];
  for k in [1..n] do
    w := rewrite(letters(Ws), k);
    if w[2] <> k then Error("relator does not close"); fi;
    Add(rels, w[1]);
  od;
  for a in tree do
    v := ListWithIdenticalEntries(2 * n, Zero(GF(ell))); v[a] := One(GF(ell)); ConvertToVectorRep(v, ell); Add(rels, v);
  od;
  DT("relations");
  uL := letters(us);
  imgw := L -> Product(List(L, function(a2) if a2 > 0 then return gp[a2]; else return gp[-a2]^-1; fi; end), One(P));
  ub := imgw(uL);
  rows := ShallowCopy(rels);
  for k in [1..n] do
    for a in [1, 2] do
      if not ((k - 1) * 2 + a) in tree then
        z := Concatenation(repw[k], [a], invl(repw[pidx(elts[k] * gp[a])]));
        w := rewrite(Concatenation(uL, z, invl(uL)), one);
        if w[2] <> one then Error("conjugate not in N"); fi;
        Add(rows, rewrite(z, one)[1] - w[1]);
      fi;
    od;
  od;
  ech := SemiEchelonMat(rows); heads := ech.heads; evecs := ech.vectors;
  inspan := function(b0)      # is b0 in the row space of rows?  (reduce against the semi-echelon basis)
    local b1, i2, c2;
    b1 := ShallowCopy(b0);
    for i2 in [1..Length(b1)] do
      c2 := b1[i2];
      if not IsZero(c2) then
        if heads[i2] = 0 then return false; fi;
        AddRowVector(b1, evecs[heads[i2]], -c2);
      fi;
    od;
    return true;
  end;
  DT("rows");
  conj := false; ncand := 0;
  for tsign in [1, -1] do
    tL := letters(ts); if tsign = -1 then tL := invl(tL); fi;
    tb := imgw(tL);
    for k in [1..n] do
      cb := elts[k];
      if cb^-1 * ub * cb = tb then
        ncand := ncand + 1;
        D := Concatenation(repw[k], tL, invl(repw[k]), invl(uL));     # c t c^-1 u^-1, lies in N
        w := rewrite(D, one);
        if w[2] <> one then Error("D not in N"); fi;
        if inspan(w[1]) then conj := true; break; fi;
      fi;
    od;
    if conj then break; fi;
  od;
  dimV := 2 * n - RankMat(rels);
  res := Concatenation(" ", Ws, " ", us, " ", ts, " q=", String(q), " f=", JoinStringsWithSeparator(List(f, String), ","),
           " ell=", String(ell), " |P|=", String(n), " dimV=", String(dimV), " cand=", String(ncand));
  if conj then return Concatenation("DIRECT QCONJ", res); fi;
  return Concatenation("DIRECT NO", res);
end;

DCOUNT := rec(no := 0, qconj := 0, other := 0);
for cert in CERTS do
  res := DirectTest(cert);
  Print(res, "\n");
  if StartsWith(res, "DIRECT NO ") then DCOUNT.no := DCOUNT.no + 1;
  elif StartsWith(res, "DIRECT QCONJ") then DCOUNT.qconj := DCOUNT.qconj + 1;
  else DCOUNT.other := DCOUNT.other + 1; fi;
od;
Print("# DIRECT no ", DCOUNT.no, " qconj ", DCOUNT.qconj, " other ", DCOUNT.other, "\n");
QUIT;
