# Round 34, track twisted: GAP checker for metabelian twisted-conjugacy certificates (METASEP lines).
# Written independently of the Python search and of the Python checker (no shared code).
# Input: a file defining CERTS := [ [W, u, t, q, [c_0..c_d], ell], ... ] (words as strings over x, X, y, Y),
# produced by experiments/round34_twisted_metacheck_gapdata.py.
# For each certificate it re-derives: chi; a free basis (E1, E2) with chi(E1)=1, chi(E2)=0 (Nielsen/Euclid);
# the rewriting of W over z_i = E1^i E2 E1^-i and the fibration test (lowest/highest index once, exponent +-1);
# the fibre automorphism phi; normalised h_u, h_t; A = GF(q)[s]/(f) with e_i -> s^i (checking that this is a
# Phi-module map); the reduced Magnus images (Fox calculus over GF(ell)[A]); the twisted-conjugacy system
#   g_j - t^eta sum_i sigma(g_i) J_ij = d(h_t)_j - t^kappa d(h_u)_j ,   sum_i g_i (t^{e_i} - 1) = t^kappa - 1,
# and reports VALID iff RankMat(A) < RankMat([A|b]) over GF(ell), i.e. the system has no solution, which proves
# that u is conjugate to neither t nor t^-1 in <x,y | W>.
# Usage:  gap -q -o 2g data.g experiments/round34_twisted_metacheck.g < /dev/null

LetterOf := function(c)
  if c = 'x' then return 1; elif c = 'X' then return -1; elif c = 'y' then return 2; elif c = 'Y' then return -2; fi;
  Error("bad letter");
end;
ParseWord := w -> List(w, LetterOf);

FreeRed := function(L)
  local st, c;
  st := [];
  for c in L do
    if Length(st) > 0 and st[Length(st)] = -c then Remove(st); else Add(st, c); fi;
  od;
  return st;
end;
InvWord := L -> Reversed(List(L, c -> -c));

# substitute: img[1] = image of letter 1 (x), img[2] = image of letter 2 (y)
Subst := function(L, img)
  local out, c;
  out := [];
  for c in L do
    if c > 0 then Append(out, img[c]); else Append(out, InvWord(img[-c])); fi;
  od;
  return FreeRed(out);
end;

ExpSum := function(L, g) return Number(L, c -> c = g) - Number(L, c -> c = -g); end;

# Nielsen basis: returns back = [image of x, image of y] as words in letters 1 (=E1), 2 (=E2)
NielsenBack := function(cx, cy)
  local c, back, s, tmp;
  c := [cx, cy];
  back := [[1], [2]];
  while not (AbsInt(c[1]) = 1 and c[2] = 0) do
    if c[1] = 0 then
      c := [c[2], c[1]];
      back := List(back, w -> Subst(w, [[2], [1]]));
    elif c[2] = 0 then
      Error("chi not primitive");
    elif AbsInt(c[1]) >= AbsInt(c[2]) then
      if c[1] * c[2] > 0 then s := 1; else s := -1; fi;
      # E1 <- E1 E2^-s ; old E1 = new E1 * E2^s
      c[1] := c[1] - s * c[2];
      back := List(back, w -> Subst(w, [[1, s * 2], [2]]));
    else
      if c[1] * c[2] > 0 then s := 1; else s := -1; fi;
      c[2] := c[2] - s * c[1];
      back := List(back, w -> Subst(w, [[1], [2, s * 1]]));
    fi;
  od;
  if c[1] = -1 then back := List(back, w -> Subst(w, [[-1], [2]])); fi;
  return back;
end;

# heights: word over E1 (1), E2 (2) -> [list of [i,e] merged, final height]
Heights := function(L)
  local h, out, c, e;
  h := 0; out := [];
  for c in L do
    if c = 1 then h := h + 1;
    elif c = -1 then h := h - 1;
    else
      e := SignInt(c);
      if Length(out) > 0 and out[Length(out)][1] = h then
        out[Length(out)][2] := out[Length(out)][2] + e;
        if out[Length(out)][2] = 0 then Remove(out); fi;
      else Add(out, [h, e]); fi;
    fi;
  od;
  return [out, h];
end;
InvList := L -> Reversed(List(L, p -> [p[1], -p[2]]));

