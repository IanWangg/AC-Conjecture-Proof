#!/bin/bash
# Round 55 twfam: GAP second check of the SEP lines of certificates/round55_twfam_noP5_gl2.txt (independent of the Python
# generator round55_twfam_centcert.py and of the Python checker round55_twfam_check.py).  For each line
#   SEP t2 t2:X:Y:IX:IY:P' eps3 k e2 q A^ B^
# GAP builds d2 = c5(IX, IY) in F(x, y), the side-2 images D = d2(B^A^2, A^), r = t2(B^A^2, A^) (rho5phi: x -> ba^2, y -> a),
# C = c5(A^, B^) (rho5) over GF(q), and checks A^^5 = B^^2 = 1, det != 0, r scalar, trace(D^eps3 r^k) <> trace(C^e2).
# usage: bash experiments/round55_twfam_gl2check.sh certificates/round55_twfam_noP5_gl2.txt
set -u
CERT=$1
TMP=$(mktemp "${TMPDIR:-/tmp}/round55_twfam_gl2check.XXXXXX.g")
{
cat << 'GAPEOF'
F := FreeGroup("x", "y");; fx := F.1;; fy := F.2;;
WordOf := function(s) local w, c; w := One(F);
  for c in s do
    if c = 'x' then w := w * fx; elif c = 'X' then w := w * fx^-1;
    elif c = 'y' then w := w * fy; elif c = 'Y' then w := w * fy^-1; else Error("bad letter"); fi;
  od; return w; end;;
c5 := WordOf("YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx");;
nok := 0;; nbad := 0;;
Chk := function(t2s, IXs, IYs, eps3, k, e2, q, Al, Bl)
  local A, B, d2, D, r, C, ok;
  A := [[Al[1], Al[2]], [Al[3], Al[4]]] * One(GF(q));; B := [[Bl[1], Bl[2]], [Bl[3], Bl[4]]] * One(GF(q));;
  d2 := MappedWord(c5, [fx, fy], [WordOf(IXs), WordOf(IYs)]);;
  D := MappedWord(d2, [fx, fy], [B * A^2, A]);; r := MappedWord(WordOf(t2s), [fx, fy], [B * A^2, A]);;
  C := MappedWord(c5, [fx, fy], [A, B]);;
  ok := IsPrimeInt(q) and DeterminantMat(A) <> Zero(GF(q)) and DeterminantMat(B) <> Zero(GF(q))
        and A^5 = A^0 and B^2 = B^0 and r[1][2] = Zero(GF(q)) and r[2][1] = Zero(GF(q)) and r[1][1] = r[2][2]
        and TraceMat(D^eps3 * r^k) <> TraceMat(C^e2);;
  if ok then nok := nok + 1; else nbad := nbad + 1; Print("BAD ", t2s, " ", eps3, " ", k, "\n"); fi;
end;;
GAPEOF
grep '^SEP' "$CERT" | awk '{split($3, s, ":"); printf "Chk(\"%s\", \"%s\", \"%s\", %s, %s, %s, %s, [%s], [%s]);\n", s[1], s[4], s[5], $4, $5, $6, $7, $8, $9}'
echo 'Print("GAP check: ", nok, " SEP lines OK, ", nbad, " bad\n");'
} > "$TMP"
gap -q -o 1g "$TMP" < /dev/null
rm -f "$TMP"
