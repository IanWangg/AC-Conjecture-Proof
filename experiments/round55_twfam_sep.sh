#!/bin/bash
# Round 55 twfam: for every member file MEMDIR/<t2>_f<i>_r<j>.txt (round55_twfam_build.py or round54_twfam_many.py): membership by three key
# implementations (round53_twfam_verify.py) and SL(2,p)/PSL(2,p) separations of t2/T, t2/t, t/T in G_w
# (round55_twfam_sepfast.py = round52_twfam_sep_np.py with a faster evaluation, 3 <= p <= PMAX, one hit per pair).  MAT lines go to OUTCERT, checked by round36_coord_sepcheck.py.
# usage: bash experiments/round55_twfam_sep.sh MEMDIR OUTCERT [PMAX]
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
MEMDIR=$1; OUT=$2; PMAX=${3:-31}
FR=${FRAMES:-$HERE/../results/round53_twfam_frames9.txt}
echo "# Round 55 twfam: separations in G_w for the third-partner members (experiments/round55_twfam_sep.sh); check: python3 experiments/round36_coord_sepcheck.py THISFILE" > "$OUT"
for f in "$MEMDIR"/*_f*_r*.txt; do
  b=$(basename "$f" .txt); t2=${b%%_f*}
  specs=$(grep "^SPEC $t2:" "$FR" | awk '{print $2}' | cut -d: -f1-5)
  echo "== $b"
  python3 "$HERE/round53_twfam_verify.py" "$f" $specs | sed 's/^/   /'
  cls=$(echo "$b" | tr -d '_')
  python3 "$HERE/round55_twfam_sepfast.py" "$f" "$cls" 3 "$PMAX" 1 "$t2:xxxxxyy" "$t2:XYYYXyy" "XYYYXyy:xxxxxyy" > "$MEMDIR/$b.sep"
  grep '^MAT' "$MEMDIR/$b.sep" >> "$OUT"
  grep '^# p' "$MEMDIR/$b.sep" | tail -1 | sed 's/^/   /'
  for pr in "$t2/xxxxxyy" "$t2/XYYYXyy" "XYYYXyy/xxxxxyy"; do
    u=${pr%%/*}; v=${pr##*/}
    first=$(grep "^MAT" "$MEMDIR/$b.sep" | awk -v u="$u" -v v="$v" '$4==u && $5==v {print $7" ("$6")"; exit}')
    echo "   first separation $u / $v: p = ${first:-none up to $PMAX}"
  done
done
