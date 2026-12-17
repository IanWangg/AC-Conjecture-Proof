#!/bin/bash
# Round 56 twfam: members at scale and late separation.  For every base member (BASEDIR/base_<t2>_f<i>_r<j>.txt, or
# base_TRIB9334 / base_TRI3582 / base_A262), N insertion members (experiments/round56_twfam_scale.py, seed SEED) are ranked
# by their first separating prime p <= PMAX (SL(2,p) / PSL(2,p)); every member with a pair not separated by then is written
# out and tested by permutation representations of degree 5, 6, 7 (experiments/round52_en_permsep.cpp, all homomorphisms
# up to conjugation); separations become PERM lines (checker experiments/round36_coord_sepcheck.py).
# usage: bash experiments/round56_twfam_late.sh BASEDIR OUTDIR N SEED PMAX [base names ...]
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
BD=$1; OD=$2; N=$3; SEED=$4; PMAX=$5; shift 5
FR=$HERE/../results/round53_twfam_frames9.txt
mkdir -p "$OD"
[ -x "$OD/permsep" ] || g++ -O2 -o "$OD/permsep" "$HERE/round52_en_permsep.cpp"
for name in "$@"; do
  f=$BD/base_$name.txt
  case $name in
    TRIB9334) t2=XXYXXYXXYXXYXyxxyXY; specs="XXYXXYXXYXXYXyxxyXY:xxy:YXYXX:xyx:XYXXY:7";;
    TRI3582)  t2=XYYYYXyyy; specs="XYYYYXyyy:yxxx:x:y:xYYY:7";;
    A262)     t2=-; specs="";;
    *)        t2=${name%%_f*}; specs=$(grep "^SPEC $t2:" "$FR" | awk '{print $2}');;
  esac
  out=$OD/${name}_s$SEED
  python3 "$HERE/round56_twfam_scale.py" "$f" "$t2" "$N" "$SEED" "$PMAX" "$out" --cert 3 ${specs:+--frames $specs} > /dev/null
  # members with an unseparated pair
  python3 "$HERE/round56_twfam_latepick.py" "$f" "$out" "$t2" > "$out.perm.in"
  if [ -s "$out.perm.in" ]; then
    "$OD/permsep" 5,6,7 < "$out.perm.in" > "$out.perm.out"
    python3 "$HERE/round56_twfam_latepick.py" --cert "$out.perm.out" "$name" > "$out.perm.cert"
  fi
  echo "== $name: $(grep -c '^RANK' "$out.log") members; late (some pair unseparated up to p = $PMAX): $(grep -c . "$out.perm.in") lines; PERM separations: $(grep -c '^PERM' "$out.perm.cert" 2>/dev/null)"
done
