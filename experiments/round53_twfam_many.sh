#!/bin/bash
# Round 53 twfam: more type B members with the funnel partner t2'' (build with different conjugators g) and their first
# separating primes for (t2'', T), (t2'', t), (t, T) in G_w (round52_twfam_sep_np.py, p = 3..31).
# usage: bash experiments/round53_twfam_many.sh OUTDIR
OUT=$1; mkdir -p $OUT; cd "$(dirname "$0")"
for g in YXYXY xyxyx XXYXX yxyxy XYXXYX; do
  python3 round53_twfam_build.py $OUT/w_$g.txt $g | tail -1
  python3 round53_twfam_verify.py $OUT/w_$g.txt XXYXXYXXYXXYXyxxyXY:xxy:YXYXX:xyx:XYXXY | tail -2
  timeout 900 python3 round52_twfam_sep_np.py $OUT/w_$g.txt B 3 31 1 XXYXXYXXYXXYXyxxyXY:xxxxxyy XXYXXYXXYXXYXyxxyXY:XYYYXyy XYYYXyy:xxxxxyy > $OUT/sep_$g.txt 2>&1
  echo "g = $g: |w| = $(wc -c < $OUT/w_$g.txt); first separating lines:"; grep -m 3 "^MAT" $OUT/sep_$g.txt | awk '{print $1, $2, $4, $5, $6, $7}' | cut -c1-120
  grep "^# p" $OUT/sep_$g.txt | awk -F'separating: ' '{print $1 "|" $2}' | grep -v " 0, .* 0, .* 0$" | head -3 | cut -c1-200
done