# Reduced form: (*)_j for j = 1..r-1 (1-based) give g_j = rhs_j + t^eta sigma(g_{j-1}) + t^eta sigma(X) J_{r,j}
# (J_{i,i+1} = 1 for i < r), so all g_j are affine in X = g_r; remaining: (*)_r and the cocycle condition.
if not IsBound(MODE) then MODE := "auto"; fi;
CheckReduced := function(r, N, Fl, add, sA, pet, pik, Jl, DU, DT, eidx)
  local PermMat, Tm, S, Teta, MultJ, rhs, j, C, dv, Cs, ds, SX, TS, A1, b1, A2, b2, Te, Cj, dj, Afull, bfull,
        rA, rAb, I, z, o, bb;
  z := Zero(Fl); o := One(Fl);
  PermMat := function(images)   # column a -> row images[a] (0-based images)
    local M, a;
    M := List([1..N], i -> List([1..N], k -> z));
    for a in [1..N] do M[images[a] + 1][a] := o; od;
    ConvertToMatrixRep(M, Size(Fl));
    return M;
  end;
  Tm := c -> PermMat(List([0..N-1], a -> add[a+1][c+1]));
  S := PermMat(sA);
  Teta := Tm(pet);
  I := IdentityMat(N, Fl);
  MultJ := function(row)
    local M, bb;
    M := NullMat(N, N, Fl);
    for bb in [0..N-1] do
      if not IsZero(row[bb+1]) then M := M + row[bb+1] * Tm(bb); fi;
    od;
    return M;
  end;
  rhs := List([1..r], j -> DT[j] - Tm(pik) * DU[j]);
  TS := Teta * S;
  Cs := []; ds := [];
  for j in [1..r] do
    SX := Teta * MultJ(Jl[j]) * S;
    if j = 1 then C := SX; dv := rhs[1];
    else C := TS * C + SX; dv := rhs[j] + TS * dv; fi;
    Add(Cs, C); Add(ds, dv);
  od;
  A1 := I - Cs[r]; b1 := ds[r];
  A2 := NullMat(N, N, Fl); b2 := List([1..N], k -> z);
  for j in [1..r] do
    Te := Tm(eidx[j]) - I;
    if j = r then Cj := I; dj := List([1..N], k -> z); else Cj := Cs[j]; dj := ds[j]; fi;
    A2 := A2 + Te * Cj;
    b2 := b2 - Te * dj;
  od;
  b2 := ShallowCopy(b2);
  b2[pik + 1] := b2[pik + 1] + o; b2[1] := b2[1] - o;
  Afull := Concatenation(List(A1, ShallowCopy), List(A2, ShallowCopy));
  bfull := Concatenation(b1, b2);
  rA := RankMat(Afull);
  rAb := RankMat(List([1..2*N], k -> Concatenation(Afull[k], [bfull[k]])));
  if rAb > rA then return Concatenation("VALID reduced ranks ", String(rA), " ", String(rAb));
  else return Concatenation("INVALID reduced ranks ", String(rA), " ", String(rAb)); fi;
end;

