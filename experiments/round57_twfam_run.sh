#!/bin/bash
# Round 57 twfam: fresh insertion runs through the fixed escalation.
# For every base member BASEDIR/base_NAME.txt: N insertions (experiments/round57_twfam_insgen.py, seed SEED, conjugators of
# length <= LMAX, K insertions per member; every insertion re-checked to lie in N_T cap N_t (cap N3)), then the escalation
# experiments/round57_twfam_escal.c: SL(2,p) / PSL(2,p) for p <= PMAX, then the permutation groups GL (in this order) on
# every member with a pair not separated in SL(2) (or on all members with PERMALL=1).
# usage: bash experiments/round57_twfam_run.sh BASEDIR GROUPDIR OUTDIR N SEED LMAX K PMAX GL NAME...
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
BD=$1; GD=$2; OD=$3; N=$4; SEED=$5; LMAX=$6; K=$7; PMAX=$8; GL=$9; shift 9
FR=$HERE/../results/round53_twfam_frames9.txt
mkdir -p "$OD"
[ -x "$OD/escal" ] || gcc -O3 -march=native -o "$OD/escal" "$HERE/round57_twfam_escal.c"
T=xxxxxyy; t=XYYYXyy
for name in "$@"; do
  f=$BD/base_$name.txt
  case $name in
    TRIB9334) t2=XXYXXYXXYXXYXyxxyXY; specs="XXYXXYXXYXXYXyxxyXY:xxy:YXYXX:xyx:XYXXY:7";;
    TRI3582)  t2=XYYYYXyyy; specs="XYYYYXyyy:yxxx:x:y:xYYY:7";;
    A262)     t2=-; specs="";;
    *)        t2=${name%%_f*}; specs=$(grep "^SPEC $t2:" "$FR" | awk '{print $2}');;
  esac
  out=$OD/${name}_s${SEED}_l${LMAX}_k${K}
  python3 "$HERE/round57_twfam_insgen.py" "$t2" "$N" "$SEED" "$LMAX" "$K" "$out.ins" ${specs:+--frames $specs} > /dev/null
  if [ "$t2" = "-" ]; then prs="$t:$T"; else prs="$t2:$T $t2:$t $t:$T"; fi
  "$OD/escal" "$f" "$out.ins" "$GD" "$GL" "$PMAX" "$out" $prs ${PERMALL:+--permall}
  echo "== $name seed $SEED lmax $LMAX k $K: $(grep -c '^MEM' "$out.tab") members, $(grep -c 'SL2.*none' "$out.tab") with a pair not separated in SL(2, p <= $PMAX), $(grep -c SURVIVOR "$out.tab") survivors"
done