CheckCert := function(cert)
  local W, u, t, q, fco, ell, cx, cy, a, b, g, back, W1, hh, R, idx, lo, hi, r, cl, ch, i, j, k, e,
        SolveRel, Fq, d, N, elems, vec2int, int2vec, times_s, spow, imge, Fl, add, neg, sA, AbTop, top0,
        Phi, abz, AbZ, zimg, Zim, WordImg, Mul, Inv, ElementOf, hu, ht, eu, et, kap, pik, pet, au, at,
        DU, DT, FoxRed, Jl, nun, neq, Amat, bvec, c, bb, co, rA, rAb, ImgVec, onev, w, zv, ei, asc, sh;
  W := ParseWord(cert[1]); u := ParseWord(cert[2]); t := ParseWord(cert[3]);
  q := cert[4]; fco := cert[5]; ell := cert[6];
  a := ExpSum(W, 1); b := ExpSum(W, 2); g := GcdInt(a, b);
  cx := b / g; cy := -a / g;
  back := NielsenBack(cx, cy);
  W1 := Subst(W, back);
  while Length(W1) > 1 and W1[1] = -W1[Length(W1)] do W1 := W1{[2..Length(W1)-1]}; od;
  hh := Heights(W1);
  if hh[2] <> 0 then return "bad height"; fi;
  R := hh[1];
  while Length(R) > 1 and R[1][1] = R[Length(R)][1] do
    e := R[1][2] + R[Length(R)][2]; i := R[1][1];
    R := R{[2..Length(R)-1]};
    if e <> 0 then R := Concatenation([[i, e]], R); fi;
  od;
  idx := List(R, p -> p[1]); lo := Minimum(idx); hi := Maximum(idx); r := hi - lo;
  cl := Filtered([1..Length(R)], k -> R[k][1] = lo); ch := Filtered([1..Length(R)], k -> R[k][1] = hi);
  # fibred: lowest and highest index once (exponent +-1); ascending: only the highest index once, then
  # H = F(z_lo..z_{hi-1}) with the injective endomorphism phi (conjugation by E1), and h E1 ~ h' E1 iff
  # h' = k h phi(k)^-1 for some k in H.
  asc := false;
  if not (Length(cl) = 1 and AbsInt(R[cl[1]][2]) = 1 and Length(ch) = 1 and AbsInt(R[ch[1]][2]) = 1) then
    if Length(ch) = 1 and AbsInt(R[ch[1]][2]) = 1 then asc := true;
    else return "neither fibred nor ascending"; fi;
  fi;
  # z_{target+shift} solved from the shifted relator
  SolveRel := function(target, shift)
    local RR, kk, ee, sol;
    RR := List(R, p -> [p[1] + shift, p[2]]);
    kk := First([1..Length(RR)], k -> RR[k][1] = target + shift);
    ee := RR[kk][2];
    sol := Concatenation(InvList(RR{[1..kk-1]}), InvList(RR{[kk+1..Length(RR)]}));
    if ee = -1 then sol := InvList(sol); fi;
    return sol;
  end;
  top0 := SolveRel(hi, 0);
  AbTop := List([1..r], k -> 0);
  for zv in top0 do AbTop[zv[1] - lo + 1] := AbTop[zv[1] - lo + 1] + zv[2]; od;
  # A = GF(q)[s]/(f), elements as integer vectors mod q of length d (coefficients of s^0..s^{d-1})
  d := Length(fco) - 1; N := q^d;
  if fco[d+1] mod q <> 1 then return "f not monic"; fi;
  int2vec := function(x) local v, kk; v := []; for kk in [1..d] do Add(v, x mod q); x := QuoInt(x, q); od; return v; end;
  vec2int := function(v) local x, kk; x := 0; for kk in [d, d-1..1] do x := x * q + (v[kk] mod q); od; return x; end;
  times_s := function(v) local tp, w2, kk;
    tp := v[d]; w2 := Concatenation([0], v{[1..d-1]});
    return List([1..d], kk -> (w2[kk] - tp * fco[kk]) mod q); end;
  imge := []; onev := List([1..d], kk -> 0); onev[1] := 1; w := onev;
  for k in [1..r] do Add(imge, w); w := times_s(w); od;
  ImgVec := function(v) local acc, kk;
    acc := List([1..d], kk -> 0);
    for kk in [1..r] do acc := acc + v[kk] * imge[kk]; od;
    return List(acc, z -> z mod q); end;
  # module-map check: Phi(e_i) = e_{i+1}, Phi(e_{r-1}) = ab(top)
  for k in [1..r-1] do if times_s(imge[k]) <> imge[k+1] then return "module map"; fi; od;
  if times_s(imge[r]) <> ImgVec(AbTop) then return "f does not divide charpoly"; fi;
  # integer abelianisations of z_h
  Phi := NullMat(r, r);
  for k in [1..r-1] do Phi[k+1][k] := 1; od;
  for k in [1..r] do Phi[k][r] := AbTop[k]; od;
  abz := rec();
  AbZ := function(h)
    local key, v, p, ww;
    key := String(h);
    if IsBound(abz.(key)) then return abz.(key); fi;
    if h >= lo and h < hi then v := List([1..r], kk -> 0); v[h - lo + 1] := 1;
    elif h >= hi then v := Phi * AbZ(h - 1);
    elif asc then Error("index below lo in the ascending case");
    else
      v := List([1..r], kk -> 0);
      for p in SolveRel(lo, h - lo) do v := v + p[2] * AbZ(p[1]); od;
    fi;
    abz.(key) := v;
    return v;
  end;
  # tables on A
  elems := List([0..N-1], int2vec);
  add := List([0..N-1], x -> List([0..N-1], y -> vec2int(List([1..d], kk -> (elems[x+1][kk] + elems[y+1][kk]) mod q))));
  neg := List([0..N-1], x -> vec2int(List(elems[x+1], z -> (-z) mod q)));
  sA := List([0..N-1], x -> vec2int(times_s(elems[x+1])));
  Fl := GF(ell);
  # reduced Magnus images: pair [a (int), G (r x N matrix over GF(ell), as list of lists)]
  Mul := function(X, Y)
    local aa, G, H, res, kk, cc;
    aa := X[1]; G := X[2]; H := Y[2];
    res := List([1..r], kk -> ShallowCopy(G[kk]));
    for kk in [1..r] do
      for cc in [0..N-1] do
        if not IsZero(H[kk][cc+1]) then
          res[kk][add[aa+1][cc+1]+1] := res[kk][add[aa+1][cc+1]+1] + H[kk][cc+1];
        fi;
      od;
    od;
    return [add[aa+1][Y[1]+1], res];
  end;
  Inv := function(X)
    local na, res, kk, cc;
    na := neg[X[1]+1];
    res := List([1..r], kk -> List([1..N], cc -> Zero(Fl)));
    for kk in [1..r] do
      for cc in [0..N-1] do
        if not IsZero(X[2][kk][cc+1]) then
          res[kk][add[na+1][cc+1]+1] := res[kk][add[na+1][cc+1]+1] - X[2][kk][cc+1];
        fi;
      od;
    od;
    return [na, res];
  end;
  zimg := rec();
  for k in [1..r] do
    zv := List([1..r], kk -> List([1..N], cc -> Zero(Fl)));
    zv[k][1] := One(Fl);
    zimg.(String(lo + k - 1)) := [vec2int(imge[k]), zv];
  od;
  WordImg := function(L)
    local res, p, X, ee, kk;
    res := [0, List([1..r], kk -> List([1..N], cc -> Zero(Fl)))];
    for p in L do
      X := Zim(p[1]); ee := p[2];
      if ee < 0 then X := Inv(X); ee := -ee; fi;
      for kk in [1..ee] do res := Mul(res, X); od;
    od;
    return res;
  end;
  Zim := function(h)
    local kk;
    if IsBound(zimg.(String(h))) then return zimg.(String(h)); fi;
    if h >= hi then
      for kk in [hi..h] do
        if not IsBound(zimg.(String(kk))) then zimg.(String(kk)) := WordImg(SolveRel(hi, kk - hi)); fi;
      od;
    else
      if asc then Error("index below lo in the ascending case"); fi;
      for kk in [lo-1, lo-2..h] do
        if not IsBound(zimg.(String(kk))) then zimg.(String(kk)) := WordImg(SolveRel(lo, kk - lo)); fi;
      od;
    fi;
    return zimg.(String(h));
  end;
  ElementOf := function(wd)
    local hh2;
    hh2 := Heights(Subst(wd, back));
    if asc and Length(hh2[1]) > 0 then
      sh := Maximum(0, lo - Minimum(List(hh2[1], p -> p[1])));
      hh2[1] := List(hh2[1], p -> [p[1] + sh, p[2]]);
    fi;
    if hh2[2] = 1 then return hh2[1]; elif hh2[2] = -1 then return InvList(hh2[1]); fi;
    Error("element not of chi = +-1");
  end;
  hu := ElementOf(u); ht := ElementOf(t);
  eu := List([1..r], kk -> 0); et := List([1..r], kk -> 0);
  for zv in hu do eu := eu + zv[2] * AbZ(zv[1]); od;
  for zv in ht do et := et + zv[2] * AbZ(zv[1]); od;
  kap := SolutionMat(TransposedMat(IdentityMat(r) - Phi), et - eu);
  if ForAny(kap, z -> not IsInt(z)) then return "VALID (level 1)"; fi;
  pik := vec2int(ImgVec(List(kap, z -> z mod q)));
  pet := vec2int(ImgVec(List(et, z -> z mod q)));
  au := WordImg(hu); at := WordImg(ht);
  if at[1] <> pet or au[1] <> vec2int(ImgVec(List(eu, z -> z mod q))) then return "abelian mismatch"; fi;
  DU := au[2]; DT := at[2];
  # reduced Fox derivatives of a word in the basis z_lo..z_{hi-1}
  FoxRed := function(L)
    local D, pos, p, kk, ee, ix;
    D := List([1..r], kk -> List([1..N], cc -> Zero(Fl)));
    pos := 0;
    for p in L do
      kk := p[1] - lo + 1; ix := vec2int(imge[kk]);
      for ee in [1..AbsInt(p[2])] do
        if p[2] > 0 then
          D[kk][pos+1] := D[kk][pos+1] + One(Fl); pos := add[pos+1][ix+1];
        else
          pos := add[pos+1][neg[ix+1]+1]; D[kk][pos+1] := D[kk][pos+1] - One(Fl);
        fi;
      od;
    od;
    return D;
  end;
  Jl := FoxRed(top0);    # J_{r-1, j} = Jl[j]
  if MODE = "reduced" or (MODE = "auto" and (r + 1) * N > 3000) then
    return CheckReduced(r, N, Fl, add, sA, pet, pik, Jl, DU, DT, List([1..r], kk -> vec2int(imge[kk])));
  fi;
  nun := r * N; neq := r * N + N;
  Amat := List([1..neq], kk -> List([1..nun], cc -> Zero(Fl)));
  bvec := List([1..neq], kk -> Zero(Fl));
  for j in [1..r] do
    for c in [0..N-1] do
      Amat[(j-1)*N + c + 1][(j-1)*N + c + 1] := Amat[(j-1)*N + c + 1][(j-1)*N + c + 1] + One(Fl);
      bvec[(j-1)*N + c + 1] := bvec[(j-1)*N + c + 1] + DT[j][c+1];
      bvec[(j-1)*N + add[pik+1][c+1] + 1] := bvec[(j-1)*N + add[pik+1][c+1] + 1] - DU[j][c+1];
    od;
    # i = j-1 (0-based i < r-1 with J_{i,i+1} = 1): term sigma(g_{j-1})
    if j >= 2 then
      for a in [0..N-1] do
        c := add[pet+1][sA[a+1]+1];
        Amat[(j-1)*N + c + 1][(j-2)*N + a + 1] := Amat[(j-1)*N + c + 1][(j-2)*N + a + 1] - One(Fl);
      od;
    fi;
    # i = r-1: sigma(g_{r-1}) J_{r-1,j}
    for bb in [0..N-1] do
      co := Jl[j][bb+1];
      if not IsZero(co) then
        for a in [0..N-1] do
          c := add[add[pet+1][sA[a+1]+1]+1][bb+1];
          Amat[(j-1)*N + c + 1][(r-1)*N + a + 1] := Amat[(j-1)*N + c + 1][(r-1)*N + a + 1] - co;
        od;
      fi;
    od;
  od;
  for i in [1..r] do
    ei := vec2int(imge[i]);
    for a in [0..N-1] do
      Amat[r*N + add[a+1][ei+1] + 1][(i-1)*N + a + 1] := Amat[r*N + add[a+1][ei+1] + 1][(i-1)*N + a + 1] + One(Fl);
      Amat[r*N + a + 1][(i-1)*N + a + 1] := Amat[r*N + a + 1][(i-1)*N + a + 1] - One(Fl);
    od;
  od;
  bvec[r*N + pik + 1] := bvec[r*N + pik + 1] + One(Fl);
  bvec[r*N + 1] := bvec[r*N + 1] - One(Fl);
  bvec := List([1..neq], kk -> Concatenation(Amat[kk], [bvec[kk]]));
  ConvertToMatrixRep(Amat, ell); ConvertToMatrixRep(bvec, ell);
  rA := RankMat(Amat);
  rAb := RankMat(bvec);
  if rAb > rA then return Concatenation("VALID ranks ", String(rA), " ", String(rAb));
  else return Concatenation("INVALID ranks ", String(rA), " ", String(rAb)); fi;
end;

nvalid := 0; ninvalid := 0;
for cert in CERTS do
  res := CheckCert(cert);
  Print(res{[1..Minimum(5, Length(res))]}, " ", cert[1], " ", cert[2], " ", cert[3], " ", res, "\n");
  if Length(res) >= 5 and res{[1..5]} = "VALID" then nvalid := nvalid + 1; else ninvalid := ninvalid + 1; fi;
od;
Print("# GAP METACHECK valid ", nvalid, " invalid ", ninvalid, "\n");
QUIT;
